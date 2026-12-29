"""Generate a domain's behavior lane from its ledger.

    python3 -I tools/lanes/ledger_to_behavior.py <template> <ledger> <decisions> <registry> <inspect> <baseline> [--checks <record.json>... | --before-checks]

A ledger that answers template V1 gets the lane for many operations (`lane`): one workflow per operation
of O-1, before the component checks. The workflow holds the whole operation: its start paths, its outcomes
and its event are fragments of it, with no artifact of their own.

It checks the ledger first (tools/ledger/check_ledger.py) and writes nothing unless the ledger checks clean.
Then it writes, under <registry>/domain-behavior/, one artifact per kind the ledger calls for:

| Kind | From |
|---|---|
| `DBAC` actor | B-4 |
| `DEID` identification | B-4: how the platform knows the actor, and which facts that proves, in `<registry>/domain-binding/` |
| `DBWF` workflow | O-1, its `ends`, and C-3's `when_it_fails` and `when_unknown`. Its `intent` holds the operation's inputs and, under template V1, its `affects`, which names C-1 states and C-4 links, and the C-2 computation it works out first. Its `starts` hold the command path from B-5, B-6 and P-3, each request, reply and event path from O-6 and each deadline path from O-7, each with its grant. Its `outcomes` and `returns` come from B-6 and P-3, and its one event from O-4. A check step runs its O-2 rules. Each step's inputs come from the step that routes into it, where that step's contract gives a value of the same name, and otherwise from the request (D24) |
| `DBCC` component contracts | C-2, C-3, C-6 |
| `DBCT` transform | C-2, unless its `reads_only` names the domain's secret: then a `DBCS` that uses the platform's `keyed_hash` door (D48) |
| `DBCS` side effect | C-3 |
| `DERB` domain realization binding | M-1, and the passing component-check record for each capability (`--checks`), under `<registry>/domain-binding/` |

<baseline> is the sealed snapshot the domain arrives on, and <inspect> the inspector that reads it
(`tools/lib/baseline.py`). The generator reads the platform only from there. It writes one `DERB` for each M-1
answer, from the one passing component-check record `--checks` gives for that capability: the
binding names the record's component digest and, as provenance, the digest of the record's
determinative part (D20, D30), so a rerun of the same check gives the same binding. Construction
never reads the record (AI-15). `--before-checks` writes every element except the realization bindings. Each
identification is written in either mode, and joins the binding change,
for the behavior change that the component checks run against. The bindings then arrive as a
change of their own, from the passing records (runbook §9e, §9f). The same inputs always give the same bytes. Nobody edits what it writes.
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
import ledger  # noqa: E402
import model_view  # noqa: E402
from model_view import identity_form  # noqa: E402
from baseline import Baseline
from writer import Kinds, render  # noqa: E402

TOOL = "tools/lanes/ledger_to_behavior.py"


def text(s: str) -> str:
    """Text a person wrote. Refuses text the subset reader cannot hold."""
    if '"' in s or "\n" in s:
        raise SystemExit(f"refused: {s[:40]!r} holds a double quote or a new line")
    return s


def plain(v):
    """A ledger value laid out as a plain YAML word, read back as every reader reads it."""
    return ledger.scalar(str(v))


def says_of(pub: dict, outcome: str) -> dict:
    """The sentence a person sees for one outcome, when B-6 gives one (P-3)."""
    said = (pub.get("says") or {}).get(outcome)
    return {"says": text(said)} if said else {}


def word(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


def refuse(why: str) -> int:
    print(f"refused: {why}")
    return 1


def field(holds, required: bool = True, **more) -> dict:
    """One field definition inside an artifact, such as an input or an output."""
    return {"required": required, "holds": plain(holds), **more}


def given(name: str, v: dict, states: dict, ns: str) -> dict:
    """One O-1 input's field definition. An input named after a C-1 state holds a reference to a
    record of that state (I1), and any other input holds its O-1 type."""
    of = model_view.record_type(name, states, ns)
    return field("reference", bool(v.get("required")), of=plain(of)) if of else field(v["type"], bool(v.get("required")))


def defs(fields: dict):
    """A mapping of field definitions. An empty one is an empty value, as the generator always wrote it."""
    return fields or None


def intent_section(op: dict, a: dict, ns: str) -> tuple[dict, list[tuple[str, object]]]:
    """The `subdomain` and `intent` of one operation's workflow: its inputs and, under template V1, the
    complete set of states and links it affects, and the computation it works out first. It gives
    the section and the answers it comes from: the operation's own O-1 item, and the C-2 item of
    that computation."""
    states = {st["state"]: st for st in a.get("C-1") or []}
    inputs = {}
    for k, v in op["inputs"].items():
        inputs[word(k)] = given(k, v, states, ns)
        if v.get("when_empty") is not None:
            inputs[word(k)]["when_empty"] = v["when_empty"] if isinstance(v["when_empty"], bool) else text(str(v["when_empty"]))
        # an input named after a state may find its record by a field unique within the service (I2)
        if v.get("by") is not None:
            if "of" not in inputs[word(k)]:
                raise SystemExit(f"refused: O-1 {op['operation']}: input {k!r} names `by`, and names no C-1 state")
            inputs[word(k)]["by"] = plain(word(v["by"]))
    intent = {"operation": plain(word(op["operation"])), "inputs": defs(inputs)}
    if model_view.key(op, states) is not None:
        intent["key"] = plain(model_view.key(op, states))
    if op.get("affects"):
        links = {lk["link"] for lk in (a.get("C-4") or [])}
        affects = []
        for name, change in op["affects"].items():
            code = "DPRL" if name in links else "DPRT"
            one = {"target": plain(f"{ns}::{code}_{word(name).upper()}"), "change": text(change["change"])}
            # a change that leaves several states lists them in `from` (D132)
            one |= {end: [plain(word(s)) for s in change[end]] if isinstance(change[end], list) else plain(word(change[end]))
                    for end in ("from", "to") if change.get(end) is not None}
            if change.get("erases"):
                one["erases"] = [plain(word(f)) for f in change["erases"]]
            if change.get("every") is not None:
                one["every"] = plain(word(change["every"]))
            if name in links:
                if change.get("link") not in ("adds", "ends"):
                    raise SystemExit(f"refused: O-1 {op['operation']}: a change to the link {name!r} must say `link: adds` or `link: ends`")
                one["link"] = plain(change["link"])
            affects.append(one)
        intent["affects"] = affects
    links = {lk["link"]: lk for lk in a.get("C-4") or []}
    read = model_view.reads(op, states, links, ns)
    if read:
        intent["reads"] = [plain(r) for r in read]
    comp = next((c for c in a.get("C-2") or [] if c["by"] == op.get("works_out")), None)
    if comp is not None:
        intent["works_out"] = {"from": [plain(word(i)) for i in comp["from"]], "gives": [plain(word(v)) for v in comp["value"]]}
    section = {"subdomain": plain(model_view.subdomain_for(a, ns, op)), "intent": intent}
    return section, [("O-1", op)] + ([("C-2", comp)] if comp is not None else []) + ([("B-7", next(s for s in a["B-7"] if s.get("subdomain") == op.get("subdomain")))] if a.get("B-7") else [])


def write_files(files: list, registry: Path, led_id: str, authority: str, profile: str, owner: str, kinds: Kinds) -> None:
    for folder, identity, kind, declaration in files:
        base = registry / ("domain-binding" if kind in ("domain_realization_binding", "domain_identification") else "domain-behavior")
        name = identity.split("::")[1]
        envelope = {"identity": identity, "kind": kind,
                    "governance": {"authority": plain(authority), "governed_by": [plain(profile)],
                                   "proposed_by": ledger.DOMAIN_PROPOSER, "accepted_by": [plain(owner)]}}
        header = f"# {identity}: generated by {TOOL} from {led_id}. Nobody edits this file."
        path = base / folder / f"{name}.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(header, envelope, declaration, kinds.envelope, kinds.of(kind)))
        print(f"wrote {path}")

BLOCKS = {"create": "write", "change": "change", "read": "read", "query": "query"}

# what an outside system's answer gives, in the field language (C-6)
OUTSIDE_TYPES = {"text": {"required": True, "holds": "text"}, "yes or no": {"required": True, "holds": "yes_no"},
                 "list of message summaries": {"required": True, "holds": "list", "of": "mapping"}}


def event(events: list[dict], name: str, ident) -> dict:
    """The one event an operation announces, from O-4 (`3g` §6). Each carried record is a reference to its
    record type, with the fields O-4 says it brings along. One carried record is the event's subject; with
    several, O-4 names it. The event carries no version: a change to it arrives in a new snapshot (D36)."""
    if len(events) != 1:
        raise SystemExit(f"refused: O-4 {name}: the operation announces {len(events)} events, and a workflow announces exactly one (E1)")
    ev = events[0]
    carried = ev.get("carries") or []
    with_ = ev.get("fields") or {}
    carries = {}
    for c in carried:
        carries[word(c)] = field("reference", of=plain(ident("DPRT", c)))
        if with_.get(c):
            carries[word(c)]["with"] = [plain(word(f)) for f in with_[c]]
    dec = {"event": plain(word(ev["event"]))}
    if ev.get("meaning"):
        dec["meaning"] = text(ev["meaning"])
    if ev.get("subject") or len(carried) == 1:
        dec["subject"] = plain(word(ev.get("subject") or carried[0]))
    dec["carries"] = carries
    if ev.get("published") == "yes":
        dec["published"] = True
    return dec


def binding(cap: str, digest: str, record: str, costs: dict, item: dict, prov: dict) -> dict:
    return {"capability": plain(cap), "component": {"digest": plain(digest)}, "basis": {"check": plain(record)},
            "place": text(item["place"]), **costs, "provenance": prov}


class CheckRecords(Exception):
    """A component-check record the bindings cannot use. The generator refuses with its message."""


def slope(rise: int, run: int) -> int:
    """The fuel one more unit costs, rounded up, and never below none."""
    return max(0, -(-rise // run)) if run > 0 else 0


def costs_of(runs: list[dict]) -> dict:
    """The fuel a binding earns its run from (B1), worked out from a check's measured runs. A run's
    bytes are its request's and every store reply's. Each rate is the steepest rise any measuring
    run shows that keeps its set's outcome, as though that rate alone paid for the rise. A real
    record holds more structure than a test record, so a list's rise counts toward both rates. The
    base is the dearest run the check measured, and at least what any measuring run used beyond the
    rates."""
    per_record = per_byte = 0
    for r in runs:
        for m in r.get("scaled") or []:
            if m["outcome"] == r["outcome"]:
                per_byte = max(per_byte, slope(m["fuel"] - r["fuel"], m["bytes"] - r["bytes"]))
                if m["by"] == "records":
                    per_record = max(per_record, slope(m["fuel"] - r["fuel"], m["records"] - r["records"]))
    beyond = [m["fuel"] - per_record * m["records"] - per_byte * m["bytes"] for r in runs for m in r.get("scaled") or []]
    return {"base": max([1] + [r["fuel"] for r in runs] + beyond), "per_record": per_record, "per_byte": per_byte}


def passing_checks(checks: list[str], baseline: Baseline) -> dict[str, list[tuple[str, str, dict]]]:
    """Each capability's passing component-check records, as the component's digest, the record's
    digest and the costs its binding holds (B1), worked out from the runs the check measured."""
    passing: dict[str, list[tuple[str, str, dict]]] = {}
    for name in checks:
        path = Path(name)
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != path.stem:
            raise CheckRecords(f"{path.name} is not named by its digest")
        det = json.loads(data)["determinative"]
        if det["record_type"] == "component_check" and det["consequence"] == "admitted":
            # each run's detail sits beside the record, in its own file named by its digest
            runs = []
            for ref in det.get("captured_inputs") or []:
                run = path.parent / f"{ref}.json"
                if not run.is_file() or hashlib.sha256(run.read_bytes()).hexdigest() != ref:
                    raise CheckRecords(f"{path.name} names the run {ref}, and {path.parent} holds no file with those bytes")
                got = json.loads(run.read_bytes())["captured_input"]
                if all(isinstance(got.get(k), int) for k in ("fuel", "records", "bytes")):
                    runs.append(got)
            if not runs:
                raise CheckRecords(f"{path.name} measures no fuel, so {det['governing_ref']} earns none")
            passing.setdefault(det["governing_ref"], []).append((det["subject_ref"], ledger.digest(det), costs_of(runs)))
    return passing


def adds_of(pub: dict, outcome: str) -> dict:
    """The words an outcome's sentence gains when a condition over the inputs holds (B-6 `adds`)."""
    extra = (pub.get("adds") or {}).get(outcome)
    return {"adds": {"when": text(extra["when"]), "words": text(extra["words"])}} if extra else {}


