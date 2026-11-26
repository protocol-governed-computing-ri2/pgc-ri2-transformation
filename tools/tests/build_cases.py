"""Plant one mistake at a time in a copy of a domain, or of the tools, and check that the build stops at
the right stage and names the right cause.

    python3 -I tools/tests/build_cases.py <domain folder> <platform folder> <workspace> <cases.json>

Each case copies the domain folder, and the transformation's `tools/` and `catalogs/`, into a scratch
folder. It applies its steps there (`tools/tests/plant.py`), and runs the copied build against the
real platform. A step's `file` starts with `domain/` or `tools/`. Each case names the refusal line
the build must print, `refused at stage <n>, <step>: the cause is <cause>`, or `null` for a copy the
build must finish. A case may also give `names`, a line the build's output must hold, such as the
ledger questions behind a candidate construction refuses. Snapshots and records go to the scratch folder, and modules to the workspace's
module store, under their digests. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import plant  # noqa: E402

TRANSFORMATION = HERE.parent.parent


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__)
        return 2
    domain, platform, workspace = Path(argv[1]).resolve(), Path(argv[2]).resolve(), Path(argv[3]).resolve()
    cases = json.loads(Path(argv[4]).read_text())
    failed = 0
    for case in cases:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            copy = root / domain.name
            shutil.copytree(domain, copy)
            for part in ("tools", "catalogs"):
                shutil.copytree(TRANSFORMATION / part, root / "transformation" / part,
                                ignore=shutil.ignore_patterns("__pycache__"))
            places = {"domain": copy, "tools": root / "transformation" / "tools"}
            for step in case["steps"]:
                head, _, rest = step["file"].partition("/")
                plant.apply(step, lambda f, h=head, r=rest: places[h] / r)
            r = subprocess.run([sys.executable, "-I", root / "transformation" / "tools" / "build" / "build.py", "domain", copy,
                                "--platform", platform, "--workspace", workspace, "--into", root / "into"],
                               capture_output=True, text=True)
            out = r.stdout + r.stderr
            want = case["expect"]
            refusal = next((line for line in out.splitlines() if line.startswith("refused")), None)
            ok = (r.returncode == 0 and refusal is None) if want is None else (r.returncode == 1 and refusal == want)
            if "names" in case and case["names"] not in [line.strip() for line in out.splitlines()]:
                ok, refusal = False, f"{refusal}, without the line {case['names']!r}"
            if ok:
                print(f"ok       {case['name']}" + (f" → {refusal}" if refusal else " → builds"))
            else:
                failed += 1
                print(f"FAILED   {case['name']}: expected {want or 'a build'}, got {refusal or f'exit {r.returncode}'}")
                print("\n".join(f"         {line}" for line in out.strip().splitlines()[-8:]))
    print(f"\n{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
