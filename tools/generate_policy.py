"""Generate a domain's policy lane from its ledger: the domain profile, the domain constitution, and
one domain invariant per rule.

    python3 -I tools/generate_policy.py <template> <ledger> <decisions> <registry> <profile>

It checks the ledger first (tools/ledger.py) and writes nothing unless the ledger checks clean.
Then it writes, under <registry>/domain-policy/:

- DOMAIN_PROFILE/DPNP_<DOMAIN>_V0.md, from P-1, P-2, B-2 and B-3;
- DOMAIN_CONSTITUTION/DPCN_<DOMAIN>_V0.md, one row and one condition per rule of O-2. It restates
  O-2 by digest, so a change elsewhere in the ledger leaves it as it is;
- DOMAIN_INVARIANT/DPIV_<PREFIX>_<N>_V0.md, one per row.

<profile> is the platform profile that judges the domain profile. Each rule's requirement is the
domain's prefix, the initials of its name, and the rule's place in O-2: CC-1 for collatz_conjecture.
The same ledger always gives the same bytes. Nobody edits what it writes. Uses only the Python
standard library.
"""

from __future__ import annotations

import io
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ledger  # noqa: E402

TOOL = "tools/generate_policy.py"


def q(s: str) -> str:
    """A YAML double-quoted string. Refuses text the subset reader cannot hold."""
    if '"' in s or "\n" in s:
        raise SystemExit(f"refused: {s[:40]!r} holds a double quote or a new line")
    return f'"{s}"'


