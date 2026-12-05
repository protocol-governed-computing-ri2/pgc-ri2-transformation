"""Write a domain's derivation record, and report its three measures of completeness.

    python3 -I tools/evidence/check_derivation.py <template> <ledger> <decisions> <registry> <inspect> <baseline> <record.json> --cases <run cases.json> [--requests <case requests.md>] [--checks <check.json>...] [--runs <run_cases.json>]

The tool regenerates both of the domain's lanes from its ledger into a scratch folder, with
`tools/lanes/ledger_to_policy.py` and `tools/lanes/ledger_to_behavior.py`, and compares each element with the
registry byte for byte. For a domain whose ledger declares links (template V1), it also regenerates the
semantic model with `tools/lanes/ledger_to_models.py`. A domain that keeps records names its
restated case requests with `--requests`, which the tool hands to `cases_to_run_cases.py`. It regenerates the run cases with `tools/lanes/cases_to_run_cases.py` and compares
them with the file `--cases` names the same way. It refuses, and writes no record, when the
ledger does not check clean, when an element or the run cases differ from their regeneration, or
when an element in the domain's namespace has no generator behind it. Nobody edits a generated element, and this is where
the machine proves it.

The record is provenance, not evidence (`3e` §2, §7): it says where each element came from, and
decides nothing. For each element it holds the identity, kind, file and sha256, the answers it came
from, and what governs it. It names the ledger, the decision log, the template, the run cases and
each generator by file name and sha256, never by folder, so the record has the same bytes wherever
the tool runs, and the baseline snapshot with each inspector read the generators asked of it. It lists what the machine left out and the question that
blocks it. It holds no time, so the same inputs always give the same bytes.

The three measures, each on its own (`doc/DESIGN.md` §28):

- **declaration:** every question answered, and no open question;
- **derivation:** every element matches its regeneration, and nothing is blocked;
- **verification:** every component passes its checks, and every case passes its run.

`--checks` names the component-check records, each in `evidence/` and named by its digest
(`check-component` in `pgc-ri2-execution`). The tool reads only the records it is given. It refuses
a record whose bytes do not match its name, or one that checks no component of this domain. A
record counts when it passed, and when the declaration it checked, asked of the inspector in the
record's own snapshot, equals the registry's. `--runs` names the `run_cases` record that
`run-cases` wrote. It counts when it ran the very cases file `--cases` names, and verification
counts each case that held through its run. This record names each of those records by the digest
of its determinative part, so a rerun of the same checks gives the same bytes (D30). Verification counts the cases a counted record ran at
the component, and each execution runtime binding whose module and record match a counted record. A case passes its run only when the runtime runs it end to end.

A domain is complete only when all three are full. Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import io
import json
import re
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).parent
sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import check_lanes  # noqa: E402
import ledger_to_behavior as generate_behavior  # noqa: E402
import cases_to_run_cases as generate_cases  # noqa: E402
import ledger_to_models as generate_models  # noqa: E402
import ledger_to_policy as generate_policy  # noqa: E402
import check_ledger as ledger  # noqa: E402
from baseline import Baseline  # noqa: E402

GENERATORS = {"tools/lanes/ledger_to_policy.py": generate_policy, "tools/lanes/ledger_to_behavior.py": generate_behavior,
              "tools/lanes/cases_to_run_cases.py": generate_cases}
LANES = ("domain-policy", "domain-behavior", "domain-binding")
NEEDS_COMPONENT = ("domain_capability_transform", "domain_capability_side_effect")


def where(beside: Path, identity: str) -> Path:
    """The folder of the snapshot an identity names, in the store that holds `beside` (D42). Every name
    gives a folder three deep, so the store sits three folders above `beside`, and its names index
    finds the identity."""
    store = beside.resolve().parents[2]
    for e in json.loads((store / "names.json").read_bytes()):
        if e["identity"] == identity:
            rel, prt = e["name"].rsplit(":", 1)
            own, _, platform = rel.partition("@")
            return store / (Path(platform, own, prt) if platform else Path(own, "genesis", prt))
    return store / identity


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def quiet(fn, *args):
    out = io.StringIO()
    with redirect_stdout(out):
        code = fn(*args)
    return code, out.getvalue()


def files_in(registry: Path, ns: str) -> dict[str, Path]:
    """Each file of a domain lane or of the domain binding whose machine block declares an identity
    in the namespace `ns`."""
    found = {}
    for lane in LANES:
        for f in sorted([*(registry / lane).glob("*/*.md"), *(registry / lane).glob("*/*.yaml")]):
            m = re.search(r"^  identity: (\S+)$", f.read_text(), re.M)
            if m and m.group(1).startswith(f"{ns}::"):
                found[str(f.relative_to(registry))] = f
    return found


def element(path: Path, rel: str) -> dict:
    block = check_lanes.read_block(check_lanes.blocks_in(path)[0])
    env, decl = block["envelope"], block.get("declaration", {})
    if "provenance" in decl:
        answers = decl["provenance"]["answers"]
    else:
        answers = [{"question": "O-2", "digest": decl["restates"]["digest"]}]
    return {"identity": env["identity"], "kind": env["kind"], "file": f"registry/{rel}", "sha256": sha(path),
            "answers": answers, "governed_by": env["governance"]["governed_by"]}


def seeds_of(qs: dict, qid: str) -> str:
    m = re.search(r"seeds (.*?) · traces", qs[qid]["fact"])
    return m.group(1).replace("`", "") if m else "nothing named"


def options(rest: list[str]) -> dict[str, list[str]] | None:
    """Read `--cases <file>`, `--requests <file>`, `--checks <file>...` and `--runs <file>...`. Gives None for
    anything else."""
    out: dict[str, list[str]] = {}
    flag = None
    for a in rest:
        if a in ("--cases", "--requests", "--checks", "--runs"):
            flag = a
            out.setdefault(a, [])
        elif flag is None:
            return None
        else:
            out[flag].append(a)
    return None if any(not v for v in out.values()) else out


def through_run(runs: list[str], cases_file: Path) -> tuple[list[int], list[dict]]:
    """The cases the run_cases record says held through their run, and what it was."""
    held, seen = [], []
    for name in runs:
        path = Path(name)
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != path.stem:
            raise SystemExit(f"refused: {path.name} is not named by its digest")
        det = json.loads(data)["determinative"]
        if det["record_type"] != "run_cases":
            raise SystemExit(f"refused: {path.name} is no run_cases record")
        why = "" if det["subject_ref"] == sha(cases_file) else "it ran another cases file"
        if not why:
            held = sorted(int(r["rule"].removeprefix("case_")) for r in det["results"] if r["result"] == "holds")
        seen.append({"record": ledger.digest(det), "snapshot": det["input_ref"], "cases_held": len(held) if not why else 0,
                     "counts": not why, "why": why})
    return held, seen


def binding_of(present: dict[str, Path], e: dict) -> dict:
    return check_lanes.read_block(check_lanes.blocks_in(present[e["file"].removeprefix("registry/")])[0])["declaration"]


def record_of(present: dict[str, Path], e: dict) -> str:
    return binding_of(present, e)["check"]["record"]


def digest_of(present: dict[str, Path], e: dict) -> str:
    return binding_of(present, e)["component"]["digest"]


def captured(folder: Path, d: str) -> dict:
    """One captured input of a component check: its own file beside the record, named by its digest."""
    path = folder / f"{d}.json"
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != d:
        raise SystemExit(f"refused: {path.name} is not named by its digest")
    return json.loads(data)["captured_input"]


def verify(checks: list[str], components: list[str], present: dict[str, Path], inspect: Path,
           baseline: Path) -> tuple[list[dict], list[str]]:
    """Read each component-check record. Give what each one checked and whether it counts, and the
    reasons any record cannot count at all."""
    declared = {}
    for f in present.values():
        block = check_lanes.read_block(check_lanes.blocks_in(f)[0])
        declared[block["envelope"]["identity"]] = block.get("declaration", {})
    checked, refused = [], []
    for name in checks:
        path = Path(name)
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != path.stem:
            refused.append(f"{path.name} is not named by its digest")
            continue
        det = json.loads(data)["determinative"]
        component = det["governing_ref"]
        if det["record_type"] != "component_check" or component not in components:
            refused.append(f"{path.name} checks no component of this domain")
            continue
        ran = [captured(path.parent, c) for c in det["captured_inputs"]]
        snapshot = where(baseline, det["input_ref"])
        reads = Baseline(inspect, snapshot)
        why = ""
        if det["consequence"] != "admitted":
            why = "it failed"
        elif reads.declaration(component) != declared[component]:
            why = f"it checked a declaration that differs from the registry's, in {det['input_ref']}"
        checked.append({"record": ledger.digest(det), "component": component, "module": det["subject_ref"],
                        "snapshot": det["input_ref"], "inspector_reads": reads.asked,
                        "cases": sorted(c["case"] for c in ran if "case" in c),
                        "input_sets": sorted(c["input_set"] for c in ran if "input_set" in c), "counts": not why, "why": why})
    return checked, refused


def main(argv: list[str]) -> int:
    lists = options(argv[8:])
    if lists is None:
        print(__doc__)
        return 1
    checks, runs = lists.get("--checks", []), lists.get("--runs", [])
    if len(runs) > 1:
        print("refused: give one run_cases record with --runs")
        return 1
    if len(lists.get("--cases", [])) != 1:
        print("refused: name the domain's run cases with --cases <file>")
        return 1
    cases_file = Path(lists["--cases"][0])
    requests = lists.get("--requests", [])
    if len(requests) > 1:
        print("refused: give one file of case requests with --requests")
        return 1
    template, led, dec, registry, out = Path(argv[1]), Path(argv[2]), Path(argv[3]), Path(argv[4]), Path(argv[7])
    baseline = Baseline(Path(argv[5]), Path(argv[6]))
    code, report = quiet(ledger.check, template, led, dec)
    if code != 0:
        print(report)
        print("refused: the ledger does not check clean, so nothing is derived")
        return 1
    qs = ledger.questions(led)
    a = {q: (ledger.read_yaml(v["raw"]) if v["raw"] is not None else None) for q, v in qs.items()}
    ns = a["P-1"]["name"]
    led_id = re.search(r"identity: `([^`]+)`", led.read_text()).group(1)

    # derivation: regenerate into a scratch registry, and compare
    models = ledger.keeps_state(qs)
    used = (["tools/lanes/ledger_to_models.py"] if models else []) + list(GENERATORS)
    with tempfile.TemporaryDirectory() as tmp:
        scratch = Path(tmp)
        if models:
            code, said = quiet(generate_models.main, template, led, dec, scratch)
            if code != 0:
                print(said)
                print("refused: tools/lanes/ledger_to_models.py refused the ledger")
                return 1
        for tool in ("tools/lanes/ledger_to_policy.py", "tools/lanes/ledger_to_behavior.py"):
            extra = ["--checks", *checks] if tool == "tools/lanes/ledger_to_behavior.py" and checks else []
            code, said = quiet(GENERATORS[tool].main, [tool, str(template), str(led), str(dec), str(scratch),
                                                       argv[5], argv[6], *extra], baseline)
            if code != 0:
                print(said)
                print(f"refused: {tool} refused the ledger")
                return 1
        regenerated = {rel: f.read_bytes() for rel, f in files_in(scratch, ns).items()}
        code, said = quiet(generate_cases.main, ["tools/lanes/cases_to_run_cases.py", str(template), str(led), str(dec),
                                                  str(registry), str(scratch / "cases.json"),
                                                  *(["--requests", requests[0]] if requests else [])])
        if code != 0:
            print(said)
            print("refused: tools/lanes/cases_to_run_cases.py refused the cases")
            return 1
        cases_bytes = (scratch / "cases.json").read_bytes()
    present = files_in(registry, ns)
    wrong = []
    for rel, data in regenerated.items():
        if rel not in present:
            wrong.append(f"registry/{rel} is missing: generate it")
        elif present[rel].read_bytes() != data:
            wrong.append(f"registry/{rel} differs from its regeneration")
    for rel in present:
        if rel not in regenerated:
            wrong.append(f"registry/{rel} has no generator behind it")
    if not cases_file.is_file():
        wrong.append(f"{cases_file.name} is missing: generate it")
    elif cases_file.read_bytes() != cases_bytes:
        wrong.append(f"{cases_file.name} differs from its regeneration")
    if wrong:
        print("refused: the registry holds what the ledger does not generate")
        print("\n".join(f"  {w}" for w in wrong))
        return 1
    elements = [element(present[rel], rel) for rel in sorted(present)]

    # what the machine left out, and why
    blocked = []
    for item in a.get("X-1") or []:
        for qid in item["blocks"]:
            blocked.append({"question": qid, "seeds": seeds_of(qs, qid), "waits_on": item["waits_on"], "why": "open"})
    for qid, v in a.items():
        if v is None and qid not in [b["question"] for b in blocked]:
            blocked.append({"question": qid, "seeds": seeds_of(qs, qid), "waits_on": "an answer", "why": "unanswered"})

    asked = [q for q in qs if q not in ("X-1", "X-2")]
    unanswered = [q for q in asked if a[q] is None]
    open_items = [q for item in (a.get("X-1") or []) for q in item["blocks"]]
    components = [e["identity"] for e in elements if e["kind"] in NEEDS_COMPONENT]
    run_cases = json.loads(cases_bytes)["run_cases"]
    cases = len(run_cases)
    checked, refused = verify(checks, components, present, Path(argv[5]), Path(argv[6]))
    if refused:
        print("refused: a component-check record cannot count")
        print("\n".join(f"  {r}" for r in refused))
        return 1
    counted = [c for c in checked if c["counts"]]
    passing = sorted({c["component"] for c in counted})
    at_component = sorted({n for c in counted for n in c["cases"]})
    held, run_records = through_run(runs, cases_file)
    bound = [e["identity"] for e in elements if e["kind"] == "domain_execution_runtime_binding"
             and any(c["record"] == record_of(present, e) and c["module"] == digest_of(present, e) for c in counted)]
    measures = {
        "declaration": {"answered": len(asked) - len(unanswered), "of": len(asked), "unanswered": unanswered,
                        "open": open_items, "full": not unanswered and not open_items},
        "derivation": {"match_regeneration": len(elements), "of": len(elements),
                       "blocked": [b["question"] for b in blocked], "full": not blocked},
        "verification": {"components_pass": len(passing), "of": len(components), "bound": len(bound),
                         "cases_at_component": len(at_component), "cases_pass": len(held), "cases": cases,
                         "full": len(passing) == len(components) == len(bound) and len(held) == cases},
    }
    record = {
        "record": "derivation",
        "domain": ns,
        "ledger": {"identity": led_id, "file": led.name, "sha256": sha(led)},
        # the log as it stood at the ledger's change request, as the release package carries it
        "decisions": {"file": dec.name, "sha256": hashlib.sha256(ledger.decisions_at(dec, ledger.header(led)["cr"]).encode()).hexdigest()},
        "template": {"file": template.name, "sha256": sha(template)},
        "generators": [{"tool": t, "sha256": sha(HERE.parent.parent / t)} for t in used],
        "baseline": baseline.identity,
        "inspector_reads": baseline.asked,
        "elements": elements,
        "cases": {"file": cases_file.name, "sha256": sha(cases_file), "run_cases": cases,
                  "against_a_planted_defect": sum(c["runs_against"] == "a planted defect" for c in run_cases)},
        "blocked": blocked,
        "component_checks": sorted(checked, key=lambda c: (c["component"], c["record"])),
        "run_cases": run_records,
        "measures": measures,
    }
    out.write_text(json.dumps(record, indent=1, sort_keys=True, ensure_ascii=False) + "\n")

    d, v, c = measures["declaration"], measures["derivation"], measures["verification"]
    full = lambda m: "full" if m["full"] else "not full"
    print(f"wrote {out}")
    print(f"declaration: {d['answered']} of {d['of']} questions answered"
          f"{'; unanswered: ' + ', '.join(d['unanswered']) if d['unanswered'] else ''}"
          f"{'; open: ' + ', '.join(d['open']) if d['open'] else ''} · {full(d)}")
    print(f"derivation: {v['match_regeneration']} of {v['of']} elements match their regeneration"
          f"{'; blocked: ' + ', '.join(b['question'] + ' (' + b['seeds'] + ')' for b in blocked) if blocked else ''} · {full(v)}")
    for r in run_records:
        print(f"  runs {r['record'][:12]}…: {r['cases_held']} cases held through their run" + ("" if r["counts"] else f"; does not count: {r['why']}"))
    for k in checked:
        print(f"  check {k['record'][:12]}…: {k['component']} {'counts' if k['counts'] else 'does not count: ' + k['why']}")
    print(f"verification: {c['components_pass']} of {c['of']} components pass their checks, "
          f"{c['bound']} bound to the record that passed them; "
          f"{c['cases_at_component']} of {c['cases']} cases pass at their component; "
          f"{c['cases_pass']} of {c['cases']} cases pass their run · {full(c)}")
    complete = all(m["full"] for m in measures.values())
    print(f"{ns} is {'complete' if complete else 'not complete'}")
    return 0


if __name__ == "__main__":
    sys.exit(ledger.guarded("tools/evidence/check_derivation.py", main, sys.argv))
