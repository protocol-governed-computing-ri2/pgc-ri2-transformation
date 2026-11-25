"""Prove the construction rows that hold by construction's own code, on a real genesis proposal.

    python3 -I tools/tests/construction_cases.py <construct> <genesis proposal> --modules <dir>

Each case runs construction in a scratch folder, and compares what it seals and what it decides. A record's
observational part holds the run's duration, so the cases compare the determinative part:

| Case | Rows |
|---|---|
| the same proposal twice builds the same snapshot, byte for byte | GC-9, SM-10 |
| a full evidence folder changes nothing: the same snapshot and the same decisions | AI-15, EN-13, EV-4 |
| shuffled candidates give the same report, the same decisions and the same snapshot | GS-8 |
| moved files give the same snapshot | ID-7, ID-8, ID-9, MB-6 |
| acceptance passes the snapshot right after sealing | GC-13 |
| a closure failure and a rule refusal leave different consequences | CA-12, EE-7, SM-4 |

A rewritten proposal names each file by its absolute path, so it can sit anywhere. The tool never
writes inside the repository. It prints one line per case, then `<n> cases, <m> failed`, and exits 1
on any failure. Uses only the Python standard library.
"""

from __future__ import annotations

import filecmp
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ENTRY = re.compile(r"^(\s*- \{identity: \S+, file: )(\S+)(, sha256: \w+\})$", re.M)


def run(cmd: list) -> subprocess.CompletedProcess:
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True)


def sealed(out: str) -> str | None:
    m = re.search(r"^sealed snapshot (\w+)", out, re.M)
    return m.group(1) if m else None


def recorded(out: str) -> str | None:
    m = re.search(r"^recorded (\w+)", out, re.M)
    return m.group(1) if m else None


def report(out: str) -> str:
    """What construction decided, without the lines that name where it wrote."""
    return "\n".join(l for l in out.splitlines() if not l.startswith(("recorded ", "sealed snapshot ", "proposal ")))


def same_tree(a: Path, b: Path) -> bool:
    c = filecmp.dircmp(a, b)
    if c.left_only or c.right_only or c.funny_files:
        return False
    if any(not filecmp.cmp(a / f, b / f, shallow=False) for f in c.common_files):
        return False
    return all(same_tree(a / d, b / d) for d in c.common_dirs)


def rewrite(proposal: Path, out: Path, place=None, shuffle: bool = False, spoil: str | None = None) -> Path:
    """Write the proposal again at `out`, each file by its absolute path. `place` moves each file
    first; `shuffle` reorders each list; `spoil` replaces one text in the result."""
    text = proposal.read_text()

    def absolute(m: re.Match) -> str:
        src = (proposal.parent / m.group(2)).resolve()
        dst = place(src) if place else src
        return f"{m.group(1)}{dst}{m.group(3)}"

    text = ENTRY.sub(absolute, text)
    if shuffle:
        lines = text.split("\n")
        runs, i = [], 0
        while i < len(lines):
            if ENTRY.match(lines[i]):
                j = i
                while j < len(lines) and ENTRY.match(lines[j]):
                    j += 1
                runs.append((i, j))
                i = j
            else:
                i += 1
        rng = random.Random(7)
        for i, j in runs:
            part = lines[i:j]
            rng.shuffle(part)
            lines[i:j] = part
        text = "\n".join(lines)
    if spoil:
        old, new = spoil.split("=>")
        at = text.index("candidates:") if old.startswith("sha256") else 0
        assert old in text[at:], old
        text = text[:at] + text[at:].replace(old, new, 1)
    out.write_text(text)
    return out


def determined(evidence: Path, out: str) -> dict:
    """The record's determinative part, without the proposal's own digest."""
    r = recorded(out)
    if not r:
        return {}
    d = json.loads((evidence / f"{r}.json").read_text())["determinative"]
    return {k: v for k, v in d.items() if k != "subject_ref"}


