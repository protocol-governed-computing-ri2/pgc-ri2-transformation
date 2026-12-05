"""Generate a domain's behavior lane from its ledger.

    python3 -I tools/lanes/ledger_to_behavior.py <template> <ledger> <decisions> <registry> <inspect> <baseline> [--checks <record.json>... | --before-checks]
    python3 -I tools/lanes/ledger_to_behavior.py intents <template> <ledger> <decisions> <registry>

A ledger that answers template V1 gets the lane for many operations (`lane`): one ingress, egress,
workflow and side effect per operation of O-1, before the component checks.

It checks the ledger first (tools/ledger/check_ledger.py) and writes nothing unless the ledger checks clean.
Then it writes, under <registry>/domain-behavior/, one artifact per kind the ledger calls for:

| Kind | From |
|---|---|
| `DBAC` actor | B-4, and how the baseline's interaction binding identifies a caller |
| `DBIN` intent | O-1, and under template V1 its `affects`, which names C-1 states and C-4 links |
| `DBTI` ingress | B-5, B-6, P-3, O-1 |
| `DBTE` egress | B-6, P-3, O-1 |
| `DBWF` workflow | O-1, its `ends`, and C-3's `when_it_fails`. Each step's inputs come from the step that routes into it, where that step's contract gives a value of the same name, and otherwise from the request (D24) |
| `DBCC` capability contracts | O-1 (one `check` step for its rules), C-2, C-3 |
| `DBCT` transform | C-2, unless its `reads_only` names the domain's secret: then a `DBCS` that imports `keyed_hash` (D48) |
| `DBCS` side effect | C-3 |
| `DBEV` event | O-4. Its operation's `DBWF` names it in `announces` |
| `DERB` domain execution runtime binding | M-1, and the passing component-check record for each capability (`--checks`), under `<registry>/domain-binding/` |

<baseline> is the sealed snapshot the domain arrives on, and <inspect> the inspector that reads it
(`tools/lib/baseline.py`). The generator reads the platform only from there: the one interaction binding
the baseline holds. It writes one `DBEV` for each O-4 answer, and none while O-4 is empty, in either kind of domain. It writes one `DERB` for each M-1
answer, from the one passing component-check record `--checks` gives for that capability: the
binding names the record's module digest and, as provenance, the digest of the record's
determinative part (D20, D30), so a rerun of the same check gives the same binding. Construction
never reads the record (AI-15). `--before-checks` writes every element except the execution runtime bindings,
for the behavior change that the component checks run against. The bindings then arrive as a
change of their own, from the passing records (runbook §9d, §9e). The same inputs always give the same bytes. Nobody edits what it writes.
Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import io
import json
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import check_ledger as ledger  # noqa: E402
from model_view import identity_form  # noqa: E402
from baseline import Baseline  # noqa: E402

TOOL = "tools/lanes/ledger_to_behavior.py"


def says_of(pub: dict, outcome: str) -> str:
    """The sentence a person sees for one outcome, when B-6 gives one (P-3)."""
    said = (pub.get("says") or {}).get(outcome)
    return f", says: {q(said)}" if said else ""


def q(s: str) -> str:
    if '"' in s or "\n" in s:
        raise SystemExit(f"refused: {s[:40]!r} holds a double quote or a new line")
    return f'"{s}"'


def word(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


def refuse(why: str) -> int:
    print(f"refused: {why}")
    return 1


def intent_declaration(op: dict, a: dict, led_id: str, ns: str) -> str:
    """The declaration of one operation's intent: its inputs and, under template V1, the complete
    set of states and links it affects, and the computation it works out first. Its provenance is the
    operation's own O-1 item, and the C-2 item of that computation."""
    inputs = {word(k): v for k, v in op["inputs"].items()}
    lines = ["declaration:", f"  operation: {word(op['operation'])}", "  inputs:"]
    lines += [f"    {k}: {{required: {'true' if v.get('required') else 'false'}, holds: {v['type']}"
              + (f", when_empty: {q(str(v['when_empty']))}" if v.get("when_empty") is not None else "") + "}" for k, v in inputs.items()]
    if op.get("affects"):
        links = {lk["link"] for lk in (a.get("C-4") or [])}
        lines.append("  affects:")
        for name, change in op["affects"].items():
            code = "DPLT" if name in links else "DPOT"
            parts = [f"target: {ns}::{code}_{word(name).upper()}", f"change: {q(change['change'])}"]
            parts += [f"{end}: {word(change[end])}" for end in ("from", "to") if change.get(end) is not None]
            if name in links:
                if change.get("link") not in ("adds", "ends"):
                    raise SystemExit(f"refused: O-1 {op['operation']}: a change to the link {name!r} must say `link: adds` or `link: ends`")
                parts.append(f"link: {change['link']}")
            lines.append("    - {" + ", ".join(parts) + "}")
    comp = next((c for c in a.get("C-2") or [] if c["by"] == op.get("works_out")), None)
    if comp is not None:
        lines.append(f"  works_out: {{from: [{', '.join(word(i) for i in comp['from'])}], gives: [{', '.join(word(v) for v in comp['value'])}]}}")
    lines += ["  provenance:", f"    ledger: {led_id}", "    answers:",
              f"      - {{question: O-1, digest: {ledger.digest(op)}}}"]
    if comp is not None:
        lines.append(f"      - {{question: C-2, digest: {ledger.digest(comp)}}}")
    return "\n".join(lines)


