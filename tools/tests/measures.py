"""Report case executions and the four regression measures (D121).

    python3 -I tools/tests/measures.py <laws catalog> <outputs folder> --run-cases <file>... --defects <file>... [--repeats <stream>...]

The build and change runners report outcomes in fixture order. A report matches only the
exact cases supplied to --defects. Only a refusal at the expected check earns law coverage.
`check_planted.py` reports a file of planted mistakes by itself. A fault that construction refused there earns
the law that its name starts with.
Run-case mutation predictions have no bearing on observed defect or execution counts.
`--repeats` names each stream that runs another stream's cases again, such as on the other store
format, so each case counts once. The stream's own checks still pass or fail.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent / "lanes")]
import check_lanes  # noqa: E402
import plant  # noqa: E402


def defects(paths: list[Path], reports: dict, known: set[str]) -> tuple[Counter, set[str]]:
    counts, covered = Counter(), set()
    for path in paths:
        data = json.loads(path.read_text())
        cases = data if isinstance(data, list) else data["cases"]
        outcomes = reports.pop(plant.fixture_id(cases), None)
        if not isinstance(outcomes, list) or len(outcomes) != len(cases) or not all(type(v) is bool for v in outcomes):
            raise ValueError(f"{path.name}: missing, stale or incomplete defect results")
        for case, passed in zip(cases, outcomes):
            law = case.get("law", [])
            ids = [law] if isinstance(law, str) else law
            if not isinstance(ids, list) or not all(isinstance(i, str) and i in known for i in ids):
                raise ValueError(f"{case['name']}: unknown or malformed law {law!r}")
            if case["expect"] is None:
                if ids:
                    raise ValueError(f"{case['name']}: a control cannot prove a law")
                counts["control" if passed else "control_failed"] += 1
            elif passed:
                counts["noticed"] += 1
                covered.update(ids)
            else:
                counts["missed"] += 1
    if reports:
        raise ValueError("defect results without a matching --defects fixture")
    return counts, covered


def measure(catalog: Path, outputs: Path, fixtures: list[Path], runs: list[Path], repeats: list[str]) -> int:
    laws = check_lanes.read_block(check_lanes.blocks_in(catalog)[0])["laws"]
    known = [entry["law"] for entry in laws]
    reports, cases, planted = {}, Counter(), set()
    for out in sorted(outputs.glob("*.txt")):
        if out.name.rsplit("-", 1)[0] in repeats:
            continue
        for line in out.read_text().splitlines():
            if line.startswith("defect results "):
                result = json.loads(line.removeprefix("defect results "))
                if result["fixture"] in reports:
                    raise ValueError(f"{out.name}: duplicate defect results")
                reports[result["fixture"]] = result["passed"]
            elif m := re.fullmatch(r"federation (?:one|link): (\d+) cases, (\d+) failed, (\d+) blocked", line):
                ran, failed, blocked = map(int, m.groups())
                cases["federation"] += ran
                cases["failed"] += failed
                cases["blocked"] += blocked
            elif m := re.fullmatch(r"(\d+) cases run, (\d+) failed", line):
                cases["state"] += int(m[1])
                cases["failed"] += int(m[2])
            elif m := re.match(r"(\d+) of (\d+) cases pass their run on snapshot ", line):
                cases["runtime"] += int(m[2])
                cases["failed"] += int(m[2]) - int(m[1])
            elif m := re.fullmatch(r"release \d+: all (\d+) cases pass", line):
                cases["runtime"] += int(m[1])
            elif line.startswith("elsewhere "):
                cases["elsewhere"] += 1
            elif line.startswith(("ok   the planted defect in ", "FAIL the planted defect in ")):
                cases["missed" if line.startswith("FAIL") else "noticed"] += 1
            elif m := re.fullmatch(r"(\d+) of (\d+) planted mistakes are noticed", line):
                cases["noticed"] += int(m[1])
                cases["missed"] += int(m[2]) - int(m[1])
            elif m := re.match(r"ok   (\w+): .*: construction refuses it under ", line):
                planted.add(m[1])

    counts, covered = defects(fixtures, reports, set(known))
    counts.update(cases)
    covered |= planted & set(known)
    total = counts["noticed"] + counts["missed"]
    controls = counts["control"] + counts["control_failed"]
    ran = sum(cases[k] for k in ("runtime", "state", "federation"))
    print(f"behavior cases: {ran} executed, {ran - cases['failed']} passed, {cases['failed']} failed, "
          f"{cases['blocked']} blocked, {cases['elsewhere']} assigned elsewhere")
    print(f"  {cases['runtime']} runtime (including rebuilds), {cases['state']} state, "
          f"{cases['federation']} federation (including link runs)")
    missing = [law for law in known if law not in covered]
    print(f"law coverage: {len(covered)} of {len(laws)} laws exercised by an expected refusal"
          + (f"; covered: {', '.join(k for k in known if k in covered)}" if covered else "")
          + (f"; uncovered: {', '.join(missing)}" if missing else ""))
    print(f"defect detection: {counts['noticed']} of {total} planted defects noticed as expected")
    print(f"controls: {counts['control']} of {controls} admitted, {counts['control_failed']} failed")

    removed = killed = 0
    for path in runs:
        for defect in json.loads(path.read_text()).get("planted_defects", []):
            if defect.get("kind") == "rule_removed":
                removed += 1
                killed += bool(defect.get("killed_by"))
    print(f"mutation detection: {killed} of {removed} removed rules noticed by a run case, as the run-case model predicts; no runtime mutant runs yet")
    later = [f"{law['law']} at the {law['stops_at']}" for law in laws if law["stops_at"] != "ledger"]
    print(f"escapes: {counts['missed']} unplanned" + (f"; by design, {', '.join(later)}" if later else ""))
    return int(bool(counts["missed"] or counts["control_failed"] or cases["failed"] or killed != removed))


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog", type=Path)
    parser.add_argument("outputs", type=Path)
    parser.add_argument("--defects", type=Path, nargs="+", required=True)
    parser.add_argument("--run-cases", type=Path, nargs="+", default=[])
    parser.add_argument("--repeats", nargs="+", default=[])
    args = parser.parse_args(argv[1:])
    try:
        return measure(args.catalog, args.outputs, args.defects, args.run_cases, args.repeats)
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"refused: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
