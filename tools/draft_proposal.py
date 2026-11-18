"""Draft a proposal from the lane artifacts in a folder.

A proposal tells construction exactly which candidates to consider. This tool helps the proposer
write one: it lists every lane artifact under the folder, with the identity its machine block
declares and the sha256 of its bytes. The proposer reviews the draft, removes what they do not
propose, and then hands it to construction. Construction never runs this tool, and never looks in
a folder (GC-4).

The draft lists candidates in identity order, so the same lanes always give the same draft. A file
with no readable identity is listed as `undeclared`, and construction refuses it.

It uses only the Python standard library.

Usage: draft_proposal.py <lanes-dir> <proposal-name> <claimed-profile> <proposed-by> <out.yaml>
"""

from __future__ import annotations

import hashlib
import os
import re
import sys
from pathlib import Path

IDENTITY_LINE = re.compile(r"^  identity: (\S+)$", re.M)


def declared_identity(text: str) -> str:
    blocks = re.findall(r"^```yaml\n(.*?)^```", text, re.S | re.M)
    if len(blocks) != 1:
        return "undeclared"
    found = IDENTITY_LINE.findall(blocks[0])
    return found[0] if len(found) == 1 else "undeclared"


def main(lanes: Path, name: str, profile: str, proposer: str, out: Path) -> int:
    rows = []
    for f in sorted(lanes.glob("*/*.md")):
        data = f.read_bytes()
        rel = os.path.relpath(f.resolve(), out.parent.resolve())
        rows.append((declared_identity(data.decode()), rel, hashlib.sha256(data).hexdigest()))
    rows.sort()
    lines = [
        "# Drafted by tools/draft_proposal.py. The proposer reviews it before construction reads it.",
        f"proposal: {name}",
        "baseline: none",
        f"claimed_profile: {profile}",
        f"proposed_by: {proposer}",
        "candidates:",
    ]
    lines += [f"  - {{identity: {i}, file: {r}, sha256: {h}}}" for i, r, h in rows]
    out.write_text("\n".join(lines) + "\n")
    print(f"wrote {out} with {len(rows)} candidates")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 6:
        print(__doc__)
        sys.exit(2)
    a = sys.argv
    sys.exit(main(Path(a[1]), a[2], a[3], a[4], Path(a[5])))
