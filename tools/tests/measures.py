"""Report the regression's four measures, each on its own and never as one percentage.

    python3 -I tools/tests/measures.py <laws catalog> <outputs folder> --run-cases <file>... --defects <file>...

- **Law coverage:** the laws of `catalogs/COHERENCE_LAWS_V0.md` that at least one planted defect
  proves, in a defect file or among a run cases file's `planted_defects`. A defect proves a law when its case name starts with the law, as in `K1: …`, or when what
  it `makes` ends with the law in brackets, as in `… (K5)`.
- **Defect detection:** the planted defects the suites refused. The tool reads each check's output
  in the outputs folder, which the regression writes, and adds up every `<n> cases, <m> failed`
  line and every planted module that `run-cases` reports.
- **Mutation detection:** the rules removed from a run that some run case notices. Each run cases
  file lists them under `planted_defects` with kind `rule_removed` and the cases that kill them.
- **Escapes:** the defects that reach construction or the runtime. A law that stops later than the
  ledger lets its defects reach that stage by design. Any failed defect case is an escape no law
  planned.

It exits 1 when a defect case failed or a removed rule survives. Uses only the Python standard
library.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / "checker")]
import check_lanes  # noqa: E402


def lists(rest: list[str]) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    flag = None
    for a in rest:
        if a.startswith("--"):
            flag = a
            out.setdefault(a, [])
        elif flag:
            out[flag].append(a)
    return out


def proves(case: dict) -> set[str]:
    found = set()
    m = re.match(r"([A-Z]\d+)(?:, ([A-Z]\d+))*:", str(case.get("name", "")))
    if m:
        found |= set(re.findall(r"[A-Z]\d+", str(case["name"]).split(":")[0]))
    m = re.search(r"\(([A-Z]\d+(?:, [A-Z]\d+)*)\)\s*$", str(case.get("makes", "")))
    if m:
        found |= set(re.findall(r"[A-Z]\d+", m.group(1)))
    return found


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    laws = check_lanes.read_block(check_lanes.blocks_in(Path(argv[1]))[0])["laws"]
    outputs = Path(argv[2])
    opts = lists(argv[3:])

    # law coverage
    proved: dict[str, int] = {}
    for f in opts.get("--defects", []) + opts.get("--run-cases", []):
        data = json.loads(Path(f).read_text())
        cases = data if isinstance(data, list) else data.get("cases", data.get("planted_defects", [data]))
        for case in cases:
            for law in proves(case):
                proved[law] = proved.get(law, 0) + 1
    covered = [law["law"] for law in laws if proved.get(law["law"])]
    uncovered = [law["law"] for law in laws if not proved.get(law["law"])]

    # defect detection
    total = failed = 0
    for out in sorted(outputs.glob("*.txt")):
        text = out.read_text()
        for n, m in re.findall(r"^(\d+) cases, (\d+) failed$", text, re.M):
            total, failed = total + int(n), failed + int(m)
        total += len(re.findall(r"^(?:ok  |FAIL) the planted defect", text, re.M))
        failed += len(re.findall(r"^FAIL the planted defect", text, re.M))

    # mutation detection
    removed = killed = 0
    for f in opts.get("--run-cases", []):
        for d in json.loads(Path(f).read_text()).get("planted_defects", []):
            if d.get("kind") == "rule_removed":
                removed += 1
                killed += bool(d.get("killed_by"))

    # escapes
    later = [f"{law['law']} at the {law['stops_at']}" for law in laws if law["stops_at"] != "ledger"]

    print(f"law coverage: {len(covered)} of {len(laws)} laws have a planted defect"
          + (f"; none yet for {', '.join(uncovered)}" if uncovered else ""))
    print(f"defect detection: {total - failed} of {total} planted defects refused")
    print(f"mutation detection: {killed} of {removed} removed rules noticed by a run case")
    print(f"escapes: {failed} unplanned; by design, {', '.join(later)}" if later else f"escapes: {failed} unplanned")
    return 1 if failed or killed != removed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
