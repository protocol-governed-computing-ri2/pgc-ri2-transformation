"""Run the condition language's shared cases through the Python evaluator.

    python3 -I tools/tests/cel_cases.py ../pgc-ri2-construction/tests/cel_cases.txt

Each line of the case file names what an expression gives (`true`, `false` or `fault`), the
expression, and its bindings as a flow mapping. Construction's tests read the same file, so both
readers agree on every case. Uses only the Python standard library.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import check_lanes  # noqa: E402  (its flow reader matches construction's)
import condition_language as cl  # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 1
    failed = total = 0
    for line in Path(argv[1]).read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        want, expr, bindings = line.split("\t")
        env = {"admitted": {}, **check_lanes.scalar(bindings)}
        cl._steps[0] = 0
        try:
            got = "true" if cl.truth(cl.evaluate(cl.parse(expr), env, cl.helpers(env))) else "false"
        except cl.Fault:
            got = "fault"
        total += 1
        if got != want:
            failed += 1
            print(f"FAILED   {expr[:70]}  {bindings[:40]}: expected {want}, got {got}")
    print(f"{total} conditions evaluated alike, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
