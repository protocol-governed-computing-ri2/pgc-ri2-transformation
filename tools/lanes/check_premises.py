"""Check that each premise of a proof still stands on a law or a test that exists.

    python3 -I tools/lanes/check_premises.py <workspace> <laws catalog> [--lean <lean>]

`proofs/PREMISES.md` lists each proof with its premises. The tool refuses the list when:

- the proof's file differs from the one the named version of Lean checked;
- the proof takes a premise about a design, a field of its `Checked` structure, that the list leaves out;
- a premise names no law and no test, a law the catalog lacks, or a test its suite lacks.

Construction refuses a release that breaks a law, so a premise that stands on a law holds in every release.
With `--lean` the tool also runs the proof through Lean. It prints each miss and a count, and exits 1 on
any. It uses only the Python standard library.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import check_proofs  # noqa: E402
from check_model_rules import block  # noqa: E402


def misses(entry: dict, text: str, laws: set[str], known: dict[str, list[str]]) -> list[str]:
    out = []
    if hashlib.sha256(text.encode()).hexdigest() != entry["sha256"]:
        out.append(f"the file changed since {entry['checked_with']} checked it")
    checked = re.search(r"^structure Checked .*?where\n((?:  .*\n)+)", text, re.M)
    fields = set(re.findall(r"^  (\w+)\s*:", checked.group(1), re.M)) if checked else set()
    listed = {p["premise"] for p in entry["premises"]}
    out += [f"the proof takes `{f}`, and the list leaves it out" for f in sorted(fields - listed)]
    if not fields:
        out.append("the proof states no premise about a design")
    for p in entry["premises"]:
        if not p.get("laws") and not p.get("tests"):
            out.append(f"`{p['premise']}` stands on no law and no test")
        out += [f"`{p['premise']}` names the law {law}, which the catalog lacks" for law in p.get("laws", []) if law not in laws]
        for test in p.get("tests", []):
            suite, _, case = test.partition(": ")
            if not case or not any(check_proofs.plain(case) in t for t in known.get(suite, [])):
                out.append(f"`{p['premise']}` cites `{test}`, and no test has that name")
    return out


def main(argv: list[str]) -> int:
    if len(argv) not in (3, 5) or (len(argv) == 5 and argv[3] != "--lean"):
        print(__doc__)
        return 2
    workspace, proofs = Path(argv[1]), Path(argv[1]) / "pgc-ri2-transformation" / "proofs"
    laws = {entry["law"] for entry in block(Path(argv[2]))["laws"]}
    known, entries, found = check_proofs.known_tests(workspace), block(proofs / "PREMISES.md")["proofs"], []
    for entry in entries:
        file = proofs / entry["proof"]
        found += [f"{entry['proof']}: {m}" for m in misses(entry, file.read_text(), laws, known)]
        if len(argv) == 5:
            ran = subprocess.run([argv[4], str(file)], capture_output=True, text=True)
            found += [f"{entry['proof']}: Lean refuses it: {ran.stdout[:300]}"] if ran.returncode or "sorry" in ran.stdout else []
    left = {p.name for p in proofs.glob("*.lean")} - {e["proof"] for e in entries}
    found += [f"{name} has no entry in the list" for name in sorted(left)]
    premises = sum(len(e["premises"]) for e in entries)
    print("\n".join(found + [f"{premises} premises of {len(entries)} proofs, {len(found)} misses"]))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
