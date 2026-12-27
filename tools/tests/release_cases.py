"""Show that a release package verifies and runs from an empty folder, and that verification refuses
any altered member (P3).

    python3 -I tools/tests/release_cases.py <inspect> <run-cases> <package> --fuel <units> [--trust <public key file>]

The tool copies the package into a new, empty folder, verifies it with `inspect --release`, and
reruns every run case against its head, with nothing outside the copy. A planted component the run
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
| a signed platform's snapshot with no signature, or a signature altered | signatures |

A rewritten root gets a new name, its own digest, so it passes the identity check, and the case
reaches the check it plants for.

**A signed platform's package carries the operator's signatures.** `--trust` names the operator's
public key, since an empty folder holds none. The verifier and the runtime then check each signature
against it, and refuse the package under another key. Without `--trust`, those cases do not run.

**An evidence record's observational part may change (RP6).** One more copy changes a record's
time, and the verifier must still accept it.

**Every artifact of the domain traces to its ledger (P4).** The tool asks
`inspect --release <package> --trace <identity>...` for the domain's artifacts in the head, in one call.
Each must name the ledger questions behind it, each answer confirmed in the packaged decision log.

**The package attests the runtime that reran it (P6).** The attestation named by the digest of the
`run-cases` binary must be in the package. A forged copy whose attestation claims a result its
record does not hold is refused under `attestations`.

**A public copy verifies, keeps the identity, and traces without the decision logs (RP12).**
`tools/release/package_to_public_copy.py` withholds the decision logs. The verifier accepts the copy, its folder
keeps the release identity, and a trace still names each question. A copy that withholds a snapshot
file, or that leaves a withheld log in place, is refused under `withheld`.

**A later release verifies only beside the releases before it (P5).** Each copy carries them, and
two more cases alter the release before it, or leave it out. The verifier refuses both under
`predecessor`.

It prints one line per case and `<n> cases, <failed> failed`. Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile


def leaves_of(root: dict) -> list:
    """Every leaf entry a snapshot root lists: each member's parts, then the projections (D41)."""
    return [leaf for m in root.get("members", []) for p in m["parts"] for leaf in p["leaves"]] + root.get("projections", [])
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import store as snapshot_store  # noqa: E402


def beside(package: Path, into: Path) -> None:
    """Copy each release before `package` into `into`, where the verifier looks for them (P5)."""
    at = json.loads((package / "release.json").read_bytes())["predecessor"]
    while at != "none":
        shutil.copytree(package.parent / at, into / at)
        at = json.loads((package.parent / at / "release.json").read_bytes())["predecessor"]


def copy(package: Path, into: Path) -> Path:
    shutil.copytree(package, into / package.name)
    beside(package, into)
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


def false_attestation(pkg: Path, root: dict) -> None:
    """Rewrite the attestation to claim a result its run record does not hold."""
    f = sorted((pkg / "attestations").glob("*.json"))[0]
    a = json.loads(f.read_bytes())
    a["held"] = "0_of_0_pass"
    f.write_bytes(canonical(a))


def where(store: Path, identity: str) -> Path:
    """The folder of the snapshot an identity names, through the store's names index (D42), or the
    identity under the store when the index lists none."""
    try:
        return snapshot_store.where(store, identity)
    except FileNotFoundError:
        return store / identity


def break_chain(pkg: Path, root: dict) -> None:
    """Remove the snapshot the head builds on, so the chain names one the package does not hold."""
    store = pkg / "snapshots"
    baseline = json.loads((where(store, root["head"]) / "root.json").read_bytes())["provenance"]["baseline"]
    shutil.rmtree(where(store, baseline))
    index = [e for e in json.loads((store / "names.json").read_bytes()) if e["identity"] != baseline]
    (store / "names.json").write_bytes(canonical(index))


def unsigned(pkg: Path, root: dict) -> None:
    first(pkg, "snapshots/signatures").unlink()


