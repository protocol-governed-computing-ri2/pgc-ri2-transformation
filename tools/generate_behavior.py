"""Generate a domain's behavior lane from its ledger.

    python3 -I tools/generate_behavior.py <template> <ledger> <decisions> <registry> <inspect> <baseline>

It checks the ledger first (tools/ledger.py) and writes nothing unless the ledger checks clean.
Then it writes, under <registry>/domain-behavior/, one artifact per kind the ledger calls for:

| Kind | From |
|---|---|
| `DBAC` actor | B-4, and how the baseline's interaction binding identifies a caller |
| `DBIN` intent | O-1 |
| `DBTI` ingress | B-5, B-6, P-3, O-1 |
| `DBTE` egress | B-6, P-3, O-1 |
| `DBWF` workflow | O-1, its `ends`, and C-3's `when_it_fails` |
| `DBCC` capability contracts | O-1 (one `check` step for its rules), C-2, C-3 |
| `DBCT` transform | C-2 |
| `DBCS` side effect | C-3 |

<baseline> is the sealed snapshot the domain arrives on, and <inspect> the inspector that reads it
(`tools/baseline.py`). The generator reads the platform only from there: the one interaction binding
the baseline holds. It writes no `DBEV` while O-4 is empty, and no `DBRB`: a runtime binding names a component, which
arrives with conformance. The same ledger always gives the same bytes. Nobody edits what it writes.
Uses only the Python standard library.
"""

from __future__ import annotations

import io
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ledger  # noqa: E402
from baseline import Baseline  # noqa: E402

TOOL = "tools/generate_behavior.py"


def q(s: str) -> str:
    if '"' in s or "\n" in s:
        raise SystemExit(f"refused: {s[:40]!r} holds a double quote or a new line")
    return f'"{s}"'