# the state operation each O-1 `does` calls, and what its outcome gives the caller (`pgc-ri2-execution/ARCHITECTURE.md` §4)
STATE_CALL = {"create": "CREATE_RECORD", "read": "READ_RECORD", "query": "READ_RECORD", "change": "UPDATE_RECORD"}
STATE_GIVES = {"create": {"id": field("text")}, "read": {"record": field("mapping")},
               "query": {"records": field("list", of="mapping")}, "change": {}}


def guard_of(cel: str | None):
    """A B-5 `guard` in the structured form a workflow step holds (contract rule S5). Each
    alternative tests the caller's name or the role they act in, or a field of the record against the
    caller. Any other condition is refused, so a guard never grows into general logic."""
    if not cel:
        return None
    alternatives = []
    for term in str(cel).split("||"):
        t = term.strip()
        m = re.fullmatch(r"actor\.(?:name|role) == '([^']+)'", t)
        if m:
            alternatives.append({"caller_is": text(m.group(1))})
            continue
        m = re.fullmatch(r"\w+\.(\w+) == actor\.name", t)
        if m:
            alternatives.append({"field": plain(m.group(1)), "equals": "caller"})
            continue
        return f"the guard {cel!r} tests {t!r}, and a guard tests only the caller's name or role, or a field against the caller"
    return alternatives


def step_name(identity: str) -> str:
    """The identity a step takes from the contract it names: the contract's name, in lower case (S6)."""
    return plain(identity.split("::")[-1].split("_", 1)[-1].lower())


def outcomes_of(op: dict, pub: dict) -> list[dict]:
    """Each outcome of the operation, in O-1's order, with the result class and the words B-6 gives it."""
    classes = pub["result_classes"]
    if {word(o) for o in op["outcomes"]} != {word(o) for o in classes}:
        raise SystemExit(f"refused: B-6 {op['operation']}: it classes {sorted(classes)}, and O-1 gives the outcomes {sorted(op['outcomes'])}")
    named = {word(o): o for o in classes}
    return [{"outcome": plain(word(o)), "result_class": plain(classes[named[word(o)]]), **says_of(pub, named[word(o)]), **adds_of(pub, named[word(o)])} for o in op["outcomes"]]


def returned_outputs(a: dict, name: str, outputs) -> list:
    """The outputs an operation returns: its action's, and for an operation an interactive
    request starts, each field the service's replies give, which a read gives beside its record."""
    out = [word(k) for k in outputs]
    services = {sv["service"]: sv for sv in a.get("C-7") or []}
    for ls in a.get("O-6") or []:
        sv = services.get(ls.get("request")) if isinstance(ls, dict) and ls.get("operation") == name else None
        if sv is not None and sv.get("delivery") == "interactive":
            for reply in (sv.get("replies") or {}).values():
                out += [word(k) for k in (reply.get("gives") or {}) if word(k) not in out]
    return out


