"""Show that the inspector renders the reading view the authoring tool writes (D63).

    python3 -I tools/tests/view_cases.py <inspect> <release package>
    python3 -I tools/tests/view_cases.py <inspect> <sealed snapshot> <evidence folder> <operator token>

The test asks the inspector for the view of every artifact leaf of a package's head, in one call, or of
each artifact of a sealed domain's own, one after the other. It renders the same leaves with `tools/lanes/draw_reading_views.py`. The two must match
byte for byte. A package holds no `views/` folder.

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
    if len(argv) not in (3, 5):
        print(__doc__)
        return 2
    inspect, pkg = argv[1], Path(argv[2])
    sealed = len(argv) == 5
    seal = pkg if sealed else store.where(pkg / "snapshots", json.loads((pkg / "release.json").read_bytes())["head"])
    root = json.loads((seal / "root.json").read_bytes())
    leaves = [leaf for m in root["members"] for p in m["parts"] for leaf in p["leaves"]]
    failed = 0
    if (pkg / "views").exists():
        print("FAIL the package holds a views/ folder")
        failed += 1
    names, want = [], ""
    for leaf in leaves:
        if leaf["type"] == "component" or sealed and leaf["name"].startswith("platform::"):
            continue
        f = store.leaf_file(seal, leaf)
        if f is None:
            print(f"FAIL {leaf['name']}: the package holds no file with its digest")
            failed += 1
            continue
        names.append(leaf["name"])
        want += draw_reading_views.view(json.loads(f.read_bytes()))
    calls = [[str(pkg), "--evidence", argv[3], "--token", argv[4], "--view", n] for n in names] if sealed else [["--release", str(pkg), "--view", *names]]
    got = [subprocess.run([inspect, *c], capture_output=True, text=True) for c in calls]
    said = "".join(g.stdout for g in got)
    if any(g.returncode for g in got) or said != want:
        mine, theirs = said.split("\n"), want.split("\n")
        at = next((i for i, (x, y) in enumerate(zip(mine, theirs)) if x != y), min(len(mine), len(theirs)))
        print(f"FAIL the inspector's views differ from the authoring tool's at line {at + 1}: {mine[at:at + 1]} against {theirs[at:at + 1]}")
        failed += 1
    print(f"{len(names)} views, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
