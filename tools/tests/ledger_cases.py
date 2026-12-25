"""Plant one defect at a time in a copy of a ledger, and check that the ledger checker finds it.

    python3 -I tools/tests/ledger_cases.py <template> <ledger> <decisions> <cases.json> [--laws <kind definition>...]

The case file belongs to the domain. Each case lists steps (`tools/tests/plant.py`) whose `file` is
`ledger` or `decisions`, applied to copies in a temporary folder, and names the kind of finding it
expects. A case may also name `says`, a text the report must hold. A lookalike names `finding: null`:
its change is near a defect and still allowed, so the checker finds nothing but the decision log's
missing confirmation of the changed answer. With `--laws`, the checker also applies the kind definitions' laws (`check_ledger.py check --laws`).
The untouched ledger must check clean first. Uses only the Python standard library.
"""

from __future__ import annotations

import io
import shutil
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import json  # noqa: E402

import ledger  # noqa: E402
import plant  # noqa: E402

def run(template: Path, led: Path, dec: Path, laws: list | None = None) -> tuple[int, str]:
    out = io.StringIO()
    with redirect_stdout(out):
        code = ledger.check(template, led, dec, laws, complete=True)
    return code, out.getvalue()


def main(argv: list[str]) -> int:
    laws = [Path(a) for a in argv[6:]] if len(argv) > 6 and argv[5] == "--laws" else None
    if len(argv) != 5 and laws is None:
        print(__doc__)
        return 1
    template, led, dec, cases_file = map(Path, argv[1:5])
    cases = json.loads(cases_file.read_text())
    code, _ = run(template, led, dec, laws)
    if code != 0:
        print("refused: the untouched ledger does not check clean")
        return 1
    failed = 0
    for case in cases:
        name, kind = case["name"], case["finding"]
        with tempfile.TemporaryDirectory() as tmp:
            l2, d2 = Path(tmp) / led.name, Path(tmp) / dec.name
            shutil.copy(led, l2)
            shutil.copy(dec, d2)
            for step in case["steps"]:
                plant.apply(step, {"ledger": l2, "decisions": d2}.__getitem__)
            code, report = run(template, l2, d2, laws)
            if kind is None:
                kinds = {line.split(":")[0] for line in report.splitlines()
                         if line.endswith(("finding", "findings")) and ": 0 findings" not in line}
                if kinds <= {"decisions"}:
                    print(f"allowed  {name}")
                else:
                    print(f"REFUSED  {name}: {', '.join(sorted(kinds))}")
                    failed += 1
                continue
            hit = any(line.startswith(f"{kind}: ") and not line.startswith(f"{kind}: 0 ") for line in report.splitlines())
            hit = hit and case.get("says", "") in report
            if code == 1 and hit:
                print(f"found    {name} → {kind}")
            else:
                print(f"MISSED   {name} → expected {kind}")
                failed += 1
    print(f"\n{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