# the outcome an ask step gives when no reply arrives in time (S11)
NO_REPLY = "no_reply"


def grouped(routes: list[dict]) -> list[dict]:
    """A step's routes, with the outcomes that lead to one place on one line."""
    out: list[dict] = []
    for r in routes:
        same = next((x for x in out if x["next"] == r["next"]), None)
        if same is None:
            out.append({"outcome": [r["outcome"]], "next": r["next"]})
        else:
            same["outcome"].append(r["outcome"])
    return [{"outcome": x["outcome"] if len(x["outcome"]) > 1 else x["outcome"][0], "next": x["next"]} for x in out]


def named_steps(steps: list[dict]) -> list[dict]:
    """Each step names its own identity, and each route and input names a step by it (S6). A state step
    and a check step already name their identity; a contract step takes its contract's name, and every
    reference to that contract becomes a reference to its step. The outcomes that lead to one place
    share one route, and a step that takes no input names none."""
    of = {s["contract"]: step_name(s["contract"]) for s in steps if "contract" in s}
    for s in steps:
        s.setdefault("step", of.get(s.get("contract")))
        for i in s.get("inputs") or []:
            i["from"] = of.get(i["from"], i["from"])
        for o in s.get("on") or []:
            if isinstance(o["next"], str):
                o["next"] = of.get(o["next"], o["next"])
        s["on"] = grouped(s.get("on") or [])
        if not s.get("inputs"):
            s.pop("inputs", None)
    return steps


def meeting(op: dict, auth: dict, states: dict, ns: str, ahead: bool) -> dict | None:
    """The step that reads the operation's own record before anything else, under the operation's guard. An
    operation has one in two cases:
    - a rule, a request or a computation runs `ahead` of its state step, and the guard asks whose record
      it is. So a stranger hears nothing about the entries they sent (G10, D210);
    - it copies one field of the record into another, and takes the value from this read (D209).
    A missing record ends here when it ends as a refusal does. An outcome of its own waits for the rules.
    The caller of this function fills in where the step goes on to."""
    thing, guard = op.get("thing"), guard_of(auth.get("guard"))
    if op["does"] not in ("change", "read") or thing not in states or isinstance(guard, str):
        return None
    affect = (op.get("affects") or {}).get(thing) or {}
    given = {word(k) for k in op["inputs"]}
    kept = [] if model_view.deletes(affect, states[thing]) else [src for src in (affect.get("copies") or {}).values() if word(src) not in given]
    whose = ahead and affect.get("every") is None and any(alt.get("field") is not None for alt in guard or [])
    if not kept and not whose:
        return None
    missing = word(((op.get("finds") or {}).get(thing) or {}).get("missing", "refused"))
    return {"step": plain(f"{'find' if op['does'] == 'read' else 'read'}_{word(thing)}"), "state": plain("platform::PBSW_READ_RECORD"),
            "record_type": plain(f"{ns}::DPRT_{word(thing).upper()}"), "guard": guard, "inputs": [],
            "visible": [plain(word(src)) for src in dict.fromkeys(kept)],
            "on": [{"outcome": "found", "next": None}, {"outcome": "listed", "next": {"end": "refused"}},
                   {"outcome": "not_found", "next": {"end": plain(missing)} if kept or missing == "refused" else None},
                   {"outcome": "refused", "next": {"end": "refused"}}]}


def state_action(op: dict, auth: dict, states: dict, acts: list, ns: str, first: dict | None):
    """One operation's state steps, and the outputs they give. A create creates each state
    its `affects` creates, one step each, and `thing` last, so its identifier is what the run returns;
    every create commits together or not at all. A change that says `deleted` and moves the record to a
    final state deletes it; any other change updates it, so a record may stay in a final state (D145).
    A change that says `every` updates each record of the one owner its key names, in one step (D158).
    A change that copies one field of its record into another takes it from `first`, the step that read the
    record before anything else (`meeting`).
    Every outcome a state operation can give is routed: success to the next create or to the operation's
    one success outcome, a value in use to the outcome that `refuses` it, a missing or out-of-state
    record to what `finds` says, and the rest to `refused`."""
    thing = op["thing"]
    if thing not in states:
        return f"O-1 {op['operation']}: it acts on {thing!r}, which C-1 does not declare", {}
    st = states[thing]
    fields = {word(f) for f in st["fields"]}
    affects = op.get("affects") or {}
    affect = affects.get(thing) or {}
    call = STATE_CALL.get(op["does"])
    if call is None:
        return f"O-1 {op['operation']}: `does: {op['does']}` calls no state operation", {}
    deletes = op["does"] == "change" and model_view.deletes(affect, st)
    if deletes:
        call = "DELETE_RECORD"
    # the other states a create creates: each one its `affects` enters with no `from`
    also = [t for t, x in affects.items() if t != thing and t in states and not (x or {}).get("from") and not (x or {}).get("link")]
    if also and op["does"] != "create":
        return f"O-1 {op['operation']}: only a create acts on several records, and it {op['does']}s {thing!r} and affects {also}", {}
    for t in [thing, *also]:
        if (affects.get(t) or {}).get("sets"):
            return f"O-1 {op['operation']}: `sets` waits for a state step that writes fixed values", {}
    success = [o for o in acts if not o.startswith(("refused", "no change"))]
    if len(success) != 1:
        return f"O-1 {op['operation']}: a state step ends in one success outcome, not {success}", {}
    if "refused" not in op["outcomes"]:
        return f"O-1 {op['operation']}: a state step routes its refusals to `refused`, which the operation does not declare", {}
    ok, refused = plain(word(success[0])), "refused"
    in_use = next(iter(op.get("refuses") or {}), None)
    finds = (op.get("finds") or {}).get(thing) or {}
    # each record a create or a change finds and does not change: one read step before the rest. It
    # shows nothing, and ends the operation when the record is missing or in no state `in` lists (D144)
    others = {t: f for t, f in (op.get("finds") or {}).items() if t != thing} if op["does"] in ("create", "change") else {}
    found = []
    for t, f in others.items():
        if f.get("out_of_state", f.get("missing")) != f.get("missing"):
            return f"O-1 {op['operation']}: it finds {t!r}, which it does not change, so `missing` and `out_of_state` name one outcome", {}
        found.append({"step": plain(f"read_{word(t)}"), "state": plain("platform::PBSW_READ_RECORD"),
                      "record_type": plain(f"{ns}::DPRT_{word(t).upper()}"), "inputs": [], "visible": [],
                      **({"states": [plain(word(x)) for x in f["in"]]} if f.get("in") else {}),
                      "on": [{"outcome": "found", "next": None}, {"outcome": "listed", "next": {"end": "refused"}},
                             {"outcome": "not_found", "next": {"end": plain(word(f["missing"]))}}, {"outcome": "refused", "next": {"end": "refused"}}]})

    def after_found(steps: list[dict]) -> list[dict]:
        """The read steps, each leading to the next, and then the operation's own steps."""
        for n, st_ in enumerate(found):
            st_["on"][0]["next"] = found[n + 1]["step"] if n + 1 < len(found) else steps[0]["step"]
        return [*found, *steps]

    end = lambda o: {"end": plain(word(o))}
    guard = guard_of(auth.get("guard"))
    if isinstance(guard, str):
        return f"B-5 {op['operation']}: {guard}", {}
    if op["does"] == "create":
        order = [*also, thing]
        named = [plain(f"create_{word(t)}") for t in order]
        steps = []
        for n, t in enumerate(order):
            own = {word(f) for f in states[t]["fields"]}
            inputs = [{"input": plain(word(k)), "from": "request", "field": plain(word(k))} for k in op["inputs"] if word(k) in own]
            inputs += [{"input": plain(word(dst)), "from": "request", "field": plain(word(src))}
                       for dst, src in ((affects.get(t) or {}).get("copies") or {}).items()]
            after = {"next": named[n + 1]} if n + 1 < len(order) else end(ok)
            steps.append({"step": named[n], "state": plain("platform::PBSW_CREATE_RECORD"),
                          "record_type": plain(f"{ns}::DPRT_{word(t).upper()}"), "guard": guard, "inputs": inputs,
                          "on": [{"outcome": "created", "next": after.get("next", after)},
                                 {"outcome": "duplicate", "next": end(in_use or refused)}, {"outcome": "refused", "next": end(refused)}]})
        return after_found(steps), STATE_GIVES["create"]
    inputs = []
    if op["does"] == "change" and not deletes:
        # the key names a record, and a step never writes it: with `every`, the key is a field of each record it finds (D158)
        inputs = [{"input": plain(word(k)), "from": "request", "field": plain(word(k))} for k in op["inputs"] if word(k) in fields and word(k) != model_view.key(op, states)]
        given = {word(k) for k in op["inputs"]}
        inputs += [{"input": plain(word(dst)), "from": "request" if word(src) in given else first["step"], "field": plain(word(src))}
                   for dst, src in (affect.get("copies") or {}).items()]
    if op["does"] == "query":
        inputs = [{"input": plain(word(f)), "from": "request", "field": plain(word(i))} for f, i in ((op.get("filters") or {}).get("match") or {}).items()]
    # a create outside `does: create` is a defect construction refuses (S8); its routes are a create's
    routes = {"CREATE_RECORD": [("created", end(ok)), ("duplicate", end(in_use or refused)), ("refused", end(refused))],
              "READ_RECORD": [("found", end(ok)), ("listed", end(ok)),
                              ("not_found", end(ok if op["does"] == "query" else finds.get("missing", refused))), ("refused", end(refused))],
              "UPDATE_RECORD": [("updated", end(ok)), ("not_found", end(finds.get("missing", refused))),
                                ("out_of_state", end(finds.get("out_of_state", refused))), ("duplicate", end(in_use or refused)),
                                ("conflict", end(refused)), ("refused", end(refused))],
              "DELETE_RECORD": [("deleted", end(ok)), ("not_found", end(finds.get("missing", refused))),
                                ("out_of_state", end(finds.get("out_of_state", refused))), ("conflict", end(refused)), ("refused", end(refused))]}[call]
    erases = [plain(word(f)) for f in affect.get("erases") or []] if call == "UPDATE_RECORD" else []
    step = {"step": plain(f"{call.split('_')[0].lower()}_{word(thing)}"), "state": plain(f"platform::PBSW_{call}"),
            "record_type": plain(f"{ns}::DPRT_{word(thing).upper()}"),
            "guard": guard, "erases": erases or None, "inputs": inputs,
            "on": [{"outcome": o, "next": n} for o, n in routes]}
    # a read shows only the fields its O-1 answer makes visible, and a query at most so many records
    if call == "READ_RECORD":
        if op.get("visible") is None:
            return f"O-1 {op['operation']}: a {op['does']} names no visible fields", {}
        step["visible"] = [plain(word(f)) for f in op["visible"]]
        # a read of one record finds it only in the states its O-1 answer lists in `finds`
        if op["does"] == "read" and finds.get("in"):
            step["states"] = [plain(word(x)) for x in finds["in"]]
        if op["does"] == "query":
            if not isinstance(op.get("at_most"), int) or op["at_most"] < 1:
                return f"O-1 {op['operation']}: a query names no whole number at_most", {}
            step["at_most"] = op["at_most"]
            # the query's filter policy, and a query that answers only whether a record matches (H4)
            filters = op.get("filters") or {}
            if filters.get("when_none_given") is not None:
                step["when_none"] = plain(word(filters["when_none_given"]))
            if filters.get("states"):
                step["states"] = [plain(word(x)) for x in filters["states"]]
            if op.get("answers") is not None:
                step["answers"] = plain(word(op["answers"]))
                return [step], {word(op["answers"]): field("yes_no")}
    return after_found([step]), ({} if deletes else STATE_GIVES[op["does"]])




