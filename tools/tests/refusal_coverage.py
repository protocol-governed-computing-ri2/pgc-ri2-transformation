"""Show that every refusal row can actually refuse (TR-3a): each condition a constitution row
refuses under has at least one planted defect that expects it.

    python3 -I tools/tests/refusal_coverage.py <constitution folder> <kind definition of kind definitions> --defects <case file>...

The tool reads each row's `refuses_when` from the constitutions' machine blocks. Rows that share a
condition share one check, so one planted defect covers them all. A case file covers a condition
when one of its cases expects a row that refuses under it, by `requirement` or by a row address
`<constitution>#<requirement>`, or names the condition itself.

**Every condition the checker's own code reports has a row** (`check_lanes.BUILT_IN`). A condition
no row names would refuse a proposal under no requirement, and the evidence would say only "no
admitted row".

**It counts the conditions that have an admitted lookalike (EN-3).** A lookalike is a case that
expects nothing and names, in `near`, the condition it brushes against: it changes what the
condition reads and stays within the requirement, so construction must admit it. The count shows
how far EN-3 is proved. It never fails the run.

**The checker implements exactly the field language the kind definition declares.** The kind definition
of kind definitions lists each value type in `field_language`. The tool compares that list with
`check_lanes.HOLDS`, and prints each type only one side names.

It prints one line per homeless condition and per condition no case covers, then
`<covered> of <all> conditions have a planted defect`. It exits 1 when any condition is homeless or
uncovered. Uses only the Python standard library.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lanes"))
import check_lanes  # noqa: E402

ROW = re.compile(r"\{requirement: ([\w-]+),[^\n]*?refuses_when: (\w+)")


def main(argv: list[str]) -> int:
    if len(argv) < 5 or argv[3] != "--defects":
        print(__doc__)
        return 2
    rows: dict[str, str] = {}
    for f in sorted(Path(argv[1]).glob("*.md")):
        for m in ROW.finditer(f.read_text()):
            rows[m.group(1)] = m.group(2)
    if not rows:
        print(f"refused: {argv[1]} holds no row that refuses")
        return 2
    blocks = check_lanes.blocks_in(Path(argv[2]))
    declared = {e["holds"] for e in check_lanes.read_block(blocks[0])["declaration"].get("field_language") or []}
    language = sorted(declared ^ set(check_lanes.HOLDS))
    for h in language:
        print(f"field language {h}: {'the contract declares it, and the checker lacks it' if h in declared else 'the checker implements it, and the contract does not declare it'}")
    text = "".join(Path(f).read_text() for f in argv[4:])
    expected = set(re.findall(r'"requirement": "([\w-]+)"', text)) | set(re.findall(r"#([A-Z]+-\d+[a-z]?)(?![\w-])", text))
    named = set(re.findall(r"\w+", text))
    near = set(re.findall(r'"near": "(\w+)"', text))
    homeless = sorted(set(check_lanes.BUILT_IN) - set(rows.values()))
    for c in homeless:
        print(f"homeless {c}: the checker reports it, and no row names it")
    conditions = sorted(set(rows.values()))
    covered = {c for r, c in rows.items() if r in expected or c in named}
    for c in conditions:
        if c not in covered:
            print(f"uncovered {c}: rows {', '.join(r for r, x in rows.items() if x == c)}")
    print(f"{len(covered)} of {len(conditions)} conditions have a planted defect")
    print(f"{len(near & set(conditions))} of {len(conditions)} conditions have an admitted lookalike (EN-3)")
    print(f"the checker implements {len(check_lanes.HOLDS)} of {len(declared)} declared value types")
    return 0 if len(covered) == len(conditions) and not homeless and not language else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