def write_files(files: list, registry: Path, led_id: str, authority: str, profile: str, owner: str) -> None:
    for folder, identity, kind, title, declaration in files:
        base = registry / ("domain-binding" if kind == "domain_execution_runtime_binding" else "domain-behavior")
        name = identity.split("::")[1]
        text = f"""# {identity}: generated by {TOOL} from {led_id}. Nobody edits this file.
envelope:
  identity: {identity}
  kind: {kind}
  governance:
    authority: {authority}
    governed_by:
      - {profile}
    proposed_by: domain_designer
    accepted_by: [{owner}]
{declaration}
"""
        path = base / folder / f"{name}.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        print(f"wrote {path}")

def intents(argv: list[str]) -> int:
    """Write only the intents, one per operation of O-1, for a domain whose other behavior the
    generator cannot write yet."""
    if len(argv) != 6:
        print(__doc__)
        return 1
    template, led, dec, registry = Path(argv[2]), Path(argv[3]), Path(argv[4]), Path(argv[5])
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
    files = [("INTENT", f"{ns}::DBIN_{word(op['operation']).upper()}", "intent", f"Intent: {op['operation']}",
              intent_declaration(op, a, led_id, ns)) for op in a["O-1"]]
    write_files(files, registry, led_id, a["B-2"]["concern"]["of"], f"{ns}::DPNP_{ns.upper()}", word(a["B-1"]["owner"]))
    return 0


BLOCKS = {"create": "write", "change": "change", "read": "read", "query": "query"}

# what an outside system's answer gives, in the field language (C-6)
OUTSIDE_TYPES = {"text": "{required: true, holds: text}", "yes or no": "{required: true, holds: yes_no}",
                 "list of message summaries": "{required: true, holds: list, of: mapping}"}