def identification(ns: str, act: dict, prov: dict) -> dict:
    """How the platform knows one actor (DEID): the method B-4 names, the facts it proves, how long it
    lasts and what it takes on trust. Construction refuses a method the platform's boundary does not
    support (G4), and the ledger check has already judged the words."""
    method, credential = ledger.METHODS[act["identified_by"]]
    via = act.get("signs_in_through")
    return {"identifies": plain(f"{ns}::DBAC_{word(act['actor']).upper()}"), "method": method,
            **({"credential": credential} if credential else {}),
            **({"signs_in_through": plain(f"{via['from']}::DBSC_{word(via['service']).upper()}")} if via else {}),
            "proves": [ledger.FACTS[f] for f in act["proves"]], "lasts": text(act["lasts"]),
            "trusts": {k: text(act["trusts"][k]) for k in ledger.TRUSTS}, "provenance": prov}


def otherwise(pol: dict) -> dict:
    """What the domain answers for each state a waiting path leaves out (W2)."""
    rows = pol["when"].get("otherwise")
    return {"otherwise": [{"in": [plain(word(s)) for s in o["in"]], "answer": ledger.LATE[o["answer"]],
                           "reason": text(o["reason"])} for o in rows]} if rows else {}


def trigger(ns: str, pol: dict, announced_by: dict) -> dict:
    """The trigger one answer of O-6 or O-7 declares, and how it fills the operation's inputs. An event's
    address is the workflow that announces it, `#event/` and its name. O-4 says which operation announces
    each of the domain's own events, `announced_by`, and the answer's `by` says it for another member's."""
    def taken(m: dict) -> dict:
        given = {"input": plain(word(m["input"]))}
        if m.get("about") is True:
            return given | {"from": "about"}
        if "value" in m:
            return given | {"value": text(m["value"])}
        return given | ({"carried": plain(word(m["carried"]))} if "carried" in m else {}) | ({"field": plain(word(m["field"]))} if m.get("field") is not None else {})
    waits = pol.get("when")
    if "request" in pol:
        return {"service": {"contract": plain(f"{ns}::DBSC_{word(pol['request']).upper()}"), "from": plain(f"{ns}::DBAC_{word(pol['from']).upper()}"),
                            "inputs": [taken(m) for m in pol.get("inputs") or []]}}
    if "reply" in pol:
        return {"reply": {"contract": plain(f"{pol['from']}::DBSC_{word(pol['reply']).upper()}"), "outcome": plain(word(pol["outcome"])),
                          "inputs": [taken(m) for m in pol["inputs"]],
                          **({"when": {"in": [plain(word(s)) for s in waits["in"]], **otherwise(pol)}} if waits is not None else {})}}
    if "event" in pol:
        by = announced_by[pol["event"]] if pol.get("from") is None else pol["by"]
        return {"event": {"event": plain(f"{pol.get('from') or ns}::DBWF_{word(by).upper()}#event/{word(pol['event'])}"), "inputs": [taken(m) for m in pol["inputs"]],
                          **({"when": {"carried": plain(word(waits["carried"])), "in": [plain(word(s)) for s in waits["in"]], **otherwise(pol)}} if waits is not None else {})}}
    return {"deadline": {"record": plain(f"{ns}::DPRT_{word(pol['record']).upper()}"), "state": plain(word(pol["state"])), "after": pol["after"],
                         "inputs": [{"input": plain(word(pol["record"])), "from": "record"}]}}


