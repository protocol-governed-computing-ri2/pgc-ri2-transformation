"""Plant one defect at a time in a copy of a domain's generated rules, and check that
`tools/generate_cases.py` refuses each one: the cases must catch a mistranslated rule. The clean
copy must pass.

    python3 -I tools/case_defects.py <template> <ledger> <decisions>

Uses only the Python standard library.
"""

from __future__ import annotations

import io
import shutil
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import generate_cases  # noqa: E402

DPCN = "domain-policy/DOMAIN_CONSTITUTION/DPCN_COLLATZ_CONJECTURE_V0.md"
DBTI = "domain-behavior/TRANSPORT_INGRESS/DBTI_COMPUTE_SEQUENCE_V0.md"
START = 'check: "start.matches('   # the machine block's rule 1, not the prose table


def replace(path: str, old: str, new: str):
    def plant(reg: Path) -> None:
        f = reg / path
        text = f.read_text()
        if text.count(old) != 1:
            raise SystemExit(f"anchor not found once in {path}: {old!r}")
        f.write_text(text.replace(old, new))
    return plant


# (name, plant, the text the refusal must hold, or None for the clean copy)
CASES = [
    ("the generated rules", None, None),
    ("a rule that lets a leading zero through",
     replace(DPCN, START + "'^ *[1-9][0-9]* *$')", START + "'^ *[0-9]+ *$')"),
     "case 2: expects a refusal, and every rule passes"),
    ("a rule that refuses a good start",
     replace(DPCN, START + "'^ *[1-9][0-9]* *$')", START + "'^[1-9][0-9]*$')"),
     "case 14: expects 'shows the sequence'"),
    ("a rule with the wrong message",
     replace(DPCN, '''check: "step_budget.matches('^ *$') || step_budget.matches('^ *[1-9][0-9]* *$')"
      says: "'Enter a positive integer.'"''', '''check: "step_budget.matches('^ *$') || step_budget.matches('^ *[1-9][0-9]* *$')"
      says: "'Enter a number.'"'''),
     "case 10: shows 'Enter a positive integer.'"),
    ("an authorization that admits anyone",
     replace(DBTI, '''when: "actor.name == 'collatz user'"''', '''when: "true"'''),
     "case 21: expects a refusal, and every rule passes"),
    ("an authorization that trims the name",
     replace(DBTI, '''when: "actor.name == 'collatz user'"''', '''when: "actor.name.matches('^ *collatz user *$')"'''),
     "case 24: expects a refusal, and every rule passes"),
]


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__)
        return 1
    template, led, dec = argv[1:]
    failed = 0
    for name, plant, expect in CASES:
        with tempfile.TemporaryDirectory() as tmp:
            reg = Path(tmp) / "registry"
            shutil.copytree(Path(__file__).parent.parent / "registry", reg)
            if plant:
                plant(reg)
            out = io.StringIO()
            with redirect_stdout(out):
                code = generate_cases.main(["generate_cases", template, led, dec, str(reg), str(Path(tmp) / "cases.json")])
            said = out.getvalue()
            ok = code == 0 if expect is None else (code == 1 and expect in said)
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name}")
            if not ok:
                print("     " + said.replace("\n", "\n     "))
    print(f"\n{len(CASES)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