def word(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


def refuse(why: str) -> int:
    print(f"refused: {why}")
    return 1


def main(argv: list[str], baseline: Baseline | None = None) -> int:
    if len(argv) != 7:
        print(__doc__)
        return 1
    template, led, dec, registry = Path(argv[1]), Path(argv[2]), Path(argv[3]), Path(argv[4])
    baseline = baseline or Baseline(Path(argv[5]), Path(argv[6]))
    out = io.StringIO()
    with redirect_stdout(out):
        clean = ledger.check(template, led, dec) == 0
    if not clean:
        print(out.getvalue())
        return refuse("the ledger does not check clean, so nothing is generated")

    qs = ledger.questions(led)
    a = {qid: (ledger.read_yaml(v["raw"]) if v["raw"] is not None else None) for qid, v in qs.items()}
    led_id = re.search(r"identity: `([^`]+)`", led.read_text()).group(1)
    ns = a["P-1"]["name"]
    authority = a["B-2"]["concern"]["of"]
    profile = f"{ns}::DPNP_{ns.upper()}_V0"
    owner = word(a["B-1"]["owner"])
    identifies = baseline.declaration(baseline.only("interaction_binding"))["actor_identity"]
    identified_by = {"declared_by_caller": "declared_name", "verified_credential_at_adapter": "verified_credential"}[identifies]
    terms = {t["term"]: t["means"] for t in a["T-1"]}

    def ident(code: str, name: str) -> str:
        return f"{ns}::{code}_{word(name).upper()}_V0"

    def trace(*qids: str) -> str:
        rows = []
        for qid in qids:
            v = a[qid]
            for item in (v if isinstance(v, list) else [v]):
                rows.append(f"      - {{question: {qid}, digest: {ledger.digest(item)}}}")
        return "  provenance:\n    ledger: " + led_id + "\n    answers:\n" + "\n".join(rows)

    def holds_for(kind: str) -> str:
        """The field-language shape of a declared type."""
        shapes = {"whole_number": "{required: true, holds: number}",
                  "list of whole_number": "{required: true, holds: list, of: number}"}
        if kind not in shapes:
            raise SystemExit(f"refused: the type {kind!r} is not one this generator knows")
        return shapes[kind]

    files: list[tuple[str, str, str, str, str]] = []   # (kind folder, identity, kind, title, declaration)

    def add(folder: str, identity: str, kind: str, title: str, declaration: str) -> None:
        files.append((folder, identity, kind, title, declaration))

    if a["O-4"]:
        return refuse("O-4 announces events, and this generator writes no events yet")
    if len(a["O-1"]) != 1:
        return refuse("this generator handles one operation; the ledger declares several")
    op = a["O-1"][0]
    opw = word(op["operation"])
    inputs = {word(k): v for k, v in op["inputs"].items()}
    in_defs = "\n".join(f"    {k}: {{required: {'true' if v.get('required') else 'false'}, holds: {v['type']}}}" for k, v in inputs.items())

    # actors
    for act in a["B-4"]:
        aid = ident("DBAC", act["actor"])
        add("ACTOR", aid, "actor", f"Actor: {act['actor']}", f"""declaration:
  actor: {word(act['actor'])}
  identified_by: {identified_by}
  declared_as: {q(act['actor'])}
{trace("B-4")}""")

    # intent
    din = ident("DBIN", op["operation"])
    add("INTENT", din, "intent", f"Intent: {op['operation']}", f"""declaration:
  operation: {opw}
  inputs:
{in_defs}
{trace("O-1")}""")

    # ingress and egress
    auth = next(x for x in a["B-5"] if x["operation"] == op["operation"])
    pub = next(x for x in a["B-6"] if x["operation"] == op["operation"])
    enters = next(iter(a["P-3"]))["enters"]
    norm_in = "\n".join(f"    - {{input: {word(k)}, from: {q(f'the {k} entry, as the person typed it: {enters[k]}')}}}" for k in op["inputs"])
    add("TRANSPORT_INGRESS", ident("DBTI", op["operation"]), "transport_ingress", f"Ingress: {pub['public_name']}", f"""declaration:
  operation_identity: {pub['public_name']}
  intent: {din}
  authorization:
    when: {q(auth['when'])}
    refuses_with: {q(auth['refuses_with'])}
    checked: before_the_entries
  normalization:
{norm_in}
{trace("B-5", "B-6", "P-3", "O-1")}""")
    sees = next(iter(a["P-3"]))["sees"]
    classes = "\n".join(f"    - {{outcome: {word(k)}, result_class: {v}}}" for k, v in pub["result_classes"].items())
    norm_out = "\n".join(f"    - {{output: {word(k)}, to: {q(v)}}}" for k, v in sees.items())
    add("TRANSPORT_EGRESS", ident("DBTE", op["operation"]), "transport_egress", f"Egress: {pub['public_name']}", f"""declaration:
  operation_identity: {pub['public_name']}
  intent: {din}
  result_classes:
{classes}
  normalization:
{norm_out}
{trace("B-6", "P-3", "O-1")}""")

    # capabilities
    comp = a["C-2"][0]
    effect = a["C-3"][0]
    dbct, dbcs = ident("DBCT", comp["by"]), ident("DBCS", effect["by"])
    check, work, append = ident("DBCC", f"check {op['operation']}"), ident("DBCC", comp["by"]), ident("DBCC", effect["by"])
    out_defs = "\n".join(f"    {word(v)}: {holds_for(comp['types'][v])}" for v in comp["value"])
    outcome_rows = lambda outs, outputs, failure="false": "\n".join(
        f"    - outcome: {word(o)}\n      failure: {failure}\n      outputs:\n{outputs}" for o in outs)
    nested = "\n".join("      " + l.strip() if False else "        " + l.strip() for l in out_defs.splitlines())
    budget = comp["budget"]
    add("DOMAIN_CAPABILITY_TRANSFORM", dbct, "domain_capability_transform", f"Transform: {comp['by']}", f"""declaration:
  realizes: {work}
  inputs:
{in_defs}
  outputs:
{out_defs}
  outcomes:
{outcome_rows(comp['outcomes'], nested)}
  budget:
    default_steps: {budget['default_steps']}
    request_may_set: {'true' if budget['request_may_set'] else 'false'}
    maximum_steps: {budget['maximum_steps']}
  determinism: deterministic
  imports: none
{trace("C-2")}""")
    w_defs = "\n".join(f"    {word(k)}: {holds_for(v['type'])}" for k, v in effect["writes"].items())
    if "append only" not in effect["mode"]:
        return refuse(f"C-3's mode {effect['mode']!r} is not one this generator knows")
    add("DOMAIN_CAPABILITY_SIDE_EFFECT", dbcs, "domain_capability_side_effect", f"Side effect: {effect['by']}", f"""declaration:
  realizes: {append}
  inputs:
{w_defs}
  outcomes:
    - outcome: appended
      failure: false
      outputs: {{}}
    - outcome: not_appended
      failure: true
      outputs: {{}}
  effect:
    external: mutating
    mode: append_only
    removed_by: {q(effect['removed_by'])}
  determinism: deterministic
  idempotent: false
  imports: [mutate_external]
{trace("C-3")}""")

    # capability contracts: each transform and side effect names the contract it realizes
    in_nested = "\n".join("        " + l.strip() for l in in_defs.splitlines())
    add("CAPABILITY_CONTRACT", check, "capability_contract", f"Contract: check {op['operation']}", f"""declaration:
  inputs:
{in_defs}
  blocks: [check]
  outcomes:
    - outcome: passed
      failure: false
      outputs:
{in_nested}
    - outcome: refused
      failure: true
      outputs: {{}}
{trace("O-1", "O-2")}""")
    add("CAPABILITY_CONTRACT", work, "capability_contract", f"Contract: {comp['by']}", f"""declaration:
  inputs:
{in_defs}
  blocks: [form]
  outcomes:
{outcome_rows(comp['outcomes'], nested)}
{trace("C-2")}""")
    add("CAPABILITY_CONTRACT", append, "capability_contract", f"Contract: {effect['by']}", f"""declaration:
  inputs:
{w_defs}
  blocks: [write]
  outcomes:
    - outcome: appended
      failure: false
      outputs: {{}}
    - outcome: not_appended
      failure: true
      outputs: {{}}
{trace("C-3")}""")

    # the workflow
    ends = []
    for o in comp["outcomes"]:
        to = op["ends"][o]
        m = re.fullmatch(r"(.+), then (.+)", to)
        if m:
            if m.group(1) != effect["by"]:
                return refuse(f"O-1 ends {o!r} with {m.group(1)!r}, which no capability in C-3 does")
            ends.append(f"        - {{outcome: {word(o)}, next: {append}}}")
            after = word(m.group(2))
        else:
            ends.append(f"        - {{outcome: {word(o)}, next: {{end: {word(to)}}}}}")
    if word(effect["after"]) != after:
        return refuse("C-3's after does not match the outcome O-1 reaches through it")
    failed = word(effect["when_it_fails"]["outcome"])
    add("WORKFLOW", ident("DBWF", op["operation"]), "workflow", f"Workflow: {op['operation']}", f"""declaration:
  intent: {din}
  outcomes: [{", ".join(word(o) for o in op['outcomes'])}]
  steps:
    - contract: {check}
      on:
        - {{outcome: passed, next: {work}}}
        - {{outcome: refused, next: {{end: refused}}}}
    - contract: {work}
      on:
{chr(10).join(ends)}
    - contract: {append}
      on:
        - {{outcome: appended, next: {{end: {after}}}}}
        - {{outcome: not_appended, next: {{end: {failed}}}}}
{trace("O-1", "C-3")}""")

    base = registry / "domain-behavior"
    for folder, identity, kind, title, declaration in files:
        name = identity.split("::")[1]
        text = f"""# {name} — {title}

identity: `{identity}`

`{TOOL}` wrote this artifact from `{led_id}`. Nobody edits this file. A change of mind is a change
to the ledger.

| | |
|---|---|
| **Kind** | `{kind}` |
| **Lane** | Domain behavior |
| **Authority** | `{authority}` |
| **Governed by** | `{profile}` |

## Machine block

```yaml
envelope:
  identity: {identity}
  version: 0
  kind: {kind}
  governance:
    authority: {authority}
    governed_by:
      - {profile}
    proposed_by: domain_designer
    accepted_by: [{owner}]
{declaration}
```
"""
        path = base / folder / f"{name}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