def starts(ns: str, name: str, auth: dict, commands: list, checks: dict, entries: list, listens: list, announced_by: dict) -> list:
    """Each way the operation starts, with its grant. The command path names the people and roles B-5
    admits, `commands`, the facts it needs about them, how each entry becomes an input, and in `checks`
    the caller's account and records. A workflow that only another member starts gets none (U2). Each
    answer of O-6 and O-7 adds the path for its trigger, with its reason and, for an event, the
    constitution's condition over it."""
    if not auth.get("actors") or not auth.get("reason"):
        raise SystemExit(f"refused: B-5 {name}: the authorization names no actors or no reason, and a start path grants by both")
    paths = [{"path": "command", "command": {"actors": [plain(f"{ns}::DBAC_{word(x).upper()}") for x in commands],
                                              "needs": [ledger.FACTS[f] for f in auth["needs"]], "normalization": entries, **checks},
              "reason": text(auth["reason"])}] if commands else []
    for pol in listens:
        p = {"path": plain(ledger.path_name(pol, listens)), **trigger(ns, pol, announced_by)}
        if "holds" in pol:
            p["refuses_when"] = {"constitution": plain(f"{ns}::DPCN_{ns.upper()}"),
                                 "condition": plain(f"{word(pol['operation'])}_on_{word(pol['event'])}")}
        p["reason"] = text(pol["reason"])
        paths.append(p)
    names = [str(p["path"]) for p in paths]
    if len(set(names)) != len(names):
        raise SystemExit(f"refused: {name}: two ways to start it share one path name, so evidence cannot tell them apart")
    if not paths:
        raise SystemExit(f"refused: {name}: no person, role, request, reply, event or deadline starts it, so nothing grants it")
    return paths


