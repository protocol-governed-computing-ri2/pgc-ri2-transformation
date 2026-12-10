"""plant_component.py <planted.json> <implementation> <out>: copy the component crate a planted defect names, and
make its one edit.

A planted file names its edit in `edit`: the `crate` folder under `<implementation>`, the exact text
to `find` in `src/lib.rs`, and the text that replaces it. The text must occur exactly once, so a
regenerated component that no longer holds it refuses the plant, and never builds an unplanted copy.
The tool writes the copy to `<out>/<crate>`, without its build folder, ready to build.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__.splitlines()[0])
        return 2
    planted, implementation, out = json.loads(Path(argv[1]).read_text()), Path(argv[2]), Path(argv[3])
    edit = planted["edit"]
    target = out / edit["crate"]
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(implementation / edit["crate"], target, ignore=shutil.ignore_patterns("target"))
    lib = target / "src" / "lib.rs"
    text = lib.read_text()
    n = text.count(edit["find"])
    if n != 1:
        print(f"refused: {argv[1]} finds its text {n} times in {edit['crate']}, and must find it once")
        return 1
    lib.write_text(text.replace(edit["find"], edit["replace"]))
    print(f"planted {planted['component']} in {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
