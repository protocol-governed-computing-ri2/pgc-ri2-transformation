"""Report the regression's four measures, each on its own and never as one percentage.

    python3 -I tools/tests/measures.py <laws catalog> <outputs folder> --run-cases <file>... --defects <file>...

- **Law coverage:** the laws of `catalogs/COHERENCE_LAWS.md` that at least one planted defect
  names in its `law` field, by catalog identifier. A case's name is never read for a law.
- **Defect detection:** the planted defects the suites refused. The tool reads each check's output
  in the outputs folder, which the regression writes, and adds up every `<n> cases, <m> failed`
  line and every planted component that `run-cases` reports.
- **Mutation detection:** the rules removed from a run that some run case notices. Each run cases
  file lists them under `planted_defects` with kind `rule_removed` and the cases that kill them. The
  run-case model predicts each kill; no runtime mutant runs yet, and the report says so.
- **Controls:** a defect case that expects a build is a control. It is reported apart from the
  defects.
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

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / "lanes")]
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
    """The coherence laws a case proves: only those it names in `law`, by catalog identifier. A
    case's name is never read for a law, since contract rules reuse the same letters (H14)."""
    law = case.get("law")
    return set(law) if isinstance(law, list) else {law} if isinstance(law, str) else set()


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

    # a control is a case that expects a build, not a refusal: it is counted apart (H14)
    controls = 0
    for f in opts.get("--defects", []):
        data = json.loads(Path(f).read_text())
        controls += sum(1 for c in (data if isinstance(data, list) else []) if c.get("expect") is None)
    total -= controls

    # mutation detection
    removed = killed = 0
    for f in opts.get("--run-cases", []):
        for d in json.loads(Path(f).read_text()).get("planted_defects", []):
            if d.get("kind") == "rule_removed":
                removed += 1
                killed += bool(d.get("killed_by"))

    # escapes
    later = [f"{law['law']} at the {law['stops_at']}" for law in laws if law["stops_at"] != "ledger"]

    print(f"law coverage: {len(covered)} of {len(laws)} laws have a planted defect that names them"
          + (f"; none yet for {', '.join(uncovered)}" if uncovered else ""))
    print(f"defect detection: {total - failed} of {total} planted defects refused, beside {controls} controls that build")
    print(f"mutation detection: {killed} of {removed} removed rules noticed by a run case, as the run-case model predicts; no runtime mutant runs yet")
    print(f"escapes: {failed} unplanned; by design, {', '.join(later)}" if later else f"escapes: {failed} unplanned")
    return 1 if failed or killed != removed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