def lane(argv: list[str], baseline: Baseline | None = None) -> int:
    """The behavior lane of a domain whose ledger answers template V1 with states: one workflow for each
    operation of O-1, with its start paths, its outcomes and its event. The workflow's steps reach the
    domain's records only through the platform's state operations, and its intent carries the operation's
    whole `affects`. The runtime finds the caller's account through the command path, so no step names
    the caller. The realization bindings wait for the component checks."""
    template, led, dec, registry = Path(argv[1]), Path(argv[2]), Path(argv[3]), Path(argv[4])
    baseline = baseline or Baseline(Path(argv[5]), Path(argv[6]))
    out = io.StringIO()
    with redirect_stdout(out):
        clean = ledger.check(template, led, dec, complete=True) == 0
    if not clean:
        print(out.getvalue())
        return refuse("the ledger does not check clean, so nothing is generated")
    qs = ledger.questions(led)
    a = {qid: (ledger.read_yaml(v["raw"]) if v["raw"] is not None else None) for qid, v in qs.items()}
    led_id = re.search(r"identity: `([^`]+)`", led.read_text()).group(1)
    ns = a["P-1"]["name"]
    authority, profile, owner = ledger.authority_of(a["B-2"], ns), f"{ns}::DPNP_{ns.upper()}", ledger.domain_owner(ns)
    # a record identified by a keyed address needs the platform's keyed-hash door (D49)
    for st in a.get("C-1") or []:
        if identity_form(st.get("identity")) == "keyed_address" and not baseline.serves("keyed_hash"):
            return refuse(f"C-1 {st['state']!r} is identified by a keyed address, and the baseline {baseline.identity} "
                          "offers no door that serves keyed_hash")
    states = {st["state"]: st for st in a["C-1"] or []}
    kinds = ledger.kinds_of(a)
    rules = {r["applies_to"] for r in a["O-2"] or []}
    outside = {i["operation"]: i for i in a.get("C-6") or []}
    announced_by = {e["event"]: e["operation"] for e in a["O-4"] or []}

    def ident(code: str, name: str) -> str:
        return f"{ns}::{code}_{word(name).upper()}"

    def trace(*items: tuple[str, object]) -> dict:
        return {"ledger": plain(led_id),
                "answers": [{"question": plain(qid), "digest": plain(ledger.digest(item))} for qid, item in items]}

    def outcome(name: str, failure: bool, outputs: dict) -> dict:
        return {"outcome": plain(word(name)), "failure": failure, "outputs": outputs}

    files: list = []
    for act in a["B-4"]:
        files.append(("ACTOR", ident("DBAC", act["actor"]), "actor", {
            "actor": plain(word(act["actor"])), "declared_as": text(act["actor"]), "kind": plain(act["kind"]),
            "provenance": trace(("B-4", act))}))
        files.append(("DOMAIN_IDENTIFICATION", ident("DEID", act["actor"]), "domain_identification",
                      identification(ns, act, trace(("B-4", act)))))

    for op in a["O-1"]:
        name = op["operation"]
        dwf, dbcc, dbcs = ident("DBWF", name), ident("DBCC", name), ident("DBCS", name)
        auth = next(x for x in a["B-5"] if x["operation"] == name)
        if auth.get("refuses_with") is None:
            return refuse(f"B-5 {name}: the authorization gives no refuses_with, the message a caller it refuses sees")
        pub = next(x for x in a["B-6"] if x["operation"] == name)
        inputs = {word(k): given(k, v, {st["state"]: st for st in a.get("C-1") or []}, ns) for k, v in op["inputs"].items()}
        intent, intent_from = intent_section(op, a, ns)

        # the command path: who may command the operation, the caller's account, and the records that
        # account must own. The account is the one state that owns others. The caller's name finds it,
        # through its one field that names a person (S13). Only an operation that creates the account admits a
        # caller who has none. Only an operation whose B-5 answer names `account: true` looks up the
        # caller's account; any other reaches every record its authorization admits it to (D138)
        owners = {st["object_owner"] for st in states.values() if st.get("object_owner")}
        commands, checks = ledger.commanders(auth, kinds), {}
        if auth.get("account") is True and not owners:
            return refuse(f"B-5 {name}: names an account, and no state C-1 declares has an owner")
        if auth.get("account") is not True and auth.get("on_record"):
            return refuse(f"B-5 {name}: on_record names records, and the operation names no account")
        if owners and auth.get("account") is True:
            if len(owners) != 1 or next(iter(owners)) not in states:
                return refuse(f"C-1: the states name owners {sorted(owners)}; the caller's account must be one state C-1 declares")
            account = states[next(iter(owners))]
            keys = [f for f, d in account["fields"].items() if d.get("names_principal") and d.get("unique_within") == "the service" and d.get("held_in") is None]
            if len(keys) != 1:
                return refuse(f"C-1 {account['state']}: one field names a person and is unique within the service, to find the caller's account (S13)")
            creates = any(t == account["state"] and "from" not in (c or {}) for t, c in (op.get("affects") or {}).items())
            checks["account"] = {"record_type": plain(ident("DPRT", account["state"])), "field": plain(word(keys[0])),
                                        "if_none": "admit" if creates else "refuse"}
            if auth.get("on_record"):
                if any(i not in states or states[i].get("object_owner") != account["state"] for i in auth["on_record"]):
                    return refuse(f"B-5 {name}: on_record names {auth['on_record']}, which must be states the account owns")
                checks["on_record"] = [{"input": plain(word(i)), "record_type": plain(ident("DPRT", i))} for i in auth["on_record"]]
        elif auth.get("on_record"):
            return refuse(f"B-5 {name}: on_record names records, and no state C-1 declares has an owner")
        # each way the operation starts: by command, and by each answer of O-6 and O-7 that names it. A
        # workflow that no person and no role may command has no command path (U2)
        policies = [pol for pol, _ in ledger.standing_policies(a) if pol["operation"] == name]
        entries = [{"input": plain(word(k)), "from": text(v.get("means", k))} for k, v in op["inputs"].items()]
        paths = starts(ns, name, auth, commands, checks, entries, policies, announced_by)

        # the computation the operation works out first (O-1 `works_out`, C-2), whose values the
        # action takes beside the operation's inputs. Its outcomes that end the operation never
        # reach the action
        comp = next((c for c in a.get("C-2") or [] if c["by"] == op.get("works_out")), None)
        computed, stopped, act_inputs = {}, set(), inputs
        if comp is not None:
            unknown = sorted({comp["types"][v] for v in comp["value"]} - {"text"})
            if unknown:
                return refuse(f"C-2 {comp['by']}: the types {unknown} are not ones this generator knows in a domain that remembers state")
            computed = {word(v): field("text") for v in comp["value"]}
            stopped = {to for to in (op.get("ends") or {}).values() if to != "goes on"}
            act_inputs = inputs | computed

        # the interactive request the operation makes before it acts (O-1 `asks`, `2g` §7.3):
        # its reply fields fill the action's inputs they name `as`, in place of the inputs it takes
        ask = op.get("asks")
        first = None  # the step that reads the record before anything else, when the operation has one
        action_inputs, asked_as = inputs, {}
        if ask is not None:
            if comp is not None or name not in outside:
                return refuse(f"O-1 {name}: this generator joins an ask only to an outside action, with nothing worked out")
            asked_as = {word(g["as"]): word(f) for f, g in ask["gives"].items()}
            taken = {word(src) for src in ask["takes"].values()}
            action_inputs = {k: v for k, v in inputs.items() if k not in taken} | {word(g["as"]): field(g["type"]) for g in ask["gives"].values()}
            # an outcome only the ask ends with never reaches the action; one the action also gives stays its own
            stopped |= {to for to in ask["ends"].values() if to != "goes on"} - set((outside[name].get("answers") or {}).values())

        # the action: the operation's side effect, and its outcomes
        acts = [o for o in op["outcomes"] if o != "refused" and o not in stopped]
        if name in outside:
            o6 = outside[name]
            unknown_types = sorted({v["type"] for v in (o6.get("gives") or {}).values()} - set(OUTSIDE_TYPES))
            if unknown_types:
                return refuse(f"C-6 {name}: the types {unknown_types} are not ones this generator knows")
            outputs = {word(k): dict(OUTSIDE_TYPES[v["type"]]) for k, v in (o6.get("gives") or {}).items()}
            door_id, door, request = baseline.door(o6["asks"])
            ends = o6.get("answers") or {}
            unknown_answers = sorted(set(ends) - {d["outcome"] for d in door["outcomes"]})
            if unknown_answers:
                return refuse(f"C-6 {name}: the door {door['serves']} gives no answer {unknown_answers}")
            succeeds = {o for d in door["outcomes"] if not d["failure"] for w, o in ends.items() if w == d["outcome"]}
            shown_when = ends.get("answered")
            missing = [o for o in acts if o not in ends.values()]
            if missing:
                return refuse(f"C-6 {name}: no answer ends with {missing}")
            rows = [outcome(o, o not in succeeds, outputs if o == shown_when else {}) for o in acts]
            files.append(("COMPONENT_CONTRACT", dbcc, "component_contract", {
                "form": "side_effect", "inputs": defs(action_inputs), "blocks": [plain(request["blocks"])], "outcomes": rows,
                "provenance": trace(("O-1", op), ("C-6", o6))}))
            files.append(("SIDE_EFFECT", dbcs, "side_effect", {
                "realizes": plain(dbcc), "inputs": defs(action_inputs), "outcomes": rows,
                "effect": {"external": "observing" if door["serves"] == "observe_external" else "mutating",
                           "reaches": plain(ledger.REACHES[o6["reaches"]]), "asks": plain(o6["asks"]),
                           **({"unknown": plain(word(ends["unknown"]))} if ends.get("unknown") else {})},
                "determinism": {"captures": ["outside"]}, "idempotent": bool(request["repeats_safely"]),
                "uses": [plain(door_id)], "provenance": trace(("O-1", op), ("C-6", o6))}))
        else:
            # the action: one state operation call (D104). The operation reaches its records
            # only through the platform's eight state operations, so it holds no component of its own
            first = meeting(op, auth, states, ns, name in rules or ask is not None or comp is not None)
            state_steps, outputs = state_action(op, auth, states, acts, ns, first)
            if isinstance(state_steps, str):
                return refuse(state_steps)
            # the step a check or a computation routes to: the first state step, by its identity
            dbcc = state_steps[0]["step"]

        # the workflow: whose record it is, then the rules, when the operation has any, then the action
        steps = []
        if first is not None:
            for route in first["on"]:
                route["next"] = route["next"] or plain(f"check_{word(name)}" if name in rules else dbcc)
            steps.append(first)
        if name in rules:
            # the platform's condition evaluator runs the rules over the whole request, so the step names no input
            steps.append({"step": plain(f"check_{word(name)}"), "check": plain(baseline.checking()),
                          "on": [{"outcome": "passed", "next": plain(dbcc)}, {"outcome": "refused", "next": {"end": "refused"}}]})
        if ask is not None:
            ask_step = plain(f"ask_{word(ask['service'])}")
            if steps and steps[-1]["on"][0]["next"] == plain(dbcc):
                steps[-1]["on"][0]["next"] = ask_step
            steps.append({"step": ask_step, "ask": plain(f"{ask['from']}::DBSC_{word(ask['service']).upper()}"),
                          "gives": {plain(word(f)): field(g["type"]) for f, g in ask["gives"].items()},
                          "inputs": [{"input": plain(word(f)), "from": "request", "field": plain(word(src))} for f, src in ask["takes"].items()],
                          "on": [{"outcome": plain(NO_REPLY if o == "no reply" else word(o)), "next": plain(dbcc) if to == "goes on" else {"end": plain(word(to))}}
                                 for o, to in ask["ends"].items()]})
        if comp is not None:
            dbct, work = ident("DBCT", comp["by"]), ident("DBCC", comp["by"])
            rows = [outcome(o, to != "goes on", computed if to == "goes on" else {}) for o, to in op["ends"].items()]
            takes = {word(i): field(op["inputs"][i]["type"]) for i in comp["from"]}
            budget = comp["budget"]
            files.append(("COMPONENT_CONTRACT", work, "component_contract", {
                "form": "side_effect" if ledger.uses_secret(comp) else "transform", "inputs": defs(takes), "blocks": ["form"], "outcomes": rows, "provenance": trace(("C-2", comp))}))
            if ledger.uses_secret(comp):
                # a computation that hashes with the domain's secret is a side effect through the
                # platform's keyed-hash door, never a transform: a transform reads only its inputs (D48)
                if not baseline.serves("keyed_hash"):
                    return refuse(f"C-2 {comp['by']!r} reads the domain's secret, and the baseline {baseline.identity} "
                                  "offers no door that serves keyed_hash")
                files.append(("SIDE_EFFECT", ident("DBCS", comp["by"]), "side_effect", {
                    "realizes": plain(work), "inputs": defs(takes), "outcomes": rows, "effect": {"reads": "domain_secret"},
                    "determinism": "deterministic", "idempotent": True, "uses": [plain(baseline.serving("keyed_hash"))],
                    "provenance": trace(("C-2", comp))}))
            else:
                files.append(("TRANSFORM", dbct, "transform", {
                    "realizes": plain(work), "inputs": defs(takes), "outputs": defs(computed), "outcomes": rows,
                    "budget": {"default_steps": plain(budget["default_steps"]), "request_may_set": bool(budget["request_may_set"]),
                               "maximum_steps": plain(budget["maximum_steps"])},
                    "determinism": "deterministic", "uses": "none", "provenance": trace(("C-2", comp))}))
            if steps and steps[-1]["on"][0]["next"] == plain(dbcc):
                steps[-1]["on"][0]["next"] = plain(work)
            steps.append({"contract": plain(work),
                          "inputs": [{"input": plain(k), "from": "request", "field": plain(k)} for k in takes] or None,
                          "on": [{"outcome": plain(word(o)), "next": plain(dbcc) if to == "goes on" else {"end": plain(word(to))}}
                                 for o, to in op["ends"].items()]})
            # the action takes the operation's inputs from the request, and the computed values from
            # the computation, the step that routes to it (EX-7)
            fed = [{"input": plain(k), "from": plain(work) if k in computed else "request", "field": plain(k)} for k in act_inputs]
        else:
            # an input a reply field fills comes from the ask step; every other one from the request
            fed = [{"input": plain(k), "from": ask_step, "field": plain(asked_as[k])} if k in asked_as else {"input": plain(k), "from": "request", "field": plain(k)}
                   for k in action_inputs]
        if name in outside:
            steps.append({"contract": plain(dbcc), "inputs": fed,
                          "on": [{"outcome": plain(word(o)), "next": {"end": plain(word(o))}} for o in acts] or None})
        else:
            if comp is not None:
                for state_step in state_steps:
                    state_step["inputs"] = [{"input": i["input"], "from": plain(work) if i["field"] in computed else i["from"], "field": i["field"]}
                                            for i in state_step.get("inputs") or []] or None
            steps += [{k: v for k, v in state_step.items() if v is not None} for state_step in state_steps]
        steps = named_steps(steps)
        events = [e for e in a["O-4"] or [] if e["operation"] == name]
        workflow = {**intent, "operation_identity": plain(pub["public_name"]), "starts": paths, "refuses_with": text(auth["refuses_with"]),
                    "outcomes": outcomes_of(op, pub), "steps": steps, "announces": event(events, name, ident)}
        # what the operation returns, under the words a person reads
        returned = returned_outputs(a, name, outputs)
        if returned:
            workflow["returns"] = [{"output": plain(k), "to": text("the " + k.replace("_", " "))} for k in returned]
        # the service requests the operation makes, each under another member's contract (`2g` §7.3)
        if op.get("requests"):
            workflow["requests"] = [{"contract": plain(f"{r['from']}::DBSC_{word(r['service']).upper()}"), "on": plain(word(r["on"])),
                                     "about": plain(word(r["about"])),
                                     "takes": [{"field": plain(word(f)), "from": plain("reference" if src == "reference" else word(src))} for f, src in r["takes"].items()]}
                                    for r in op["requests"]]
        # every answer the workflow comes from: its operation, its grants, its outcomes, its rules and its event
        workflow["provenance"] = trace(*intent_from, ("B-5", auth), ("B-6", pub), *(("O-2", r) for r in a["O-2"] or [] if r["applies_to"] == name),
                                       *(("O-4", e) for e in events), *(("O-7" if "record" in pol else "O-6", pol) for pol in policies))
        files.append(("ATOMIC_WORKFLOW", dwf, "atomic_workflow", workflow))

    # services: one contract per C-7 answer, which names the constitution row that states its rule
    for sv, req in ledger.service_rules(a):
        files.append(("SERVICE_CONTRACT", ident("DBSC", sv["service"]), "service_contract", {
            "service": plain(word(sv["service"])), "delivery": plain(sv["delivery"]), "reply_within": sv["reply_within"],
            "rule": {"constitution": plain(f"{ns}::DPCN_{ns.upper()}"), "requirement": plain(req)},
            "takes": {plain(word(f)): field(d["type"]) for f, d in sv["takes"].items()},
            "replies": [{"outcome": plain(word(o)), "gives": {plain(word(f)): field(d["type"]) for f, d in (r.get("gives") or {}).items()}}
                        for o, r in sv["replies"].items()],
            "provenance": trace(("C-7", sv))}))

    # realization bindings: one per M-1 answer, from the side effect's one passing check record
    before_checks = argv[7:] == ["--before-checks"]
    checks = argv[8:] if argv[7] == "--checks" else []
    if not before_checks and argv[7] != "--checks":
        return refuse("give --before-checks, or --checks and the passing component-check records")
    try:
        passing = passing_checks(checks, baseline) if checks else {}
    except CheckRecords as e:
        return refuse(str(e))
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
        digest, record, costs = found[0]
        files.append(("DOMAIN_REALIZATION_BINDING", ident("DERB", item["capability"]), "domain_realization_binding",
                      binding(cap, digest, record, costs, item, trace(("M-1", item)))))

    write_files(files, registry, led_id, authority, profile, owner, Kinds.from_baseline(baseline))
    return 0


