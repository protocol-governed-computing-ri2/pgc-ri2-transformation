"""Generate a domain's semantic model from its ledger: one object type per state, one link type per link.

    python3 -I tools/generator/generate_models.py <template> <ledger> <decisions> <registry>

It checks the ledger first (tools/ledger/ledger.py) and writes nothing unless the ledger checks clean.
The ledger must answer template V1 or later, which asks C-4. Then it writes, under
<registry>/domain-policy/:

- OBJECT_TYPE/DPOT_<STATE>_V0.md, one per state of C-1, under `PPKC_OBJECT_TYPE_V0`;
- LINK_TYPE/DPLT_<LINK>_V0.md, one per link of C-4, under `PPKC_LINK_TYPE_V0`.

Each artifact names the C-1 or C-4 item it comes from by digest, so a change elsewhere in the ledger
leaves it as it is. A domain with no states and no links gets no file. The same ledger always gives
the same bytes. Nobody edits what it writes. Uses only the Python standard library.
"""

from __future__ import annotations

import io
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "generator", "checker", "tests")]
import ledger  # noqa: E402

UNIQUE = {"the service": "service", "account": "owner"}
GOES = {"ends the link": "ends_the_link", "removes the other": "removes_the_other", "refuses": "refuses"}


def refuse(what: str) -> None:
    raise SystemExit(f"refused: {what}")


def word(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


def q(s: str) -> str:
    if '"' in s or "\n" in s:
        refuse(f"{s[:40]!r} holds a double quote or a new line")
    return f'"{s}"'


def words(xs) -> str:
    return "[" + ", ".join(word(x) for x in xs) + "]"


def envelope(identity: str, kind: str, authority: str, profile: str, owner: str) -> str:
    return f"""envelope:
  identity: {identity}
  version: 0
  kind: {kind}
  governance:
    authority: {authority}
    governed_by:
      - {profile}
    proposed_by: domain_designer
    accepted_by: [{word(owner)}]"""


def provenance(ledger_id: str, question: str, item) -> str:
    return f"""  provenance:
    ledger: {ledger_id}
    answers:
      - {{question: {question}, digest: {ledger.digest(item)}}}"""


def page(identity: str, block: str) -> str:
    stem = identity.split("::")[1]
    return f"# {stem}\n\nidentity: `{identity}`\n\n## Machine block\n\n```yaml\n{block}\n```\n"


def object_type(st: dict, ns: str, head: str, prov: str) -> str:
    ident = st.get("identity")
    if isinstance(ident, list):
        identity = words(ident)
    elif isinstance(ident, str) and "the service assigns" in ident:
        identity = "assigned"
    else:
        refuse(f"C-1 {st.get('state')!r}: identity names neither fields nor an identifier the service assigns")
    lines = [head, "declaration:", f"  object: {word(st['state'])}", f"  identity: {identity}", "  fields:"]
    for name, f in (st.get("fields") or {}).items():
        if not isinstance(f, dict):
            refuse(f"C-1 {st['state']!r}: field {name!r} gives no type and role")
        parts = [f"name: {word(name)}", f"type: {f.get('type')}", f"role: {f.get('role')}",
                 f"required: {'true' if f.get('required') else 'false'}"]
        if f.get("unique_within") is not None:
            if f["unique_within"] not in UNIQUE:
                refuse(f"C-1 {st['state']!r}: unique_within {f['unique_within']!r} is neither the service nor the owner")
            parts.append(f"unique_within: {UNIQUE[f['unique_within']]}")
        if f.get("refuses_with") is not None:
            parts.append(f"refuses_with: {q(f['refuses_with'])}")
        lines.append("    - {" + ", ".join(parts) + "}")
    if st.get("object_owner") is not None:
        lines.append(f"  object_owner: {word(st['object_owner'])}")
    lines.append(f"  store_owner: {ns}::DPNP_{word(ns).upper()}_V0")
    life = st.get("lifecycle") or {}
    lines += ["  lifecycle:", f"    states: {words(life.get('states') or [])}",
              f"    initial: {words(life.get('initial') or [])}", f"    final: {words(life.get('final') or [])}",
              "    transitions:"]
    for t in life.get("transitions") or []:
        frm = f"from: {word(t['from'])}, " if t.get("from") is not None else ""
        lines.append(f"      - {{{frm}to: {word(t.get('to'))}, by: {word(t.get('by'))}}}")
    return "\n".join(lines) + "\n" + prov


def link_type(lk: dict, ns: str, head: str, prov: str) -> str:
    for side in ("when_from_goes", "when_to_goes"):
        if lk.get(side) not in GOES:
            refuse(f"C-4 {lk.get('link')!r}: {side} {lk.get(side)!r} is not one of {', '.join(GOES)}")
    return "\n".join([
        head, "declaration:", f"  link: {word(lk['link'])}",
        f"  from: {ns}::DPOT_{word(lk['from']).upper()}_V0",
        f"  to: {ns}::DPOT_{word(lk['to']).upper()}_V0",
        f"  cardinality: {word(lk.get('cardinality'))}",
        f"  when_from_goes: {GOES[lk['when_from_goes']]}",
        f"  when_to_goes: {GOES[lk['when_to_goes']]}",
    ]) + "\n" + prov


def main(template: Path, ledger_path: Path, decisions: Path, registry: Path) -> int:
    out = io.StringIO()
    with redirect_stdout(out):
        status = ledger.check(template, ledger_path, decisions)
    if status != 0:
        print(out.getvalue(), end="")
        refuse("the ledger does not check clean")
    qs = ledger.questions(ledger_path)
    if "C-4" not in qs:
        refuse("the ledger answers a template that asks no C-4; it needs template V1 or later")
    ans = {qid: ledger.read_yaml(q_["raw"]) if q_["raw"] is not None else None for qid, q_ in qs.items()}
    ledger_id = ledger.header(ledger_path)["identity"]
    ns = ledger_id.split("::")[0]
    b2 = ans["B-2"] or {}
    authority = (b2.get("concern") or {}).get("of") if "concern" in b2 else f"{ns}::DPAU_{word(ns).upper()}_V0"
    profile = f"{ns}::DPNP_{word(ns).upper()}_V0"
    owner = (ans["B-1"] or {}).get("owner", "")
    written = []
    for st in ans["C-1"] or []:
        ident = f"{ns}::DPOT_{word(st['state']).upper()}_V0"
        head = envelope(ident, "object_type", authority, profile, owner)
        body = object_type(st, ns, head, provenance(ledger_id, "C-1", st))
        written.append((registry / "domain-policy" / "OBJECT_TYPE" / f"{ident.split('::')[1]}.md", page(ident, body)))
    for lk in ans["C-4"] or []:
        ident = f"{ns}::DPLT_{word(lk['link']).upper()}_V0"
        head = envelope(ident, "link_type", authority, profile, owner)
        body = link_type(lk, ns, head, provenance(ledger_id, "C-4", lk))
        written.append((registry / "domain-policy" / "LINK_TYPE" / f"{ident.split('::')[1]}.md", page(ident, body)))
    for path, text in written:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        print(f"wrote {path}")
    print(f"{len(written)} artifacts")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(*map(Path, sys.argv[1:])))
