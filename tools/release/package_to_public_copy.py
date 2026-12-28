"""Make a public copy of a release package (RP12).

    python3 -I tools/release/package_to_public_copy.py <package> --out <dir>

A decision log holds people's names and their own words. A public copy withholds each one and keeps
everything else. The tool copies the package into `<dir>/<release identity>/`, removes each
requirement whose header declares a decision log (`identity: … · ledger …`), and lists the removed
paths in `withheld.json` beside the root.

**The copy keeps `release.json` byte for byte, so it keeps the release identity.** The root still
lists each withheld member by digest, so anyone holding the full package can show that a withheld
log is the one the release names. The verifier, `inspect --release`, accepts a withheld member only
when `withheld.json` names it, and only under `requirements/`.

It prints `public copy <identity>: <n> withheld`. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

LOG = re.compile(r"^identity: `[^`]+` · ledger `[^`]+`", re.M)


def main(argv: list[str]) -> int:
    if len(argv) != 4 or argv[2] != "--out":
        print(__doc__)
        return 2
    package, out = Path(argv[1]).resolve(), Path(argv[3]).resolve()
    root = json.loads((package / "release.json").read_bytes())
    logs = sorted(m["path"] for m in root["members"]
                  if m["path"].startswith("requirements/") and m["path"].endswith(".md")
                  and LOG.search((package / m["path"]).read_text()))
    if not logs:
        print(f"refused: {package.name} holds no decision log to withhold")
        return 1
    copy = out / package.name
    if copy.exists():
        shutil.rmtree(copy)
    shutil.copytree(package, copy, ignore=shutil.ignore_patterns(".*"))
    for path in logs:
        (copy / path).unlink()
    (copy / "withheld.json").write_bytes(json.dumps({"withheld": logs}, sort_keys=True, separators=(",", ":")).encode())
    print(f"public copy {package.name}: {len(logs)} withheld")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