def lane(argv: list[str], baseline: Baseline | None = None) -> int:
    """The behavior lane of a domain whose ledger answers template V1 with states: one ingress, egress,
    workflow and side effect for each operation of O-1. Each side effect is the operation's action. It
    reaches the domain's records only through the platform's door, `store_records`, and carries the
    operation's whole `affects`. The runtime finds the caller's account through the ingress, so no step
    names the caller. The execution runtime bindings wait for the component checks."""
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
    authority, profile, owner = a["B-2"]["concern"]["of"], f"{ns}::DPNP_{ns.upper()}", word(a["B-1"]["owner"])
    identifies = baseline.declaration(baseline.only("interaction_binding"))["actor_identity"]
    # a record identified by a keyed address needs the platform's keyed-hash door (D49)
    for st in a.get("C-1") or []:
        if identity_form(st.get("identity")) == "keyed_address" and not baseline.serves("keyed_hash"):
            return refuse(f"C-1 {st['state']!r} is identified by a keyed address, and the baseline {baseline.identity} "
                          "offers no door that serves keyed_hash")
    identified_by = {"declared_by_caller": "declared_name", "verified_credential_at_adapter": "verified_credential"}[identifies]
    states = {st["state"]: st for st in a["C-1"] or []}
    rules = {r["applies_to"] for r in a["O-2"] or []}
    outside = {i["operation"]: i for i in a.get("C-6") or []}

    def ident(code: str, name: str) -> str:
        return f"{ns}::{code}_{word(name).upper()}"

    def trace(*items: tuple[str, object]) -> str:
        rows = "\n".join(f"      - {{question: {qid}, digest: {ledger.digest(item)}}}" for qid, item in items)
        return f"  provenance:\n    ledger: {led_id}\n    answers:\n{rows}"

    def defs(fields: dict, indent: str) -> str:
        return "\n".join(f"{indent}{k}: {v}" for k, v in fields.items()) if fields else ""

    def block(name: str, fields: dict, indent: str) -> str:
        return f"{indent[:-2]}{name}:\n{defs(fields, indent)}" if fields else f"{indent[:-2]}{name}: {{}}"

    def announces(name: str) -> str:
        """The workflow's `announces` line, naming each event O-4 gives its operation, or nothing."""
        events = sorted(ident("DBEV", e["event"]) for e in a.get("O-4") or [] if e["operation"] == name)
        return f"  announces: [{', '.join(events)}]\n" if events else ""

    files: list = []
    for act in a["B-4"]:
        files.append(("ACTOR", ident("DBAC", act["actor"]), "actor", f"Actor: {act['actor']}", f"""declaration:
  actor: {word(act['actor'])}
  identified_by: {identified_by}
  declared_as: {q(act['actor'])}
{trace(("B-4", act))}"""))

    for op in a["O-1"]:
        name, opw = op["operation"], word(op["operation"])
        din, dbcc, dbcs = ident("DBIN", name), ident("DBCC", name), ident("DBCS", name)
        auth = next(x for x in a["B-5"] if x["operation"] == name)
        if auth.get("refuses_with") is None:
            return refuse(f"B-5 {name}: the authorization gives no refuses_with, the message a caller it refuses sees")
        pub = next(x for x in a["B-6"] if x["operation"] == name)
        inputs = {word(k): f"{{required: {'true' if v.get('required') else 'false'}, holds: {v['type']}}}" for k, v in op["inputs"].items()}
        files.append(("INTENT", din, "intent", f"Intent: {name}", intent_declaration(op, a, led_id, ns)))

        # ingress: the authorization, the caller's account, and the records that account must own.
        # The account is the one state that owns others. The caller's name finds it, through its one
        # field unique within the service. Only an operation that creates the account admits a
        # caller who has none.
        owners = {st["object_owner"] for st in states.values() if st.get("object_owner")}
        guard = ""
        if owners:
            if len(owners) != 1 or next(iter(owners)) not in states:
                return refuse(f"C-1: the states name owners {sorted(owners)}; the caller's account must be one state C-1 declares")
            account = states[next(iter(owners))]
            keys = [f for f, d in account["fields"].items() if d.get("unique_within") == "the service"]
            if len(keys) != 1:
                return refuse(f"C-1 {account['state']}: one field must be unique within the service, to find the caller's account")
            creates = any(t == account["state"] and "from" not in (c or {}) for t, c in (op.get("affects") or {}).items())
            guard = f"\n    account: {{object_type: {ident('DPOT', account['state'])}, field: {word(keys[0])}, if_none: {'admit' if creates else 'refuse'}}}"
            if auth.get("on_record"):
                if any(i not in states or states[i].get("object_owner") != account["state"] for i in auth["on_record"]):
                    return refuse(f"B-5 {name}: on_record names {auth['on_record']}, which must be states the account owns")
                rows = "\n".join(f"      - {{input: {word(i)}, object_type: {ident('DPOT', i)}}}" for i in auth["on_record"])
                guard += f"\n    on_record:\n{rows}"
        elif auth.get("on_record"):
            return refuse(f"B-5 {name}: on_record names records, and no state C-1 declares has an owner")
        norm = "\n".join(f"    - {{input: {word(k)}, from: {q(v.get('means', k))}}}" for k, v in op["inputs"].items())
        files.append(("TRANSPORT_INGRESS", ident("DBTI", name), "transport_ingress", f"Ingress: {pub['public_name']}", f"""declaration:
  operation_identity: {pub['public_name']}
  intent: {din}
  authorization:
    when: {q(auth['when'])}
    refuses_with: {q(auth['refuses_with'])}
    checked: before_the_entries{guard}
  normalization:{(chr(10) + norm) if norm else ' []'}
{trace(("B-5", auth), ("B-6", pub), ("O-1", op))}"""))

        # the computation the operation works out first (O-1 `works_out`, C-2), whose values the
        # action takes beside the operation's inputs. Its outcomes that end the operation never
        # reach the action
        comp = next((c for c in a.get("C-2") or [] if c["by"] == op.get("works_out")), None)
        computed, stopped, act_inputs = {}, set(), inputs
        if comp is not None:
            unknown = sorted({comp["types"][v] for v in comp["value"]} - {"text"})
            if unknown:
                return refuse(f"C-2 {comp['by']}: the types {unknown} are not ones this generator knows in a domain that remembers state")
            computed = {word(v): "{required: true, holds: text}" for v in comp["value"]}
            stopped = {to for to in (op.get("ends") or {}).values() if to != "goes on"}
            act_inputs = inputs | computed

        # the action: the operation's side effect, and its outcomes
        acts = [o for o in op["outcomes"] if o != "refused" and o not in stopped]
        if name in outside:
            o6 = outside[name]
            unknown_types = sorted({v["type"] for v in (o6.get("gives") or {}).values()} - set(OUTSIDE_TYPES))
            if unknown_types:
                return refuse(f"C-6 {name}: the types {unknown_types} are not ones this generator knows")
            outputs = {word(k): OUTSIDE_TYPES[v["type"]] for k, v in (o6.get("gives") or {}).items()}
            door, request = baseline.door(o6["asks"])
            ends = o6.get("answers") or {}
            unknown_answers = sorted(set(ends) - {d["outcome"] for d in door["outcomes"]})
            if unknown_answers:
                return refuse(f"C-6 {name}: the door {door['serves']} gives no answer {unknown_answers}")
            succeeds = {o for d in door["outcomes"] if not d["failure"] for w, o in ends.items() if w == d["outcome"]}
            shown_when = ends.get("answered")
            missing = [o for o in acts if o not in ends.values()]
            if missing:
                return refuse(f"C-6 {name}: no answer ends with {missing}")
            rows = "\n".join(f"    - outcome: {word(o)}\n      failure: {'false' if o in succeeds else 'true'}\n"
                             + block("outputs", outputs if o == shown_when else {}, "        ") for o in acts)
            files.append(("CAPABILITY_CONTRACT", dbcc, "capability_contract", f"Contract: {name}", f"""declaration:
  inputs:
{defs(inputs, "    ")}
  blocks: [{request['blocks']}]
  outcomes:
{rows}
{trace(("O-1", op), ("C-6", o6))}"""))
            files.append(("DOMAIN_CAPABILITY_SIDE_EFFECT", dbcs, "domain_capability_side_effect", f"Side effect: {name}", f"""declaration:
  realizes: {dbcc}
  inputs:
{defs(inputs, "    ")}
  outcomes:
{rows}
  effect:
    external: {'observing' if door['serves'] == 'observe_external' else 'mutating'}
    reaches: {ledger.REACHES[o6['reaches']]}
    asks: {o6['asks']}
  determinism:
    captures: [outside]
  idempotent: {'true' if request['repeats_safely'] else 'false'}
  imports: [{door['serves']}]
{trace(("O-1", op), ("C-6", o6))}"""))
        else:
            # a create gives the new record's identifier; the account's own stays with the platform
            creates_account = op["does"] == "create" and states.get(op["thing"], {}) and any(st.get("object_owner") == op["thing"] for st in states.values())
            outputs = {"create": {} if creates_account else {"id": "{required: true, holds: text}"},
                       "read": {word(f): "{required: true, holds: text}" for f, d in states.get(op["thing"], {}).get("fields", {}).items()
                                if word(f) != word(states.get(op["thing"], {}).get("object_owner", ""))},
                       "query": {"records": "{required: true, holds: list, of: mapping}"}}.get(op["does"], {})
            # a create of several records gives each other one's identifier under its state; a read
            # gives each link it shows as a list of the records it joins
            if op["does"] == "create":
                outputs |= {word(x): "{required: true, holds: text}" for x, af in (op.get("affects") or {}).items()
                            if x in states and x != op["thing"] and (af or {}).get("from") is None}
            if op["does"] == "read":
                outputs |= {word(lk): "{required: true, holds: list, of: mapping}" for lk in op.get("shows") or []}
            rows = "\n".join(f"    - outcome: {word(o)}\n      failure: {'true' if o.startswith('refused') else 'false'}\n"
                             + block("outputs", {} if o.startswith(("refused", "no change")) else outputs, "        ") for o in acts)
            files.append(("CAPABILITY_CONTRACT", dbcc, "capability_contract", f"Contract: {name}", f"""declaration:
  inputs:
{defs(act_inputs, "    ")}
  blocks: [{BLOCKS[op['does']]}]
  outcomes:
{rows}
{trace(("O-1", op))}"""))
            reads_only = op["does"] in ("read", "query")
            files.append(("DOMAIN_CAPABILITY_SIDE_EFFECT", dbcs, "domain_capability_side_effect", f"Side effect: {name}", f"""declaration:
  realizes: {dbcc}
  inputs:
{defs(act_inputs, "    ")}
  outcomes:
{rows}
  effect:
    store: domain_records
    access: {'read' if reads_only else 'read_and_write'}
  determinism: deterministic
  idempotent: {'true' if reads_only else 'false'}
  imports: [store_records]
{trace(("O-1", op), *(("C-1", states[t]) for t in (op.get('affects') or {}) if t in states))}"""))

        # the workflow: the rules first, when the operation has any, then the action
        steps = []
        source = "request"
        if name in rules:
            check = ident("DBCC", f"check {name}")
            passed = block("outputs", inputs, "        ")
            files.append(("CAPABILITY_CONTRACT", check, "capability_contract", f"Contract: check {name}", f"""declaration:
  inputs:
{defs(inputs, "    ")}
  blocks: [check]
  outcomes:
    - outcome: passed
      failure: false
{passed}
    - outcome: refused
      failure: true
      outputs: {{}}
{trace(("O-1", op), *(("O-2", r) for r in a["O-2"] if r["applies_to"] == name))}"""))
            fed = "\n".join(f"        - {{input: {k}, from: request, field: {k}}}" for k in inputs)
            steps.append(f"""    - contract: {check}
      inputs:
{fed}
      on:
        - {{outcome: passed, next: {dbcc}}}
        - {{outcome: refused, next: {{end: refused}}}}""")
            source = check
        if comp is not None:
            dbct, work = ident("DBCT", comp["by"]), ident("DBCC", comp["by"])
            gives = block("outputs", computed, "        ")
            rows = "\n".join(f"    - outcome: {word(o)}\n      failure: {'false' if to == 'goes on' else 'true'}\n"
                             + (gives if to == "goes on" else "      outputs: {}") for o, to in op["ends"].items())
            takes = {word(i): f"{{required: true, holds: {op['inputs'][i]['type']}}}" for i in comp["from"]}
            budget = comp["budget"]
            files.append(("CAPABILITY_CONTRACT", work, "capability_contract", f"Contract: {comp['by']}", f"""declaration:
  inputs:
{defs(takes, "    ")}
  blocks: [form]
  outcomes:
{rows}
{trace(("C-2", comp))}"""))
            if ledger.uses_secret(comp):
                # a computation that hashes with the domain's secret is a side effect through the
                # platform's keyed-hash door, never a transform: a transform reads only its inputs (D48)
                if not baseline.serves("keyed_hash"):
                    return refuse(f"C-2 {comp['by']!r} reads the domain's secret, and the baseline {baseline.identity} "
                                  "offers no door that serves keyed_hash")
                files.append(("DOMAIN_CAPABILITY_SIDE_EFFECT", ident("DBCS", comp["by"]), "domain_capability_side_effect",
                              f"Side effect: {comp['by']}", f"""declaration:
  realizes: {work}
  inputs:
{defs(takes, "    ")}
  outcomes:
{rows}
  effect:
    reads: domain_secret
  determinism: deterministic
  idempotent: true
  imports: [keyed_hash]
{trace(("C-2", comp))}"""))
            else:
                files.append(("DOMAIN_CAPABILITY_TRANSFORM", dbct, "domain_capability_transform", f"Transform: {comp['by']}", f"""declaration:
  realizes: {work}
  inputs:
{defs(takes, "    ")}
  outputs:
{defs(computed, "    ")}
  outcomes:
{rows}
  budget:
    default_steps: {budget['default_steps']}
    request_may_set: {'true' if budget['request_may_set'] else 'false'}
    maximum_steps: {budget['maximum_steps']}
  determinism: deterministic
  imports: none
{trace(("C-2", comp))}"""))
            if steps:
                steps[-1] = steps[-1].replace(f"next: {dbcc}}}", f"next: {work}}}")
            fed = "\n".join(f"        - {{input: {k}, from: {source}, field: {k}}}" for k in takes)
            on = "\n".join(f"        - {{outcome: {word(o)}, next: {dbcc if to == 'goes on' else '{end: ' + word(to) + '}'}}}" for o, to in op["ends"].items())
            steps.append(f"""    - contract: {work}
      inputs:
{fed}
      on:
{on}""")
            # the action takes the operation's inputs from the request, and the computed values from
            # the computation, the step that routes to it (EX-7)
            fed = "\n".join(f"        - {{input: {k}, from: {work if k in computed else 'request'}, field: {k}}}" for k in act_inputs)
        else:
            fed = "\n".join(f"        - {{input: {k}, from: {source}, field: {k}}}" for k in inputs)
        ends = "\n".join(f"        - {{outcome: {word(o)}, next: {{end: {word(o)}}}}}" for o in acts)
        steps.append(f"""    - contract: {dbcc}
      inputs:{(chr(10) + fed) if fed else ' []'}
      on:
{ends}""")
        files.append(("WORKFLOW", ident("DBWF", name), "workflow", f"Workflow: {name}", f"""declaration:
  intent: {din}
  outcomes: [{", ".join(word(o) for o in op['outcomes'])}]
  steps:
{chr(10).join(steps)}
{announces(name)}{trace(("O-1", op))}"""))

        # egress: each outcome's class, and what each output becomes
        classes = "\n".join(f"    - {{outcome: {word(k)}, result_class: {v}{says_of(pub, k)}}}" for k, v in pub["result_classes"].items())
        shown = "\n".join(f"    - {{output: {k}, to: {q('the ' + k.replace('_', ' '))}}}" for k in outputs)
        files.append(("TRANSPORT_EGRESS", ident("DBTE", name), "transport_egress", f"Egress: {pub['public_name']}", f"""declaration:
  operation_identity: {pub['public_name']}
  intent: {din}
  result_classes:
{classes}
  normalization:{(chr(10) + shown) if shown else ' []'}
{trace(("B-6", pub), ("O-1", op))}"""))

    # events: one per O-4 answer, carrying the identifier of each state it names. Its operation's
    # workflow names it in `announces`, since an event may refer only to definitional artifacts
    for ev in a["O-4"] or []:
        carries = "\n".join(f"    {word(c)}: {{required: true, holds: text}}" for c in ev.get("carries") or [])
        files.append(("DOMAIN_EVENT", ident("DBEV", ev["event"]), "domain_event", f"Event: {ev['event']}", f"""declaration:
  event: {word(ev['event'])}
  carries:{(chr(10) + carries) if carries else ' {}'}
{trace(("O-4", ev))}"""))

    # runtime bindings: one per M-1 answer, from the side effect's one passing check record
    before_checks = argv[7:] == ["--before-checks"]
    checks = argv[8:] if argv[7] == "--checks" else []
    if not before_checks and argv[7] != "--checks":
        return refuse("give --before-checks, or --checks and the passing component-check records")
    passing: dict[str, list[tuple[str, str]]] = {}
    for name in checks:
        path = Path(name)
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != path.stem:
            return refuse(f"{path.name} is not named by its digest")
        det = json.loads(data)["determinative"]
        if det["record_type"] == "component_check" and det["consequence"] == "admitted":
            passing.setdefault(det["governing_ref"], []).append((det["subject_ref"], ledger.digest(det)))
    operations = {op["operation"] for op in a["O-1"]}
    computations = {c["by"]: ledger.uses_secret(c) for c in a.get("C-2") or []}
    for item in [] if before_checks else a["M-1"] or []:
        if item["capability"] not in operations | set(computations):
            return refuse(f"M-1 binds {item['capability']!r}, which is no operation of O-1 and no computation of C-2")
        # a computation is a transform, unless it reads the domain's secret (D48)
        transform = item["capability"] in computations and not computations[item["capability"]]
        cap = ident("DBCT" if transform else "DBCS", item["capability"])
        found = passing.get(cap, [])
        if len(found) != 1:
            return refuse(f"M-1 binds {item['capability']!r}; give exactly one passing component-check record for {cap} "
                          f"with --checks, not {len(found)}")
        digest, record = found[0]
        files.append(("DOMAIN_EXECUTION_RUNTIME_BINDING", ident("DERB", item["capability"]), "domain_execution_runtime_binding", f"Binding: {item['capability']}", f"""declaration:
  capability: {cap}
  component:
    digest: {digest}
  check:
    record: {record}
  place: {q(item['place'])}
{trace(("M-1", item))}"""))

    write_files(files, registry, led_id, authority, profile, owner)
    return 0


