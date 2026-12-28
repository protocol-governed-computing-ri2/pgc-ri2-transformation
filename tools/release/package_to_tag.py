"""Give the command that publishes a release's identity outside its package, as a signed tag (RP11).

    python3 -I tools/release/package_to_tag.py <release folder> <domains repository>

A release's identity is the SHA-256 of its `release.json`. The tag names the domain and the change
request the release builds, `release/<domain>/cr-<n>`, and its message holds the release identity
and its predecessor. Rewriting a past release changes its identity, so the published tag no longer
matches, and anyone can see it.

The tool reads the package, checks that its folder is named by its identity, and prints one
`git tag -s` command for the domains repository. It never runs git: tags, like commits, belong to
the owner, who signs with their own key. Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    pkg, repo = Path(argv[1]).resolve(), Path(argv[2])
    data = (pkg / "release.json").read_bytes()
    identity = hashlib.sha256(data).hexdigest()
    if pkg.name != identity:
        print(f"refused: the folder is named {pkg.name}, and its release.json gives {identity}")
        return 1
    root = json.loads(data)
    system = root["system"]
    derivation = json.loads((pkg / "verification" / f"DERIVATION_{system.upper()}.json").read_text())
    m = re.match(r"CR_(\d+)_", derivation["ledger"]["file"])
    if not m:
        print(f"refused: the derivation record names no change request in {derivation['ledger']['file']}")
        return 1
    tag = f"release/{system}/cr-{m.group(1)}"
    message = f"{system} release {identity}, change request {m.group(1)}, after {root['predecessor']}"
    print(f'git -C {repo} tag -s {tag} -m "{message}"')
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
