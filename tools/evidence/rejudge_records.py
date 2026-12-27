"""Judge each decision again from its record and the snapshot the record names (SM-12).

    python3 -I tools/evidence/rejudge_records.py <snapshots> <record.json or folder>... [--plant]

A stranger holds two things: the record, and the sealed snapshot. The tool trusts neither the runtime nor
the recorder. It opens the snapshot by the identity the record names, and checks each file it reads against
its digest. For every kind of record, each rule supplied has one result, the results give the consequence, and
the record names each element whose rule decided. For a run, the tool also works out from the sealed plan
what the record must say:

| Question | What the plan and the record must agree on |
|---|---|
| Which workflow ran? | The snapshot seals it, and the record names its transports and its grant set |
| Could it start? | The record applies a rule of the workflow's own grant set. A replay needs none, and the ingress refuses an expired repeat before it reads a grant |
| Did it follow its route? | The record names each contract it called, unless another member provides it. It starts at the first step, each outcome is one the step declares, and each next step is the one the plan names |
| What was missing? | A run that stopped names what it lacked and why (EN-8). When a step stopped, the two agree. When every step passed, the run blames none of them |
| Which rules decided? | Each rule comes from an element the record names, and each has one result |
| What was decided? | A violated rule refuses the run. A run that stopped is a closure failure, and broke no rule. Any other run is admitted |
| How did it end? | The route's last end, in the class the workflow gives it. A run no grant let in ends as refused |

**What stays outside.** A record names each input by its digest and never holds the value (EV-18). So the
tool shows that a result follows from what the rules found, and a holder of the inputs alone can evaluate a
condition again.

`--plant` alters a copy of each kind of run in memory, one field at a time, and each alteration has to be
found. The tool prints each miss and a count, and exits 1 on any. It uses only the Python standard library.
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
from pathlib import Path


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def named(value, names: dict):
    """The plan with each address replaced by the name it stands for."""
    if isinstance(value, dict):
        return {k: named(v, names) for k, v in value.items()}
    if isinstance(value, list):
        return [named(v, names) for v in value]
    return names.get(value, value) if type(value) is int else value


def open_snapshots(folder: Path) -> dict[str, dict]:
    """Each sealed plan, by the identity of the root that seals it."""
    out = {}
    for root in folder.rglob("root.json"):
        body = root.read_bytes()
        plan, addresses = (root.parent / "projections" / f"{n}.json" for n in ("execution_plan", "addresses"))
        if not plan.is_file():
            continue
        sealed = {sha(p.read_bytes()): p for p in (plan, addresses)}
        if any(d.encode() not in body for d in sealed):
            raise SystemExit(f"refused: {root.parent} holds a plan its root does not seal")
        names = {a["address"]: a["name"] for a in json.loads(addresses.read_text())}
        whole = named(json.loads(plan.read_text()), names)
        flows = {w["workflow"]: dict(w) for w in whole["workflows"]}
        for op in whole["operations"]:
            flows[op["workflow"]].update({k: op[k] for k in ("ingress", "egress", "security")})
        out[sha(body)] = flows
    return out


def consequence(d: dict) -> list[str]:
    """What any record must agree on: its rules, their results and what follows from them."""
    wrong, rules = [], [r["rule"] for r in d["results"]]
    if sorted(rules) != sorted(d["rules_supplied"]) or len(set(rules)) != len(rules):
        wrong.append("the rules supplied and the rules with a result differ")
    # a measurement, such as the run of a case file, applies the platform's rules and no closure of its own
    if d["record_type"] not in ("component_check", "run_cases"):
        elements = {e["element"] for e in d["closure"]}
        wrong += [f"{r} comes from no element the record names" for r in rules if r.partition("#")[0] not in elements]
    stopped = d["resulting_state"].split(":", 1)[0] == "stopped_at"
    violated = any(r["result"] == "violated" for r in d["results"])
    lacked = d.get("missing")
    if stopped and lacked is None:
        wrong.append("the run stopped, and the record names nothing it lacked")
    at = (d.get("path") or [{}])[-1]
    if lacked is not None and "stopped" in at and (lacked["prerequisite"], lacked["basis"]) != (at["contract"], at["stopped"]):
        wrong.append("the record gives another basis for the failure than the step that stopped")
    if lacked is not None and at and "stopped" not in at and lacked["prerequisite"] == at["contract"]:
        wrong.append("the record blames a step that passed")
    due = "refused_closure_failure" if lacked is not None else "refused_by_rule" if violated else "admitted"
    if d["consequence"] != due:
        wrong.append(f"the results give {due}, and the record says {d['consequence']}")
    if stopped and violated:
        wrong.append("the run broke a rule, and the record says it stopped")
    return wrong


def judge(d: dict, snapshots: dict[str, dict]) -> list[str]:
    """What the determinative part `d` says that its snapshot does not support."""
    flows = snapshots.get(d["input_ref"].partition("@")[2])
    if flows is None:
        return ["the record names no sealed snapshot"]
    elements = {e["element"] for e in d["closure"]}
    ran = [w for w in flows if w in elements]
    if len(ran) != 1:
        return [f"the record names {len(ran)} workflows of its snapshot"]
    flow, wrong = flows[ran[0]], consequence(d)
    if flow["ingress"] not in elements:
        wrong.append("the record leaves out the workflow's ingress")
    path, replay = d.get("path", []), "replay_of" in d
    rules = [r["rule"] for r in d["results"]]
    granted = [r for r in rules if r.partition("#")[0] == flow["security"]]
    repeated = rules == [f"{flow['ingress']}#request_identity"] and not path
    if not granted and not replay and not repeated:
        wrong.append("no rule of the workflow's grant set decided its start")

    steps, at, end = {s["step"]: s for s in flow["steps"]}, flow["first"], None
    for i, took in enumerate(path):
        step = steps.get(took["step"])
        if step is None or took["step"] != at:
            wrong.append(f"step {i + 1} is {took['step']}, and the plan puts {at} there")
            break
        asked = (step.get("handler") or {}).get("ask")
        if took["contract"] != (asked or step["contract"]) or not asked and took["contract"] not in elements:
            wrong.append(f"{took['step']} names a contract the plan or the record does not")
        if took["continuation"].startswith("stopped") and i == len(path) - 1:
            end = "stopped"
            break
        route = next((o for o in step["on"] if o["outcome"] == took["outcome"]), None)
        if route is None:
            wrong.append(f"{took['step']} declares no outcome {took['outcome']}")
            break
        due = f"end:{route['end']}" if "end" in route else route["next"]
        if took["continuation"] != due:
            wrong.append(f"{took['step']} goes on to {took['continuation']}, and the plan says {due}")
            break
        at, end = route.get("next"), route.get("end")
    else:
        if path and end is None:
            wrong.append("the path ends before the workflow does")

    state = d["resulting_state"].split(":", 1)
    stopped = state[0] == "stopped_at"
    violated = any(r["result"] == "violated" for r in d["results"])
    if end == "stopped" and not stopped:
        wrong.append("the path stopped, and the record gives the run an outcome")
    if not stopped:
        classes = {c["outcome"]: c["class"] for c in flow["classes"]}
        outcome, _, klass = state[1].partition(":")
        if classes.get(outcome) != klass:
            wrong.append(f"the workflow gives {outcome} the class {classes.get(outcome)}, and the record says {klass}")
        if path and end not in (None, "stopped") and end != outcome:
            wrong.append(f"the path ends as {end}, and the record says {outcome}")
        if not path and not replay and not violated:
            wrong.append("the run took no step, broke no rule and replays nothing")
    return wrong


def plants(d: dict):
    """One altered copy of `d` per field a dishonest recorder could change."""
    def altered(what, change):
        c = copy.deepcopy(d)
        change(c)
        return what, c
    yield altered("another snapshot", lambda c: c.update(input_ref=c["input_ref"].partition("@")[0] + "@" + "0" * 64))
    yield altered("another consequence", lambda c: c.update(consequence="admitted" if c["consequence"] != "admitted" else "refused_by_rule"))
    yield altered("a rule left out", lambda c: c.update(rules_supplied=c["rules_supplied"][1:] if c["rules_supplied"] else ["x#y"]))
    yield altered("no workflow", lambda c: c.update(closure=[e for e in c["closure"] if "::DBWF_" not in e["element"]]))
    if "missing" in d:
        yield altered("no missing prerequisite", lambda c: c.pop("missing"))
        if "stopped" in (d.get("path") or [{}])[-1]:
            yield altered("another basis", lambda c: c["missing"].update(basis="somebody said so"))
    if d["results"]:
        yield altered("a result turned round", lambda c: c["results"][0].update(result="violated" if all(r["result"] == "holds" for r in c["results"]) else "holds") or
                      [r.update(result="holds") for r in c["results"][1:]])
    if not d["resulting_state"].startswith("stopped_at"):
        yield altered("another class", lambda c: c.update(resulting_state=c["resulting_state"].rpartition(":")[0] + ":" + ("refused" if not c["resulting_state"].endswith(":refused") else "accepted")))
    if d.get("path"):
        yield altered("another outcome of a step", lambda c: c["path"][0].update(outcome="no_such_outcome", continuation="end:nowhere"))
        yield altered("another contract", lambda c: c["path"][0].update(contract="platform::PBSW_NONE"))
        if len(d["path"]) > 1:
            yield altered("a step left out", lambda c: c["path"].pop(0))
            if not d["path"][-1]["continuation"].startswith("stopped"):
                yield altered("a path cut short", lambda c: c["path"].pop())


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if a != "--plant"]
    if len(args) < 2:
        print(__doc__)
        return 2
    snapshots = open_snapshots(Path(args[0]))
    files = [f for a in map(Path, args[1:]) for f in (sorted(a.glob("*.json")) if a.is_dir() else [a])]
    judged = others = missed = planted = escaped = 0
    kinds: set = set()
    for file in files:
        data = file.read_bytes()
        d = json.loads(data).get("determinative")
        if d is None:
            continue
        run = d["record_type"] == "execution"
        judged, others = judged + run, others + (not run)
        wrong = judge(d, snapshots) if run else consequence(d)
        if sha(data) != file.stem:
            wrong.append("the file's bytes do not hash to its name")
        missed += bool(wrong)
        for w in wrong:
            print(f"{file.stem[:12]}…: {w}")
        workflow = next((e["element"] for e in d["closure"] if "::DBWF_" in e["element"]), "")
        kind = (workflow, d["resulting_state"], len(d.get("path", [])))
        if "--plant" in argv and run and not wrong and kind not in kinds:
            kinds.add(kind)
            for what, c in plants(d):
                planted += 1
                if not judge(c, snapshots):
                    escaped += 1
                    print(f"{file.stem[:12]}…: nothing shows {what}")
    print(f"{judged} runs and {others} other decisions judged again, {missed} misses" + (f"; {planted} planted alterations, {escaped} escaped" if "--plant" in argv else ""))
    return 1 if missed or escaped or not judged else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