def main(argv: list[str], baseline: Baseline | None = None) -> int:
    if len(argv) > 1 and argv[1] == "intents":
        return intents(argv)
    if len(argv) > 7 and ledger.has_lane(ledger.questions(Path(argv[2]))):
        return lane(argv, baseline)
    before_checks = argv[7:] == ["--before-checks"]
    checks = argv[8:] if len(argv) > 7 and argv[7] == "--checks" else []
    if not before_checks and (len(argv) != 7 + bool(checks) + len(checks) or (len(argv) > 7 and not checks)):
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
    profile = f"{ns}::DPNP_{ns.upper()}"
    owner = word(a["B-1"]["owner"])
    identifies = baseline.declaration(baseline.only("interaction_binding"))["actor_identity"]
    identified_by = {"declared_by_caller": "declared_name", "verified_credential_at_adapter": "verified_credential"}[identifies]
    terms = {t["term"]: t["means"] for t in a["T-1"]}

    def ident(code: str, name: str) -> str:
        return f"{ns}::{code}_{word(name).upper()}"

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
    add("INTENT", din, "intent", f"Intent: {op['operation']}", intent_declaration(op, a, led_id, ns))

    # ingress and egress
    auth = next(x for x in a["B-5"] if x["operation"] == op["operation"])
    if auth.get("refuses_with") is None:
        return refuse(f"B-5 {op['operation']}: the authorization gives no refuses_with, the message a caller it refuses sees")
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
    classes = "\n".join(f"    - {{outcome: {word(k)}, result_class: {v}{says_of(pub, k)}}}" for k, v in pub["result_classes"].items())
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
    if ledger.uses_secret(comp):
        return refuse(f"C-2 {comp['by']!r} reads the domain's secret, which only a domain that remembers state can use yet")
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
    reaches: local_place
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

    # step inputs (D24): from the step that routes here, where its contract gives the value
    def step_inputs(names: list[str], source: str | None, gives: set[str]) -> str | None:
        rows = []
        for k in names:
            if source and k in gives:
                rows.append(f"        - {{input: {k}, from: {source}, field: {k}}}")
            elif source is None and k in inputs:
                rows.append(f"        - {{input: {k}, from: request, field: {k}}}")
            else:
                return None
        return "\n".join(rows)
    check_in = step_inputs(list(inputs), None, set())
    work_in = step_inputs(list(inputs), check, set(inputs))
    append_in = step_inputs([word(k) for k in effect["writes"]], work, {word(v) for v in comp["value"]})
    if append_in is None:
        return refuse(f"C-3 writes a value C-2 does not give: {', '.join(k for k in effect['writes'] if word(k) not in {word(v) for v in comp['value']})}")

    # events: one per O-4 answer, which the workflow names in `announces`. A domain with no states
    # carries no record, so its events carry nothing
    events = []
    for ev in a["O-4"] or []:
        if ev.get("carries"):
            return refuse(f"O-4 {ev['event']!r} carries {ev['carries']}, and a domain with one operation keeps no state to carry")
        events.append(ident("DBEV", ev["event"]))
        add("DOMAIN_EVENT", events[-1], "domain_event", f"Event: {ev['event']}", f"""declaration:
  event: {word(ev['event'])}
  carries: {{}}
  provenance:
    ledger: {led_id}
    answers:
      - {{question: O-4, digest: {ledger.digest(ev)}}}""")
    announces = f"  announces: [{', '.join(sorted(events))}]\n" if events else ""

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
      inputs:
{check_in}
      on:
        - {{outcome: passed, next: {work}}}
        - {{outcome: refused, next: {{end: refused}}}}
    - contract: {work}
      inputs:
{work_in}
      on:
{chr(10).join(ends)}
    - contract: {append}
      inputs:
{append_in}
      on:
        - {{outcome: appended, next: {{end: {after}}}}}
        - {{outcome: not_appended, next: {{end: {failed}}}}}
{announces}{trace("O-1", "C-3")}""")

    # runtime bindings: one per M-1 answer, from the capability's passing check record
    passing: dict[str, list[tuple[str, str]]] = {}
    for name in checks:
        path = Path(name)
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != path.stem:
            return refuse(f"{path.name} is not named by its digest")
        det = json.loads(data)["determinative"]
        if det["record_type"] == "component_check" and det["consequence"] == "admitted":
            passing.setdefault(det["governing_ref"], []).append((det["subject_ref"], ledger.digest(det)))
    capability_of = {comp["by"]: dbct, effect["by"]: dbcs}
    for item in [] if before_checks else a["M-1"] or []:
        cap = capability_of.get(item["capability"])
        if cap is None:
            return refuse(f"M-1 binds {item['capability']!r}, which neither C-2 nor C-3 works out")
        found = passing.get(cap, [])
        if len(found) != 1:
            return refuse(f"M-1 binds {item['capability']!r}; give exactly one passing component-check record for {cap} "
                          f"with --checks, not {len(found)}")
        digest, record = found[0]
        add("DOMAIN_EXECUTION_RUNTIME_BINDING", ident("DERB", item["capability"]), "domain_execution_runtime_binding", f"Binding: {item['capability']}", f"""declaration:
  capability: {cap}
  component:
    digest: {digest}
  check:
    record: {record}
  place: {q(item['place'])}
  provenance:
    ledger: {led_id}
    answers:
      - {{question: M-1, digest: {ledger.digest(item)}}}""")

    write_files(files, registry, led_id, authority, profile, owner)
    return 0


if __name__ == "__main__":
    sys.exit(ledger.guarded("tools/lanes/ledger_to_behavior.py", main, sys.argv))