def consequence(evidence: Path, out: str) -> str | None:
    return determined(evidence, out).get("consequence")


def main(argv: list[str]) -> int:
    if len(argv) != 5 or argv[3] != "--modules":
        print(__doc__)
        return 2
    construct, proposal, modules = Path(argv[1]).resolve(), Path(argv[2]).resolve(), Path(argv[4]).resolve()
    results: list[tuple[str, bool, str]] = []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        plain = rewrite(proposal, t / "plain.yaml")

        def seal(p: Path, name: str, evidence: str | None = None) -> tuple[subprocess.CompletedProcess, Path]:
            snaps = t / f"snaps_{name}"
            ev = t / (evidence or f"ev_{name}")
            return run([construct, p, "--evidence", ev, "--seal", snaps, "--modules", modules]), snaps

        r1, s1 = seal(plain, "one")
        r2, s2 = seal(plain, "two")
        id1, id2 = sealed(r1.stdout), sealed(r2.stdout)
        ok = bool(id1) and id1 == id2 and same_tree(s1 / id1, s2 / id2) \
            and determined(t / "ev_one", r1.stdout) == determined(t / "ev_two", r2.stdout)
        results.append(("the same proposal twice builds the same snapshot, byte for byte", ok, f"{id1} and {id2}"))

        r3, _ = seal(plain, "three", evidence="ev_one")
        ok = sealed(r3.stdout) == id1 and determined(t / "ev_one", r3.stdout) == determined(t / "ev_one", r1.stdout)
        results.append(("a full evidence folder changes nothing: the same snapshot and the same decisions", ok, sealed(r3.stdout) or r3.stdout[-300:]))

        r4, _ = seal(rewrite(proposal, t / "shuffled.yaml", shuffle=True), "shuffled")
        ok = sealed(r4.stdout) == id1 and sorted(report(r4.stdout).splitlines()) == sorted(report(r1.stdout).splitlines()) \
            and determined(t / "ev_shuffled", r4.stdout) == determined(t / "ev_one", r1.stdout)
        results.append(("shuffled candidates give the same report, the same decisions and the same snapshot", ok, sealed(r4.stdout) or r4.stdout[-300:]))

        moved = t / "moved"

        def place(src: Path) -> Path:
            dst = moved / f"elsewhere_{len(list(moved.rglob('*.*'))) if moved.exists() else 0}" / f"renamed{src.suffix}"
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
            return dst

        r5, _ = seal(rewrite(proposal, t / "moved.yaml", place=place), "moved")
        results.append(("moved files give the same snapshot", sealed(r5.stdout) == id1, sealed(r5.stdout) or r5.stdout[-300:]))

        acc = run([construct, "--accept", s1 / id1]) if id1 else None
        results.append(("acceptance passes the snapshot right after sealing", bool(acc) and acc.returncode == 0,
                         (acc.stdout + acc.stderr)[-200:] if acc else "nothing sealed"))

        nobase = rewrite(proposal, t / "nobase.yaml", spoil="baseline: none=>baseline: " + "0" * 64)
        (t / "empty").mkdir()
        rc = run([construct, nobase, "--evidence", t / "ev_closure", "--snapshots", t / "empty"])
        bad = rewrite(proposal, t / "bad.yaml", spoil="sha256: =>sha256: 0")
        rr = run([construct, bad, "--evidence", t / "ev_rule"])
        c1, c2 = consequence(t / "ev_closure", rc.stdout), consequence(t / "ev_rule", rr.stdout)
        ok = c1 == "refused_closure_failure" and c2 == "refused_by_rule"
        results.append(("a closure failure and a rule refusal leave different consequences", ok, f"{c1} and {c2}"))

    failed = 0
    for name, ok, detail in results:
        print(f"{'ok    ' if ok else 'FAILED'} {name}")
        if not ok:
            failed += 1
            print(f"       {detail}")
    print(f"\n{len(results)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
