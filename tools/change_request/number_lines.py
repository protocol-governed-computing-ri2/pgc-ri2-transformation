"""Number every line of a problem statement, so tables, packages and changes can cite it (D-56).

    python3 number_lines.py <problem_statement.md>            number the lines that have no number yet
    python3 number_lines.py <problem_statement.md> --check    report unnumbered lines and repeated numbers

A line is a paragraph, a list item, or a row in the body of a table, under a heading
`## Q<n> · …`. Its number is `Q<n>.<m>`, written in backticks at the start of the line: after the
list marker, or in the first cell of a table row. A number never changes. A new line takes the next
free number in its question, so numbers within a question need not run in reading order. Lines
before the first question, headings, rules, block quotes and code are not numbered, and neither is a
table whose first heading is `Clarify`: it holds a worker's proposal or question about the line above
it, which the owner answers in place.

Retire a line by rewording it, never by removing it: the tool reuses a removed number that was
the highest in its question.

Numbering changes no word of the statement. `--check` exits 1 when a line has no number, or a number
appears twice.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

QUESTION = re.compile(r"^## Q(\d+)\b")
MARK = re.compile(r"`Q(\d+)\.(\d+)`")
LIST_ITEM = re.compile(r"^(\s*(?:[-*]|\d+\.)\s+)(.*)$")
TABLE_ROW = re.compile(r"^(\s*\|\s*)(.*)$")
SEPARATOR = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
NOT_A_LINE = re.compile(r"^\s*(#|>|---\s*$|```)")


def items(lines: list[str]) -> list[tuple[int, int, int]]:
    """Each numbered line as (index in the file, question, where the number goes)."""
    found, question, fenced, previous_blank, clarify = [], None, False, True, False
    for i, line in enumerate(lines):
        if line.strip().startswith("```"):
            fenced = not fenced
            previous_blank = False
            continue
        if fenced:
            continue
        q = QUESTION.match(line)
        if q:
            question, previous_blank = int(q[1]), True
            continue
        if not line.strip():
            previous_blank = True
            continue
        if question is None or NOT_A_LINE.match(line):
            previous_blank = False
            continue
        row = TABLE_ROW.match(line)
        if line.lstrip().startswith("|"):
            header = i + 1 < len(lines) and SEPARATOR.match(lines[i + 1])
            if header:
                clarify = line.strip().strip("|").split("|")[0].strip() == "Clarify"
            elif not SEPARATOR.match(line) and not clarify:
                found.append((i, question, len(row[1])))
            previous_blank = False
            continue
        clarify = False
        item = LIST_ITEM.match(line)
        if item:
            found.append((i, question, len(item[1])))
        elif previous_blank:
            found.append((i, question, len(line) - len(line.lstrip())))
        previous_blank = False
    return found


def number(text: str) -> tuple[str, list[str]]:
    """The statement with every line numbered, and the problems found on the way."""
    lines = text.split("\n")
    found = items(lines)
    used: dict[int, set[int]] = {}
    problems = []
    for i, q, at in found:
        m = MARK.match(lines[i][at:])
        if m:
            if int(m[1]) != q:
                problems.append(f"line {i + 1}: {m[0]} stands under Q{q}")
            if int(m[2]) in used.setdefault(int(m[1]), set()):
                problems.append(f"line {i + 1}: {m[0]} appears twice")
            used[int(m[1])].add(int(m[2]))
    for i, q, at in found:
        if not MARK.match(lines[i][at:]):
            n = max(used.setdefault(q, set()), default=0) + 1
            used[q].add(n)
            lines[i] = f"{lines[i][:at]}`Q{q}.{n}` {lines[i][at:]}"
    return "\n".join(lines), problems


def main(argv: list[str]) -> int:
    if len(argv) not in (2, 3) or (len(argv) == 3 and argv[2] != "--check") or not Path(argv[1]).is_file():
        print(__doc__.split("\n\n")[1])
        return 2
    path = Path(argv[1])
    text = path.read_text()
    numbered, problems = number(text)
    if len(argv) == 3:
        lines = text.split("\n")
        missing = [i for i, _, at in items(lines) if not MARK.match(lines[i][at:])]
        for i in missing:
            problems.append(f"line {i + 1} has no number: {lines[i].strip()[:60]}")
        for p in problems:
            print(p)
        print(f"{len(items(lines))} lines, {len(missing)} unnumbered, {len(problems) - len(missing)} other problems")
        return 1 if problems else 0
    for p in problems:
        print(p)
    if problems:
        return 1
    added = numbered.count("`Q") - text.count("`Q")
    path.write_text(numbered)
    print(f"{len(items(numbered.split(chr(10))))} lines, {added} numbered now")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