def missigned(pkg: Path, root: dict) -> None:
    """Change one character of a signature."""
    f = first(pkg, "snapshots/signatures")
    s = json.loads(f.read_bytes())
    s["signature"] = ("1" if s["signature"][0] != "1" else "2") + s["signature"][1:]
    f.write_bytes(canonical(s))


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
    ("a snapshot outside the chain", "totality", lambda p: shutil.copytree(sorted(d for d in (p / "snapshots").iterdir() if d.is_dir() and d.name != "signatures")[0], p / "snapshots" / "outside.0")),
]


def main(argv: list[str]) -> int:
    trust = ["--trust", str(Path(argv[7]).resolve())] if len(argv) == 8 and argv[6] == "--trust" else []
    if len(argv) != (8 if trust else 6) or argv[4] != "--fuel":
        print(__doc__)
        return 2
    inspect, run_cases, package, fuel = str(Path(argv[1]).resolve()), str(Path(argv[2]).resolve()), Path(argv[3]).resolve(), argv[5]
    failed, n = 0, 0

    def verify(pkg: Path) -> tuple[int, str]:
        done = subprocess.run([inspect, "--release", str(pkg), *trust], capture_output=True, text=True)
        return done.returncode, done.stdout.strip()

    with tempfile.TemporaryDirectory() as tmp:
        pkg = copy(package, Path(tmp))
        code, out = verify(pkg)
        root = json.loads((pkg / "release.json").read_bytes())
        cases = sorted((pkg / "verification").glob("RUN_CASES_*.json"))
        planted = [x for c in sorted((pkg / "verification").glob("planted/*.json")) for x in ("--planted", str(c), str(c.with_suffix(".wasm")))]
        ran = subprocess.run([run_cases, str(where(pkg / "snapshots", root["head"])), str(cases[0]), "--evidence", str(Path(tmp) / "evidence"),
                              "--fuel", fuel, *planted, *trust], capture_output=True, text=True, cwd=tmp) if code == 0 and len(cases) == 1 else None
        ok = ran is not None and ran.returncode == 0
        n += 1
        failed += not ok
        passed = [line for line in (ran.stdout if ran else out).splitlines() if "cases pass" in line]
        print(f"{'ok  ' if ok else 'FAIL'} the package verifies and runs from an empty folder: {passed[-1] if passed else out}")

    with tempfile.TemporaryDirectory() as tmp:
        pkg = copy(package, Path(tmp))
        root = json.loads((pkg / "release.json").read_bytes())
        head = json.loads((where(pkg / "snapshots", root["head"]) / "root.json").read_bytes())
        own = [leaf["name"] for leaf in leaves_of(head) if leaf["type"] == "artifact" and leaf["name"].startswith(f"{root['system']}::")]
        done = subprocess.run([inspect, "--release", str(pkg), "--trace", *own], capture_output=True, text=True) if own else None
        blocks = done.stdout.strip().split("\n\n") if done and done.returncode == 0 else []
        traced = [i for i, b in zip(own, blocks) if b.startswith(f"{i}, ") and "confirmed by" in b]
        ok = bool(own) and len(traced) == len(own)
        n += 1
        failed += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {len(traced)} of {len(own)} domain artifacts trace to a confirmed ledger answer"
              + ("" if ok else f": {', '.join(sorted(set(own) - set(traced)))[:200]}"
                                + (f"; {(done.stdout + done.stderr).strip()[:200]}" if done and done.returncode else "")))

    for name, check, edit in [("a snapshot of the chain removed, and the root rewritten without it", "snapshots", break_chain),
                              ("a root rewritten to leave an artifact out of `changed`", "changed", lambda p, r: r["changed"].pop()),
                              ("an attestation rewritten to claim a result its record does not hold", "attestations", false_attestation),
                              *([("a snapshot's signature left out", "signatures", unsigned), ("a snapshot's signature altered", "signatures", missigned)] if trust else [])]:
        with tempfile.TemporaryDirectory() as tmp:
            pkg = resign(copy(package, Path(tmp)), edit)
            code, out = verify(pkg)
            ok = code == 1 and f": {check}: " in out
            n += 1
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name} → {out.split(': ', 2)[-1][:110] if code else 'verified'}")

    with tempfile.TemporaryDirectory() as tmp:
        digest = hashlib.sha256(Path(run_cases).read_bytes()).hexdigest()
        ok = (package / "attestations" / f"{digest}.json").is_file()
        n += 1
        failed += not ok
        print(f"{'ok  ' if ok else 'FAIL'} the package attests the runtime that reran it, {Path(run_cases).name} {digest[:12]}…")

    if trust:
        with tempfile.TemporaryDirectory() as tmp:
            other = Path(tmp) / "other.pub"
            other.write_text("58" + "66" * 31 + "\n")
            done = subprocess.run([inspect, "--release", str(package), "--trust", str(other)], capture_output=True, text=True)
            ok = done.returncode == 1 and ": signatures: " in done.stdout and "the verifier trusts" in done.stdout
            n += 1
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} a reader who trusts another operator refuses the package")

    public = Path(__file__).resolve().parent.parent / "release" / "package_to_public_copy.py"
    with tempfile.TemporaryDirectory() as tmp:
        made = subprocess.run([sys.executable, "-I", str(public), str(package), "--out", tmp], capture_output=True, text=True)
        beside(package, Path(tmp))
        pkg = Path(tmp) / package.name
        code, out = verify(pkg)
        root = json.loads((pkg / "release.json").read_bytes()) if pkg.is_dir() else {"system": ""}
        head = json.loads((where(pkg / "snapshots", root["head"]) / "root.json").read_bytes()) if code == 0 else {}
        own = [leaf["name"] for leaf in leaves_of(head) if leaf["type"] == "artifact" and leaf["name"].startswith(f"{root['system']}::")]
        traced = subprocess.run([inspect, "--release", str(pkg), "--trace", own[0]], capture_output=True, text=True) if own else None
        ok = (made.returncode == 0 and code == 0 and "public copy" in out and pkg.name == package.name
              and traced is not None and traced.returncode == 0 and "withheld" in traced.stdout)
        n += 1
        failed += not ok
        print(f"{'ok  ' if ok else 'FAIL'} a public copy withholds the decision logs, keeps the identity, and still traces: {made.stdout.strip() or made.stderr.strip()[:80]}")
        for name, alter in [("a public copy that withholds a snapshot file",
                              lambda p: (p / "withheld.json").write_bytes(canonical({"withheld": json.loads((p / "withheld.json").read_bytes())["withheld"]
                                                                                     + [sorted(x.relative_to(p).as_posix() for x in (p / "snapshots").rglob("*.json"))[0]]}))),
                             ("a public copy that leaves a withheld log in place",
                              lambda p: shutil.copyfile(package / json.loads((p / "withheld.json").read_bytes())["withheld"][0],
                                                        p / json.loads((p / "withheld.json").read_bytes())["withheld"][0]))]:
            forged = Path(tmp) / "forged" / package.name
            shutil.rmtree(forged.parent, ignore_errors=True)
            shutil.copytree(pkg, forged)
            beside(package, forged.parent)
            alter(forged)
            code, out = verify(forged)
            ok = code == 1 and ": withheld: " in out
            n += 1
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name} → {out.split(': ', 2)[-1][:110] if code else 'verified'}")

    # a later release: altering the release before it, or leaving it out, breaks verification (P5)
    before = json.loads((package / "release.json").read_bytes())["predecessor"]
    if before != "none":
        for name, alter in [("a past release altered", lambda d: first(d / before, "requirements").write_bytes(first(d / before, "requirements").read_bytes() + b"\n")),
                            ("the release before it left out", lambda d: shutil.rmtree(d / before))]:
            with tempfile.TemporaryDirectory() as tmp:
                pkg = copy(package, Path(tmp))
                alter(Path(tmp))
                code, out = verify(pkg)
                ok = code == 1 and ": predecessor: " in out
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
