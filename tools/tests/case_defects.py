"""Plant one defect at a time in a copy of a domain's generated rules, and check that
`tools/lanes/cases_to_run_cases.py` refuses each one: the cases must catch a mistranslated rule. The clean
copy must pass.

    python3 -I tools/tests/case_defects.py <template> <ledger> <decisions> <registry> <cases.json>

The case file belongs to the domain. Each case lists steps (`tools/tests/plant.py`) whose files start
with `registry/`, and the text the refusal must hold, or nothing for a case that must pass. Uses
only the Python standard library.
"""

from __future__ import annotations

import io
import json
import shutil
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import cases_to_run_cases as generate_cases  # noqa: E402
import plant  # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) != 6:
        print(__doc__)
        return 1
    template, led, dec, registry, cases_file = argv[1], argv[2], argv[3], Path(argv[4]), Path(argv[5])
    cases = json.loads(cases_file.read_text())
    failed = 0
    for case in cases:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(registry, root / "registry")
            for step in case["steps"]:
                plant.apply(step, lambda f: root / f)
            out = io.StringIO()
            with redirect_stdout(out):
                code = generate_cases.main(["generate_cases", template, led, dec, str(root / "registry"), str(root / "cases.json")])
            said, expect = out.getvalue(), case["expect"]
            ok = code == 0 if expect is None else (code == 1 and expect in said)
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {case['name']}")
            if not ok:
                print("     " + said.replace("\n", "\n     "))
    print(f"\n{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
