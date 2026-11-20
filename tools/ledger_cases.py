"""Plant one defect at a time in a copy of a ledger, and check that the ledger checker finds it.

    python3 -I tools/ledger_cases.py <template> <ledger> <decisions>

Each case changes one file in a temporary folder and names the kind of finding it expects. The
untouched ledger must check clean first. Uses only the Python standard library.
"""

from __future__ import annotations

import io
import shutil
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ledger  # noqa: E402

# (name, file, text to find, replacement, the finding kind expected)
CASES = [
    ("answer changed without confirmation", "ledger", "refuses_with: Enter a positive integer.", "refuses_with: Enter a whole number.", "decisions"),
    ("question heading reworded", "ledger", "### C-1 · state · What does the domain remember?", "### C-1 · state · What does the domain keep?", "template"),
    ("question removed", "ledger", "### O-3 · table ·", "### O-9 · table ·", "template"),
    ("field the question does not define", "ledger", "  routes: []", "  routes: []\n  priority: high", "shape"),
    ("list question answered with a mapping", "ledger", "### O-4 · announces · Which events does each operation announce?\n`many` · seeds `DBEV` · traces `3a` §8\nfields: `operation`, `event`, `carries`\n```yaml\n[]", "### O-4 · announces · Which events does each operation announce?\n`many` · seeds `DBEV` · traces `3a` §8\nfields: `operation`, `event`, `carries`\n```yaml\nevent: none", "shape"),
    ("input that is not a term", "ledger", "    start: {type: text", "    begin: {type: text", "terms"),
    ("rule reads an undeclared input", "ledger", "start.matches('^ *[1-9][0-9]* *$')", "begin.matches('^ *[1-9][0-9]* *$')", "references"),
    ("case names an undeclared outcome", "ledger", "  then: shows the sequence\n  gives: [1]", "  then: finished\n  gives: [1]", "references"),
    ("authorization names an undeclared actor", "ledger", "  actors: [collatz user]", "  actors: [admin]", "references"),
    ("rule matches an input that is not text", "ledger", "    start: {type: text", "    start: {type: whole_number", "types"),
    ("every log entry only implied", "decisions", "confirmation: explicit", "confirmation: implied", "decisions"),
]


def run(template: Path, led: Path, dec: Path) -> tuple[int, str]:
    out = io.StringIO()
    with redirect_stdout(out):
        code = ledger.check(template, led, dec)
    return code, out.getvalue()


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__)
        return 1
    template, led, dec = map(Path, argv[1:])
    code, _ = run(template, led, dec)
    if code != 0:
        print("refused: the untouched ledger does not check clean")
        return 1
    failed = 0
    for name, which, find, replace, kind in CASES:
        with tempfile.TemporaryDirectory() as tmp:
            l2, d2 = Path(tmp) / led.name, Path(tmp) / dec.name
            shutil.copy(led, l2)
            shutil.copy(dec, d2)
            target = l2 if which == "ledger" else d2
            text = target.read_text()
            if find not in text:
                print(f"broken   {name}: the text to change is missing")
                failed += 1
                continue
            target.write_text(text.replace(find, replace) if which == "decisions" else text.replace(find, replace, 1))
            code, report = run(template, l2, d2)
            hit = any(line.startswith(f"{kind}: ") and not line.startswith(f"{kind}: 0 ") for line in report.splitlines())
            if code == 1 and hit:
                print(f"found    {name} → {kind}")
            else:
                print(f"MISSED   {name} → expected {kind}")
                failed += 1
    print(f"\n{len(CASES)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