def main(argv: list[str], baseline: Baseline | None = None) -> int:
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
        clean = ledger.check(template, led, dec, complete=True) == 0
    if not clean:
        print(out.getvalue())
        return refuse("the ledger does not check clean, so nothing is generated")

    qs = ledger.questions(led)
    a = {qid: (ledger.read_yaml(v["raw"]) if v["raw"] is not None else None) for qid, v in qs.items()}
    if a.get("O-7"):
        return refuse("O-7 answers a deadline, and a domain that keeps no state has no record to wait")
    if a.get("O-6"):
        return refuse("O-6 answers a listener, and a domain that keeps no state has one operation, so no event of another starts it")
    led_id = re.search(r"identity: `([^`]+)`", led.read_text()).group(1)
    ns = a["P-1"]["name"]
    authority = ledger.authority_of(a["B-2"], ns)
    profile = f"{ns}::DPNP_{ns.upper()}"
    owner = word(a["B-1"]["owner"])

    def ident(code: str, name: str) -> str:
        return f"{ns}::{code}_{word(name).upper()}"

    def trace(*qids: str) -> dict:
        rows = []
        for qid in qids:
            v = a[qid]
            for item in (v if isinstance(v, list) else [v]):
                rows.append({"question": plain(qid), "digest": plain(ledger.digest(item))})
        return {"ledger": plain(led_id), "answers": rows}

    def holds_for(kind: str) -> dict:
        """The field-language shape of a declared type."""
        shapes = {"whole_number": field("number"), "text": field("text"), "list of whole_number": field("list", of="number")}
        if kind not in shapes:
            raise SystemExit(f"refused: the type {kind!r} is not one this generator knows")
        return shapes[kind]

    def outcome(name: str, failure: bool, outputs) -> dict:
        return {"outcome": plain(word(name)), "failure": failure, "outputs": outputs}

    files: list = []   # (kind folder, identity, kind, declaration)

    def add(folder: str, identity: str, kind: str, declaration: dict) -> None:
        files.append((folder, identity, kind, declaration))

    if len(a["O-1"]) != 1:
        return refuse("this generator handles one operation; the ledger declares several")
    op = a["O-1"][0]
    inputs = {word(k): field(v["type"], bool(v.get("required"))) for k, v in op["inputs"].items()}

    # actors
    traced = lambda *items: {"ledger": plain(led_id), "answers": [{"question": plain(q), "digest": plain(ledger.digest(i))} for q, i in items]}
    for act in a["B-4"]:
        add("ACTOR", ident("DBAC", act["actor"]), "actor", {
            "actor": plain(word(act["actor"])), "declared_as": text(act["actor"]), "kind": plain(act["kind"]),
            "provenance": traced(("B-4", act))})
        add("DOMAIN_IDENTIFICATION", ident("DEID", act["actor"]), "domain_identification", identification(ns, act, traced(("B-4", act))))

    # the workflow, which carries the operation's intent
    dwf = ident("DBWF", op["operation"])
    intent, intent_from = intent_section(op, a, ns)

    # its start path, its outcomes and what it returns
    auth = next(x for x in a["B-5"] if x["operation"] == op["operation"])
    if auth.get("refuses_with") is None:
        return refuse(f"B-5 {op['operation']}: the authorization gives no refuses_with, the message a caller it refuses sees")
    pub = next(x for x in a["B-6"] if x["operation"] == op["operation"])
    commands = ledger.commanders(auth, ledger.kinds_of(a))
    if not commands:
        return refuse(f"B-5 {op['operation']}: a domain that keeps no state takes no request, reply or event, so a person or a role commands its operation")
    enters, sees = next(iter(a["P-3"]))["enters"], next(iter(a["P-3"]))["sees"]
    entries = [{"input": plain(word(k)), "from": text(f"the {k} entry, as the person typed it: {enters[k]}")} for k in op["inputs"]]

    # capabilities
    comp = a["C-2"][0]
    if ledger.uses_secret(comp):
        return refuse(f"C-2 {comp['by']!r} reads the domain's secret, which only a domain that remembers state can use yet")
    effect = a["C-3"][0]
    dbct, dbcs = ident("DBCT", comp["by"]), ident("DBCS", effect["by"])
    work, append = ident("DBCC", comp["by"]), ident("DBCC", effect["by"])
    gives = {word(v): holds_for(comp["types"][v]) for v in comp["value"]}
    worked = [outcome(o, False, defs(gives)) for o in comp["outcomes"]]
    budget = comp["budget"]
    add("TRANSFORM", dbct, "transform", {
        "realizes": plain(work), "inputs": defs(inputs), "outputs": defs(gives), "outcomes": worked,
        "budget": {"default_steps": plain(budget["default_steps"]), "request_may_set": bool(budget["request_may_set"]),
                   "maximum_steps": plain(budget["maximum_steps"])},
        "determinism": "deterministic", "uses": "none", "provenance": trace("C-2")})
    writes = {word(k): holds_for(v["type"]) for k, v in effect["writes"].items()}
    if "append only" not in effect["mode"]:
        return refuse(f"C-3's mode {effect['mode']!r} is not one this generator knows")
    # A computation may end with an append. The last step must declare each
    # result it returns to the caller, including when persistence fails.
    visible = {word(k) for k in sees}
    returned = {k: v for k, v in writes.items() if k in visible}
    failed_outputs = dict(returned)
    if "save_note" in visible and effect["when_it_fails"].get("shows"):
        failed_outputs["save_note"] = field("text")
    # an append that stops halfway leaves nobody able to say what the place holds (X1)
    appended = [outcome("appended", False, returned), outcome("not_appended", True, failed_outputs), outcome("append_unknown", True, failed_outputs)]
    add("SIDE_EFFECT", dbcs, "side_effect", {
        "realizes": plain(append), "inputs": defs(writes), "outcomes": appended,
        "effect": {"external": "mutating", "reaches": "platform::PPOS_LOCAL_PLACE", "mode": "append_only", "removed_by": text(effect["removed_by"]), "unknown": "append_unknown"},
        "determinism": "deterministic", "idempotent": False, "uses": [plain(baseline.serving("mutate_external"))], "provenance": trace("C-3", "P-3")})

    # component contracts: each transform and side effect names the contract it realizes
    add("COMPONENT_CONTRACT", work, "component_contract", {
        "form": "transform", "inputs": defs(inputs), "blocks": ["form"], "outcomes": worked, "provenance": trace("C-2")})
    add("COMPONENT_CONTRACT", append, "component_contract", {
        "form": "side_effect", "inputs": defs(writes), "blocks": ["write"], "outcomes": appended, "provenance": trace("C-3", "P-3")})

    # step inputs (D24): from the step that routes here, where its contract gives the value
    def step_inputs(names: list[str], source: str | None, given: set[str]) -> list | None:
        rows = []
        for k in names:
            if source and k in given:
                rows.append({"input": plain(k), "from": plain(source), "field": plain(k)})
            elif source is None and k in inputs:
                rows.append({"input": plain(k), "from": "request", "field": plain(k)})
            else:
                return None
        return rows
    work_in = step_inputs(list(inputs), None, set())
    append_in = step_inputs([word(k) for k in effect["writes"]], work, {word(v) for v in comp["value"]})
    if append_in is None:
        return refuse(f"C-3 writes a value C-2 does not give: {', '.join(k for k in effect['writes'] if word(k) not in {word(v) for v in comp['value']})}")

    # its event. A domain with no states carries no record, so its event carries nothing
    events = a["O-4"] or []
    for ev in events:
        if ev.get("carries"):
            return refuse(f"O-4 {ev['event']!r} carries {ev['carries']}, and a domain with one operation keeps no state to carry")

    # the workflow
    ends = []
    for o in comp["outcomes"]:
        to = op["ends"][o]
        m = re.fullmatch(r"(.+), then (.+)", to)
        if m:
            if m.group(1) != effect["by"]:
                return refuse(f"O-1 ends {o!r} with {m.group(1)!r}, which no capability in C-3 does")
            ends.append({"outcome": plain(word(o)), "next": plain(append)})
            after = word(m.group(2))
        else:
            ends.append({"outcome": plain(word(o)), "next": {"end": plain(word(to))}})
    if word(effect["after"]) != after:
        return refuse("C-3's after does not match the outcome O-1 reaches through it")
    failed = word(effect["when_it_fails"]["outcome"])
    workflow = {**intent, "operation_identity": plain(pub["public_name"]), "starts": starts(ns, op["operation"], auth, commands, {}, entries, [], {}),
                "refuses_with": text(auth["refuses_with"]), "outcomes": outcomes_of(op, pub),
                **({"returns": [{"output": plain(word(k)), "to": text(v)} for k, v in sees.items()]} if sees else {}),
                "steps": named_steps([{"step": plain(f"check_{word(op['operation'])}"), "check": plain(baseline.checking()),
                           "on": [{"outcome": "passed", "next": plain(work)}, {"outcome": "refused", "next": {"end": "refused"}}]},
                          {"contract": plain(work), "inputs": work_in or None, "on": ends or None},
                          {"contract": plain(append), "inputs": append_in or None,
                           "on": [{"outcome": "appended", "next": {"end": plain(after)}},
                                  {"outcome": "not_appended", "next": {"end": plain(failed)}},
                                  {"outcome": "append_unknown", "next": {"end": plain(word(effect["when_unknown"]["outcome"]))}}]}]),
                "announces": event(events, op["operation"], ident)}
    workflow["provenance"] = trace(*(["O-1"] + (["C-2"] if any(q == "C-2" for q, _ in intent_from) else []) + ["C-3"]
                                     + (["B-7"] if any(q == "B-7" for q, _ in intent_from) else []) + ["B-5", "B-6", "P-3", "O-2", "O-4"]))
    add("ATOMIC_WORKFLOW", dwf, "atomic_workflow", workflow)

    # realization bindings: one per M-1 answer, from the capability's passing check record
    try:
        passing = passing_checks(checks, baseline) if checks else {}
    except CheckRecords as e:
        return refuse(str(e))
    capability_of = {comp["by"]: dbct, effect["by"]: dbcs}
    for item in [] if before_checks else a["M-1"] or []:
        cap = capability_of.get(item["capability"])
        if cap is None:
            return refuse(f"M-1 binds {item['capability']!r}, which neither C-2 nor C-3 works out")
        found = passing.get(cap, [])
        if len(found) != 1:
            return refuse(f"M-1 binds {item['capability']!r}; give exactly one passing component-check record for {cap} "
                          f"with --checks, not {len(found)}")
        digest, record, costs = found[0]
        add("DOMAIN_REALIZATION_BINDING", ident("DERB", item["capability"]), "domain_realization_binding",
            binding(cap, digest, record, costs, item,
                    {"ledger": plain(led_id), "answers": [{"question": "M-1", "digest": plain(ledger.digest(item))}]}))

    write_files(files, registry, led_id, authority, profile, owner, Kinds.from_baseline(baseline))
    return 0


if __name__ == "__main__":
    sys.exit(ledger.guarded("tools/lanes/ledger_to_behavior.py", main, sys.argv))
