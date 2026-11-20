"""Write a domain's derivation record, and report its three measures of completeness.

    python3 -I tools/derivation.py <template> <ledger> <decisions> <registry> <profile> <binding> <record.json>

The tool regenerates both of the domain's lanes from its ledger into a scratch folder, with
`tools/generate_policy.py` and `tools/generate_behavior.py`, and compares each element with the
registry byte for byte. It regenerates the run cases with `tools/generate_cases.py` and compares
them with the file beside the ledger the same way. It refuses, and writes no record, when the
ledger does not check clean, when an element or the run cases differ from their regeneration, or
when an element in the domain's namespace has no generator behind it. Nobody edits a generated element, and this is where
the machine proves it.

The record is provenance, not evidence (`3e` §2, §7): it says where each element came from, and
decides nothing. For each element it holds the identity, kind, file and sha256, the answers it came
from, and what governs it. It names the ledger, the decision log, the template, each generator and
each platform artifact read, by sha256. It lists what the machine left out and the question that
blocks it. It holds no time, so the same inputs always give the same bytes.

The three measures, each on its own (`doc/DOMAIN_DESIGN_PROPOSAL.md` §6):

- **declaration:** every question answered, and no open question;
- **derivation:** every element matches its regeneration, and nothing is blocked;
- **conformance:** every component passes conformance, and every case passes its run.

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
sys.path.insert(0, str(HERE))
import check_lanes  # noqa: E402
import generate_behavior  # noqa: E402
import generate_cases  # noqa: E402
import generate_policy  # noqa: E402
import ledger  # noqa: E402

GENERATORS = {"tools/generate_policy.py": generate_policy, "tools/generate_behavior.py": generate_behavior,
              "tools/generate_cases.py": generate_cases}
LANES = ("domain-policy", "domain-behavior")
NEEDS_COMPONENT = ("domain_capability_transform", "domain_capability_side_effect")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def quiet(fn, *args):
    out = io.StringIO()
    with redirect_stdout(out):
        code = fn(*args)
    return code, out.getvalue()


def files_in(registry: Path, ns: str) -> dict[str, Path]:
    """Each domain-lane file whose machine block declares an identity in the namespace `ns`."""
    found = {}
    for lane in LANES:
        for f in sorted((registry / lane).glob("*/*.md")):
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


def main(argv: list[str]) -> int:
    if len(argv) != 8:
        print(__doc__)
        return 1
    template, led, dec, registry, profile, binding, out = (Path(argv[1]), Path(argv[2]), Path(argv[3]),
                                                           Path(argv[4]), argv[5], Path(argv[6]), Path(argv[7]))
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
    with tempfile.TemporaryDirectory() as tmp:
        scratch = Path(tmp)
        for tool, args in (("tools/generate_policy.py", [str(scratch), profile]),
                           ("tools/generate_behavior.py", [str(scratch), str(binding)])):
            code, said = quiet(GENERATORS[tool].main, [tool, str(template), str(led), str(dec), *args])
            if code != 0:
                print(said)
                print(f"refused: {tool} refused the ledger")
                return 1
        regenerated = {rel: f.read_bytes() for rel, f in files_in(scratch, ns).items()}
        cases_file = led.parent / f"CASES_{ns.upper()}_V0.json"
        code, said = quiet(generate_cases.main, ["tools/generate_cases.py", str(template), str(led), str(dec),
                                                  str(registry), str(scratch / "cases.json")])
        if code != 0:
            print(said)
            print("refused: tools/generate_cases.py refused the cases")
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
        wrong.append(f"{cases_file} is missing: generate it")
    elif cases_file.read_bytes() != cases_bytes:
        wrong.append(f"{cases_file} differs from its regeneration")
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
    measures = {
        "declaration": {"answered": len(asked) - len(unanswered), "of": len(asked), "unanswered": unanswered,
                        "open": open_items, "full": not unanswered and not open_items},
        "derivation": {"match_regeneration": len(elements), "of": len(elements),
                       "blocked": [b["question"] for b in blocked], "full": not blocked},
        "conformance": {"components_conform": 0, "of": len(components), "cases_pass": 0, "cases": cases,
                        "full": not components and cases == 0},
    }
    record = {
        "record": "derivation",
        "domain": ns,
        "ledger": {"identity": led_id, "file": str(led), "sha256": sha(led)},
        "decisions": {"file": str(dec), "sha256": sha(dec)},
        "template": {"file": str(template), "sha256": sha(template)},
        "generators": [{"tool": t, "sha256": sha(HERE.parent / t)} for t in GENERATORS],
        "reads": [{"identity": re.search(r"^  identity: (\S+)$", binding.read_text(), re.M).group(1),
                   "file": str(binding), "sha256": sha(binding)}],
        "inspector_reads": [],
        "elements": elements,
        "cases": {"file": str(cases_file), "sha256": sha(cases_file), "run_cases": cases,
                  "against_a_planted_defect": sum(c["runs_against"] == "a planted defect" for c in run_cases)},
        "blocked": blocked,
        "measures": measures,
    }
    out.write_text(json.dumps(record, indent=1, sort_keys=True, ensure_ascii=False) + "\n")

    d, v, c = measures["declaration"], measures["derivation"], measures["conformance"]
    full = lambda m: "full" if m["full"] else "not full"
    print(f"wrote {out}")
    print(f"declaration: {d['answered']} of {d['of']} questions answered"
          f"{'; unanswered: ' + ', '.join(d['unanswered']) if d['unanswered'] else ''}"
          f"{'; open: ' + ', '.join(d['open']) if d['open'] else ''} · {full(d)}")
    print(f"derivation: {v['match_regeneration']} of {v['of']} elements match their regeneration"
          f"{'; blocked: ' + ', '.join(b['question'] + ' (' + b['seeds'] + ')' for b in blocked) if blocked else ''} · {full(v)}")
    print(f"conformance: {c['components_conform']} of {c['of']} components conform; "
          f"{c['cases_pass']} of {c['cases']} cases pass their run · {full(c)}")
    complete = all(m["full"] for m in measures.values())
    print(f"{ns} is {'complete' if complete else 'not complete'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
