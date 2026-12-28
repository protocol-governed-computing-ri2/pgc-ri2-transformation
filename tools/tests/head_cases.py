"""Show that each system has one head (RP7, P5): construction seals one successor of a snapshot in a
system's chain, and refuses a second.

    python3 -I tools/tests/head_cases.py <construct> <domain folder> <snapshots> <components> <proposal> <file> <find> <replace>

`<proposal>` names a change proposal in the domain's `construction_proposals/`, already sealed into
`<snapshots>` against a snapshot of the same domain, with its components in `<components>`. The tool
copies the domain's registry and proposals into a scratch folder and runs two cases, each sealing
into `<snapshots>` with records in the scratch folder:

| Case | Construction |
|---|---|
| the same proposal again | seals the same snapshot, the successor the store already holds |
| the proposal, with `<file>` changed by replacing `<find>` with `<replace>`, and the proposal stating the file's new digest | refuses a second head before it seals anything |

It prints one line per case and `<n> cases, <failed> failed`. Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def main(argv: list[str]) -> int:
    if len(argv) != 9:
        print(__doc__)
        return 2
    construct, domain, snapshots = str(Path(argv[1]).resolve()), Path(argv[2]).resolve(), str(Path(argv[3]).resolve())
    cache, proposal, changed, find, replace = str(Path(argv[4]).resolve()), argv[5], argv[6], argv[7], argv[8]
    failed = 0
    for name, edit, want in [("the same proposal again", None, "sealed snapshot "),
                             (f"the proposal with {Path(changed).name} changed", (changed, find, replace), "a second head")]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / domain.name
            for part in ("registry", "construction_proposals"):
                shutil.copytree(domain / part, root / part)
            if edit:
                f = root / edit[0]
                text = f.read_text()
                if text.count(edit[1]) != 1:
                    print(f"FAIL {name}: {edit[0]} holds {edit[1]!r} {text.count(edit[1])} times, and the case needs it once")
                    failed += 1
                    continue
                before = hashlib.sha256(f.read_bytes()).hexdigest()
                f.write_text(text.replace(edit[1], edit[2]))
                listing = root / "construction_proposals" / f"{proposal}.yaml"
                listing.write_text(listing.read_text().replace(before, hashlib.sha256(f.read_bytes()).hexdigest()))
            done = subprocess.run([construct, f"{proposal}.yaml", "--snapshots", snapshots, "--seal", snapshots,
                                   "--evidence", str(Path(tmp) / "evidence"), "--components", cache], capture_output=True, text=True, cwd=root / "construction_proposals")
            said = [line.strip() for line in done.stdout.splitlines() if want in line or line.startswith(("sealing refused", "refused"))]
            ok = any(want in line for line in said) and (done.returncode == 0) == (edit is None)
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name} → {said[-1][:140] if said else done.stdout.strip()[-140:]}")
    print(f"\n2 cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
