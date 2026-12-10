"""Show that the inspector renders the reading view the authoring tool writes (D63).

    python3 -I tools/tests/view_cases.py <inspect> <release package>

The test asks `inspect --release <package> --view` for every artifact leaf of the package's head, in
one call, and renders the same leaves with `tools/lanes/draw_reading_views.py`. The two must match
byte for byte. The package holds no `views/` folder.

It prints one line per mismatch and `<n> views, <failed> failed`. Uses only the Python standard
library.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("lanes", "lib")]
import draw_reading_views  # noqa: E402
import store  # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    inspect, pkg = argv[1], Path(argv[2])
    head = json.loads((pkg / "release.json").read_bytes())["head"]
    seal = store.where(pkg / "snapshots", head)
    root = json.loads((seal / "root.json").read_bytes())
    leaves = [leaf for m in root["members"] for p in m["parts"] for leaf in p["leaves"]]
    failed = 0
    if (pkg / "views").exists():
        print("FAIL the package holds a views/ folder")
        failed += 1
    names, want = [], ""
    for leaf in leaves:
        if leaf["type"] == "component":
            continue
        f = store.leaf_file(seal, leaf)
        if f is None:
            print(f"FAIL {leaf['name']}: the package holds no file with its digest")
            failed += 1
            continue
        names.append(leaf["name"])
        want += draw_reading_views.view(json.loads(f.read_bytes()))
    got = subprocess.run([inspect, "--release", str(pkg), "--view", *names], capture_output=True, text=True)
    if got.returncode != 0 or got.stdout != want:
        mine, theirs = got.stdout.split("\n"), want.split("\n")
        at = next((i for i, (x, y) in enumerate(zip(mine, theirs)) if x != y), min(len(mine), len(theirs)))
        print(f"FAIL the inspector's views differ from the authoring tool's at line {at + 1}: {mine[at:at + 1]} against {theirs[at:at + 1]}")
        failed += 1
    print(f"{len(names)} views, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