def word(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", s.lower())).strip("_")


def envelope(identity: str, kind: str, authority: str, governed_by: str, owner: str) -> str:
    return f"""envelope:
  identity: {identity}
  version: 0
  kind: {kind}
  governance:
    authority: {authority}
    governed_by:
      - {governed_by}
    proposed_by: domain_designer
    accepted_by: [{word(owner)}]"""


def page(title: str, identity: str, intro: str, table: list[tuple[str, str]], body: str, block: str) -> str:
    rows = "\n".join(f"| **{k}** | {v} |" for k, v in table)
    return f"""# {title}

identity: `{identity}`

{intro} `{TOOL}` wrote it from the domain's ledger. Nobody edits this file.

| | |
|---|---|
{rows}
{body}
## Machine block

```yaml
{block}
```
"""


def main(argv: list[str]) -> int:
    if len(argv) != 6:
        print(__doc__)
        return 1
    template, led, dec, registry, profile = Path(argv[1]), Path(argv[2]), Path(argv[3]), Path(argv[4]), argv[5]
    out = io.StringIO()
    with redirect_stdout(out):
        clean = ledger.check(template, led, dec) == 0
    if not clean:
        print(out.getvalue())
        print("refused: the ledger does not check clean, so nothing is generated")
        return 1

    qs = ledger.questions(led)
    a = {qid: (ledger.read_yaml(v["raw"]) if v["raw"] is not None else None) for qid, v in qs.items()}
    answered = {qid: v for qid, v in a.items() if v is not None}
    domain = a["P-1"]["name"]
    ns, name = domain, domain.upper()
    led_id = re.search(r"identity: `([^`]+)`", led.read_text()).group(1)
    owner = a["B-1"]["owner"]
    claim = a["B-2"]
    if "concern" not in claim:
        print("refused: only a domain that is a concern is generated so far")
        return 1
    authority = claim["concern"]["of"]
    prefix = "".join(p[0] for p in domain.split("_")).upper()
    if not re.fullmatch(r"[A-Z]{2,3}", prefix):
        print(f"refused: the prefix {prefix!r} from {domain!r} is not two or three letters")
        return 1

    def trace(*qids: str) -> str:
        lines = [f"  provenance:\n    ledger: {led_id}\n    answers:"]
        for qid in qids:
            lines.append(f"      - {{question: {qid}, digest: {ledger.digest(answered[qid])}}}")
        return "\n".join(lines)

    base = registry / "domain-policy"
    written = []

    # the domain profile
    dpnp = f"{ns}::DPNP_{name}_V0"
    deps = a["B-3"] or []
    block = envelope(dpnp, "domain_profile", authority, profile, owner) + f"""
declaration:
  domain: {domain}
  change: {a["P-1"]["change"]}
  subjects: {q(a["P-2"]["statement"])}
  authority_claim:
    concern_of: {authority}
  depends_on: [{", ".join(f"{{domain: {d['domain']}, surface: {d['surface']}}}" for d in deps)}]
  kinds_proposed: []
{trace("P-1", "P-2", "B-2", "B-3")}"""
    body = f"""
## The domain

**{domain} is a concern of `{authority}`.** {a["P-2"]["statement"]}

It leaves out: {a["P-2"].get("leaves_out", "nothing stated")}
"""
    written.append((base / "DOMAIN_PROFILE" / f"DPNP_{name}_V0.md", page(
        f"DPNP_{name}_V0 — Domain profile: {domain}", dpnp,
        f"This profile says what the domain `{domain}` is, what it owns, and whose concern it is.",
        [("Kind", "`domain_profile`, code `DPNP`"), ("Lane", "Domain policy"), ("Authority", f"`{authority}`"),
         ("Governed by", f"`{profile}`"), ("From", f"`{led_id}`, questions P-1, P-2, B-2 and B-3")],
        body, block)))

    # the domain constitution and its invariants
    dpcn = f"{ns}::DPCN_{name}_V0"
    rows, conds, invariants = [], [], []
    for n, rule in enumerate(a["O-2"] or [], 1):
        req = f"{prefix}-{n}"
        op = rule["applies_to"]
        cond = f"{word(op)}_rule_{n}"
        title = f"{op}, rule {n}"
        rows.append(f"    - {{requirement: {req}, title: {q(title)}, checked: execution, refuses_when: {cond}, evidence: observational}}")
        conds.append(f"""    - condition: {cond}
      over: request
      operation: {word(op)}
      check: {q(rule["holds"])}
      says: {q("'" + rule["refuses_with"] + "'")}""")
        ivid = f"{ns}::DPIV_{prefix}_{n}_V0"
        iblock = envelope(ivid, "domain_invariant", authority, dpcn, owner) + f"""
declaration:
  constitution: {dpcn}
  requirement: [{req}]
  checked: execution
  refuses_when: {cond}
  title: {q(title)}"""
        invariants.append((base / "DOMAIN_INVARIANT" / f"DPIV_{prefix}_{n}_V0.md", page(
            f"DPIV_{prefix}_{n}_V0 — {title}", ivid,
            f"This invariant asserts rule {req} of `{dpcn}`: `{rule['holds']}`. When it fails, the "
            f"request is refused with \"{rule['refuses_with']}\"",
            [("Kind", "`domain_invariant`, code `DPIV`"), ("Lane", "Domain policy"), ("Constitution", f"`{dpcn}`"),
             ("Requirement", req), ("Checked", "`execution`, against each request"), ("Refused when", f"`{cond}`")],
            "", iblock)))
    if not rows:
        print("refused: the ledger states no rule, so there is no constitution to generate")
        return 1
    block = envelope(dpcn, "domain_constitution", authority, dpnp, owner) + f"""
declaration:
  restates:
    ledger: {led_id}
    digest: {ledger.digest(answered["O-2"])}
  applies_to: [domain_behavior]
  enforcement:
{chr(10).join(rows)}
  conditions:
{chr(10).join(conds)}"""
    table = "\n".join(f"| {prefix}-{n} | `{r['applies_to']}` | `{r['holds']}` | {r['refuses_with']} |"
                      for n, r in enumerate(a["O-2"], 1))
    body = f"""
## Its rules

**Each rule of the ledger's O-2 is one row, and one condition in the condition language.** The
condition runs against each request, and refuses it when the check fails.

| Rule | Operation | Holds when | Otherwise |
|---|---|---|---|
{table}
"""
    written.append((base / "DOMAIN_CONSTITUTION" / f"DPCN_{name}_V0.md", page(
        f"DPCN_{name}_V0 — Domain constitution: {domain}", dpcn,
        f"This constitution holds the rules of the domain `{domain}`.",
        [("Kind", "`domain_constitution`, code `DPCN`"), ("Lane", "Domain policy"), ("Authority", f"`{authority}`"),
         ("Governed by", f"`{dpnp}`"), ("Restates", f"`{led_id}`, question O-2")],
        body, block)))
    written += invariants

    for path, text in written:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
