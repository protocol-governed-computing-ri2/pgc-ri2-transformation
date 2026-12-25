"""Give the runtime one planted run at a time, and check that it refuses or stops each one as the case says.

    python3 -I tools/tests/runtime_cases.py <run-state-cases> <binding snapshot> <cases.json> --evidence <dir> --fuel <units>

The case file belongs to the domain. It names the `domain` and its `cases`. Each case has a `name`, the
`law` its refusal shows, `expect`, the outcome of the planted run, and `steps` and `store`, which are the
steps and the `expect` of a state case (`pgc-ri2-execution/crates/checks/src/run_state_cases.rs`). A
case with `expect` null is a control: the runtime must admit its runs. The runner gives each case to
`run-state-cases` on its own, four at once. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import plant  # noqa: E402

WORKERS = 4


def main(argv: list[str]) -> int:
    if len(argv) != 8 or argv[4] != "--evidence" or argv[6] != "--fuel":
        print(__doc__)
        return 2
    runner, snapshot, spec = argv[1], argv[2], json.loads(Path(argv[3]).read_text())
    cases = spec["cases"]
    for case in cases:
        if case["expect"] is not None and not any(s.get("expect") == case["expect"] for s in case["steps"]):
            print(f"refused: {case['name']}: no step expects {case['expect']}")
            return 1

    def run(case: dict) -> tuple[bool, str]:
        with tempfile.TemporaryDirectory() as tmp:
            one = Path(tmp) / "case.json"
            one.write_text(json.dumps({"domain": spec["domain"], "cases": [{"case": case["name"], "steps": case["steps"], "expect": case.get("store", {})}]}))
            done = subprocess.run([runner, snapshot, str(one), "--evidence", argv[5], "--fuel", argv[7]], capture_output=True, text=True)
        said = (done.stdout + done.stderr).strip()
        return done.returncode == 0 and "1 cases run, 0 failed" in said, said

    with ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(run, cases))
    for case, (ok, said) in zip(cases, done):
        print(f"{'ok  ' if ok else 'FAIL'} {case['name']}")
        if not ok:
            print("     " + said.replace("\n", "\n     "))
    return plant.report(cases, [ok for ok, _ in done])


if __name__ == "__main__":
    sys.exit(main(sys.argv))
