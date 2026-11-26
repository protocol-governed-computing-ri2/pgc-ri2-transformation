"""Show that a release package verifies and runs from an empty folder, and that verification refuses
any altered member (P3).

    python3 -I tools/tests/release_cases.py <inspect> <run-cases> <package> --fuel <units>

The tool copies the package into a new, empty folder, verifies it with `inspect --release`, and
reruns every run case against its head, with nothing outside the copy. A planted module the run
cases need comes from the copy's `verification/planted/`. Then it forges copies, one
alteration each, and expects the verifier to refuse each one under the check it names:

| Alteration | Refused under |
|---|---|
| a member's bytes changed | members |
| a member deleted | members |
| a file the root does not list | totality |
| the root's bytes changed | identity |
| an evidence record's determinative part changed | members |
| a snapshot outside the chain | totality, before the chain check |
| a snapshot of the chain removed, and the root rewritten without it | snapshots |
| a root rewritten to leave an artifact out of `changed` | changed |

A rewritten root gets a new name, its own digest, so it passes the identity check, and the case
reaches the check it plants for.

**An evidence record's observational part may change (RP6).** One more copy changes a record's
time, and the verifier must still accept it.

**Every artifact of the domain traces to its ledger (P4).** The tool asks
`inspect --release <package> --trace <identity>` for each of the domain's artifacts in the head.
Each must name the ledger questions behind it, each answer confirmed in the packaged decision log.

It prints one line per case and `<n> cases, <failed> failed`. Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def copy(package: Path, into: Path) -> Path:
    shutil.copytree(package, into / package.name)
    return into / package.name


def first(pkg: Path, folder: str) -> Path:
    return sorted(p for p in (pkg / folder).rglob("*") if p.is_file())[0]


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def resign(pkg: Path, edit) -> Path:
    """Rewrite the root with `edit`, list every file again, and rename the folder after the new root."""
    root = json.loads((pkg / "release.json").read_bytes())
    edit(pkg, root)
    members = []
    for f in sorted(x for x in pkg.rglob("*") if x.is_file() and x.name != "release.json" and not x.name.startswith(".")):
        path, data = f.relative_to(pkg).as_posix(), f.read_bytes()
        d = canonical(json.loads(data)["determinative"]) if path.startswith("evidence/") else data
        members.append({"path": path, "digest": hashlib.sha256(d).hexdigest()})
    root["members"] = members
    data = canonical(root)
    (pkg / "release.json").write_bytes(data)
    return pkg.rename(pkg.parent / hashlib.sha256(data).hexdigest())


def break_chain(pkg: Path, root: dict) -> None:
    """Remove the snapshot the head builds on, so the chain names one the package does not hold."""
    baseline = json.loads((pkg / "snapshots" / root["head"] / "root.json").read_bytes())["provenance"]["baseline"]
    shutil.rmtree(pkg / "snapshots" / baseline)


def edit_record(pkg: Path, part: str) -> None:
    f = first(pkg, "evidence")
    record = json.loads(f.read_bytes())
    if part == "determinative":
        record["determinative"]["consequence"] = "refused"
    else:
        record["observational"]["occurred_at"] = "1970-01-01T00:00:00Z"
    f.write_bytes(json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode())


FORGED = [
    ("a member's bytes changed", "members", lambda p: first(p, "requirements").write_bytes(first(p, "requirements").read_bytes() + b"\n")),
    ("a member deleted", "members", lambda p: first(p, "verification").unlink()),
    ("a file the root does not list", "totality", lambda p: (p / "requirements" / "NOTE.md").write_text("an extra file\n")),
    ("the root's bytes changed", "identity", lambda p: (p / "release.json").write_bytes((p / "release.json").read_bytes().replace(b'"system":"', b'"system":"x'))),
    ("an evidence record's determinative part changed", "members", lambda p: edit_record(p, "determinative")),
    ("a snapshot outside the chain", "totality", lambda p: shutil.copytree(sorted((p / "snapshots").iterdir())[0], p / "snapshots" / ("0" * 64))),
]


def main(argv: list[str]) -> int:
    if len(argv) != 6 or argv[4] != "--fuel":
        print(__doc__)
        return 2
    inspect, run_cases, package, fuel = str(Path(argv[1]).resolve()), str(Path(argv[2]).resolve()), Path(argv[3]).resolve(), argv[5]
    failed, n = 0, 0

    def verify(pkg: Path) -> tuple[int, str]:
        done = subprocess.run([inspect, "--release", str(pkg)], capture_output=True, text=True)
        return done.returncode, done.stdout.strip()

    with tempfile.TemporaryDirectory() as tmp:
        pkg = copy(package, Path(tmp))
        code, out = verify(pkg)
        root = json.loads((pkg / "release.json").read_bytes())
        cases = sorted((pkg / "verification").glob("RUN_CASES_*.json"))
        planted = [x for c in sorted((pkg / "verification").glob("planted/*.json")) for x in ("--planted", str(c), str(c.with_suffix(".wasm")))]
        ran = subprocess.run([run_cases, str(pkg / "snapshots" / root["head"]), str(cases[0]), "--evidence", str(Path(tmp) / "evidence"),
                              "--fuel", fuel, *planted], capture_output=True, text=True, cwd=tmp) if code == 0 and len(cases) == 1 else None
        ok = ran is not None and ran.returncode == 0
        n += 1
        failed += not ok
        passed = [line for line in (ran.stdout if ran else out).splitlines() if "cases pass" in line]
        print(f"{'ok  ' if ok else 'FAIL'} the package verifies and runs from an empty folder: {passed[-1] if passed else out}")

    with tempfile.TemporaryDirectory() as tmp:
        pkg = copy(package, Path(tmp))
        root = json.loads((pkg / "release.json").read_bytes())
        head = json.loads((pkg / "snapshots" / root["head"] / "root.json").read_bytes())
        own = [leaf["name"] for leaf in head["leaves"] if leaf["type"] == "artifact" and leaf["name"].startswith(f"{root['system']}::")]
        traced = [i for i in own if (lambda r: r.returncode == 0 and "confirmed by" in r.stdout)(
            subprocess.run([inspect, "--release", str(pkg), "--trace", i], capture_output=True, text=True))]
        ok = bool(own) and len(traced) == len(own)
        n += 1
        failed += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {len(traced)} of {len(own)} domain artifacts trace to a confirmed ledger answer"
              + ("" if ok else f": {', '.join(sorted(set(own) - set(traced)))[:200]}"))

    for name, check, edit in [("a snapshot of the chain removed, and the root rewritten without it", "snapshots", break_chain),
                              ("a root rewritten to leave an artifact out of `changed`", "changed", lambda p, r: r["changed"].pop())]:
        with tempfile.TemporaryDirectory() as tmp:
            pkg = resign(copy(package, Path(tmp)), edit)
            code, out = verify(pkg)
            ok = code == 1 and f": {check}: " in out
            n += 1
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name} → {out.split(': ', 2)[-1][:110] if code else 'verified'}")

    for name, check, alter in FORGED + [("an evidence record's observational part changed", None, lambda p: edit_record(p, "observational"))]:
        with tempfile.TemporaryDirectory() as tmp:
            pkg = copy(package, Path(tmp))
            alter(pkg)
            code, out = verify(pkg)
            ok = code == 0 if check is None else code == 1 and f": {check}: " in out
            n += 1
            failed += not ok
            said = "verified" if code == 0 else out.split(": ", 2)[-1] if out else "no answer"
            print(f"{'ok  ' if ok else 'FAIL'} {name} → {said[:110]}")
    print(f"\n{n} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
