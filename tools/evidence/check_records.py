"""Check that determination records fit the shape the platform defines (EV-3, EV-16).

    python3 -I tools/evidence/check_records.py <registry> [<record.json or folder>...] [--executions-of <run_cases.json>]

The tool reads the determination record's shape from the one constitution in the registry that
defines it, and checks each record with the field language `tools/lanes/check_lanes.py` uses. Each record
must be named by the SHA-256 of its bytes. A folder stands for every record in it. The tool also checks
that the evidence content rule lists exactly the fields of that shape, so the two never part (EV-5). `--executions-of` checks a `run_cases` record and every
execution record it lists, from the same folder, so one command checks a whole run of the run cases.
The record lists each file in its observational part, and each file's determinative part must have
the digest its `captured_inputs` names (D30).
The tool prints one line per record that misses, and a count. It exits 1 when any record misses.
Uses only the Python standard library.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import check_lanes  # noqa: E402
import ledger  # noqa: E402
from check_parity import record_shape  # noqa: E402


def misses(path: Path, shape: dict) -> list[str]:
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != path.stem:
        return [f"{path.name} is not named by its digest"]
    found: list = []
    # a value the platform captured before a decision used it is a record of its own (EV-18)
    if list(json.loads(data)) == ["captured_input"]:
        return []
    check_lanes.fits(json.loads(data), shape, "record", check_lanes.Run({}, set(), set()), found)
    return [f"{path.stem[:12]}…: {c} {at}: {d}" for c, at, d in found]


def unlisted(registry: Path, shape: dict) -> list[str]:
    """Each field that the evidence content rule or the record's shape names, and the other leaves out."""
    rule = check_lanes.read_block(check_lanes.blocks_in(next(registry.glob("*/EVIDENCE_CONTENT_RULE/PPEC.md")))[0])["declaration"]["fields"]
    out = []
    for part in ("determinative", "observational"):
        out += sorted({f["field"] for f in rule if f["class"] == part} ^ set(shape["fields"][part]["fields"]))
    return out


def main(argv: list[str]) -> int:
    args = argv[2:]
    runs = []
    if "--executions-of" in args:
        at = args.index("--executions-of")
        runs, args = args[at + 1:], args[:at]
    if len(argv) < 3 or len(runs) > 1 or (not args and not runs):
        print(__doc__)
        return 2
    shape = record_shape(Path(argv[1]), check_lanes)
    todo = [r for a in map(Path, args) for r in (sorted(a.glob("*.json")) if a.is_dir() else [a])]
    listed = unlisted(Path(argv[1]), shape)
    if listed:
        print(f"refused: the evidence content rule and the determination record differ in {', '.join(listed)}")
        return 1
    for r in map(Path, runs):
        run = json.loads(r.read_bytes())
        det = run["determinative"]
        if det.get("record_type") != "run_cases":
            print(f"refused: {r.name} is no run_cases record")
            return 2
        todo.append(r)
        files = run["observational"].get("environment_readings", [])
        if len(files) != len(det["captured_inputs"]):
            print(f"refused: {r.name} lists {len(files)} files for {len(det['captured_inputs'])} cases")
            return 2
        for captured, name in zip(det["captured_inputs"], files):
            path = r.parent / f"{name}.json"
            if ledger.digest(json.loads(path.read_bytes())["determinative"]) != captured:
                print(f"refused: {path.name} is not the determination {captured[:12]}… the record names")
                return 2
            todo.append(path)
    wrong = [m for p in todo for m in misses(p, shape)]
    for m in wrong:
        print(m)
    print(f"{len(todo)} records, {len(wrong)} misses")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
