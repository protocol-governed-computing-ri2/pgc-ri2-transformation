"""Show that a release package verifies and runs from an empty folder, that its rules give its artifacts, and that verification refuses
any altered member (P3).

    python3 -I tools/tests/release_cases.py <inspect> <run-cases> <package> --fuel <units> --trust <public key file> --ri2 <RI-2 workspace>

The tool copies the package into a new, empty folder, verifies it with `inspect --release`, and reruns every case against its head, with
nothing outside the copy. Then it forges copies, one alteration each, and expects the verifier to refuse each one under the check it names:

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
| a snapshot with no signature, or a signature altered | signatures |
| a rule changed, and the root rewritten with it | trace |

A rewritten root gets a new name, its own digest, so it passes the identity check, and the case reaches the check it plants for.

**The package carries the operator's signatures.** `--trust` names the operator's public key, since an empty folder holds none. The
verifier and the runtime check each signature against it, and refuse the package under another key.

**An evidence record's observational part may change (RP6).** One more copy changes a record's time, and the verifier must still accept it.

**Every artifact of the domain traces to its rules (P4).** The tool asks
`inspect --release <package> --trace --owner <public key file> <identity>...` for the domain's artifacts in the head, in one call. The packaged change requests
must hold each rule that an artifact names, at its address and with its digest, and the key that the owner appointed must have signed the approval.

**The rules in the package give its artifacts.** The generator reads the package's change requests, and must give every artifact of the
head and every case in the package. Only what realizes a component stands apart: its build and its check give that, and the trace ties it
to its rules.

**The package attests the runtime that reran it (P6).** The attestation named by the digest of the `run-cases` binary must be in the
package. A forged copy whose attestation claims a result its record does not hold is refused under `attestations`.

**A later release verifies only beside the releases before it (P5).** Each copy carries them, and two more cases alter the release before
it, or leave it out. The verifier refuses both under `predecessor`.

It prints one line per case and `<n> cases, <failed> failed`. Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(TOOLS / "lib"), str(TOOLS / "release"), str(TOOLS / "lanes")]
sys.dont_write_bytecode = True
import check_lanes  # noqa: E402
import store as snapshot_store  # noqa: E402
from snapshot_to_package import artifacts, canonical  # noqa: E402

where = snapshot_store.where


def root_of(pkg: Path) -> dict:
    return json.loads((pkg / "release.json").read_bytes())


def head_of(pkg: Path) -> Path:
    return where(pkg / "snapshots", root_of(pkg)["head"])


def beside(package: Path, into: Path) -> None:
    """Copy each release before `package` into `into`, where the verifier looks for them (P5)."""
    at = root_of(package)["predecessor"]
    while at != "none":
        shutil.copytree(package.parent / at, into / at)
        at = root_of(package.parent / at)["predecessor"]


def copy(package: Path, into: Path) -> Path:
    shutil.copytree(package, into / package.name)
    beside(package, into)
    return into / package.name


def first(pkg: Path, folder: str, like: str = "*") -> Path:
    return sorted(p for p in (pkg / folder).rglob(like) if p.is_file())[0]


def own(pkg: Path) -> dict:
    """The domain's artifacts in the head, by identity, each as construction sealed it."""
    head, system = head_of(pkg), root_of(pkg)["system"]
    names = [n for n in artifacts(json.loads((head / "root.json").read_bytes())) if n.startswith(f"{system}::")]
    leaves = {leaf["name"]: leaf for m in json.loads((head / "root.json").read_bytes())["members"] for p in m["parts"] for leaf in p["leaves"]
              if leaf["type"] == "artifact"}
    return {n: json.loads(snapshot_store.leaf_file(head, leaves[n]).read_bytes()) for n in names}


def resign(pkg: Path, edit) -> Path:
    """Rewrite the root with `edit`, list every file again, and rename the folder after the new root."""
    root = root_of(pkg)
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
    f = first(pkg, "attestations")
    a = json.loads(f.read_bytes())
    a["held"] = "0_of_0_pass"
    f.write_bytes(canonical(a))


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
    f.write_bytes(canonical(record))


def another_approver(pkg: Path, root: dict) -> None:
    """Name another public key as the one that approves."""
    f = first(pkg, "requirements", "MANIFEST_*.yaml")
    f.write_text(re.sub(r"^key: .*$", "key: 58" + "66" * 31, f.read_text(), flags=re.M))


def another_word(pkg: Path, root: dict) -> None:
    """Change what one rule says people see, in every child."""
    for f in (pkg / "requirements").rglob("CR_*.md"):
        text = f.read_text()
        f.write_text(text.replace('    words: "', '    words: "Hello. '))


FORGED = [
    ("a member's bytes changed", "members", lambda p: first(p, "requirements").write_bytes(first(p, "requirements").read_bytes() + b"\n")),
    ("a member deleted", "members", lambda p: first(p, "verification").unlink()),
    ("a file the root does not list", "totality", lambda p: (p / "requirements" / "NOTE.md").write_text("an extra file\n")),
    ("the root's bytes changed", "identity", lambda p: (p / "release.json").write_bytes((p / "release.json").read_bytes().replace(b'"system":"', b'"system":"x'))),
    ("an evidence record's determinative part changed", "members", lambda p: edit_record(p, "determinative")),
    ("a snapshot outside the chain", "totality", lambda p: shutil.copytree(sorted(d for d in (p / "snapshots").iterdir() if d.is_dir() and d.name != "signatures")[0], p / "snapshots" / "outside.0")),
]
REWRITTEN = [
    ("a snapshot of the chain removed, and the root rewritten without it", "snapshots", break_chain),
    ("a root rewritten to leave an artifact out of `changed`", "changed", lambda p, r: r["changed"].pop()),
    ("an attestation rewritten to claim a result its record does not hold", "attestations", false_attestation),
    ("a snapshot's signature left out", "signatures", unsigned),
    ("a snapshot's signature altered", "signatures", missigned),
]


def built_again(pkg: Path, ri2: Path, into: Path) -> tuple[bool, str]:
    """Whether the generator gives, from the package's change requests alone, the artifacts of the head and the cases in the package."""
    root = root_of(pkg)
    release = root["name"].split("@")[0].rsplit(".", 1)[1]
    done = subprocess.run([sys.executable, "-I", str(TOOLS / "rules/generate.py"), "build", str(pkg / f"requirements/change_requests/cr_{release}"),
                           "--ri2", str(ri2), "--into", str(into)], capture_output=True, text=True)
    if done.returncode:
        return False, (done.stdout + done.stderr).strip()[:300]
    made = {}
    for f in (into / "registry").rglob("*.yaml"):
        a = check_lanes.read_block(f.read_text().split("\n", 1)[1])  # below the line that says which rules it came from
        made[a["envelope"]["identity"]] = a
    sealed = {n: a for n, a in own(pkg).items() if a["envelope"]["kind"] != "domain_realization_binding"}
    odd = sorted(n for n in {*made, *sealed} if made.get(n) != sealed.get(n))
    odd += [f.name for f in sorted((pkg / "verification").iterdir()) if f.read_bytes() != (into / "verification" / f.name).read_bytes()]
    return not odd, f"{len(sealed)} artifacts and {len(list((pkg / 'verification').iterdir()))} files of cases" + (f", and these differ: {', '.join(odd)[:300]}" if odd else "")


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("inspect", "run_cases", "package"):
        p.add_argument(name, type=lambda x: Path(x).resolve())
    p.add_argument("--fuel", required=True)
    for name in ("--trust", "--ri2"):
        p.add_argument(name, required=True, type=lambda x: Path(x).resolve())
    a = p.parse_args(argv[1:])
    owner = a.ri2 / "pgc-ri2-platforms/OWNER.pub"
    package, inspect, trust = a.package, str(a.inspect), ["--trust", str(a.trust)]
    results = []

    def tell(ok: bool, said: str) -> None:
        results.append(ok)
        print(f"{'ok  ' if ok else 'FAIL'} {said}")

    def verify(pkg: Path, trusted=trust) -> tuple[int, str]:
        done = subprocess.run([inspect, "--release", str(pkg), *trusted], capture_output=True, text=True)
        return done.returncode, done.stdout.strip()

    def trace(pkg: Path, names: list[str]) -> tuple[int, str]:
        done = subprocess.run([inspect, "--release", str(pkg), "--trace", "--owner", str(owner), *names], capture_output=True, text=True)
        return done.returncode, (done.stdout + done.stderr).strip()

    def refused(name: str, check: str, alter, rewrite=False) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pkg = copy(package, Path(tmp))
            if rewrite:
                pkg = resign(pkg, alter)
            else:
                alter(pkg)
            code, out = verify(pkg)
            tell(code == 1 and f": {check}: " in out, f"{name} → {out.split(': ', 2)[-1][:110] if code else 'verified'}")

    with tempfile.TemporaryDirectory() as tmp:
        pkg = copy(package, Path(tmp))
        code, out = verify(pkg)
        said = out
        if code == 0:
            ran = subprocess.run([a.run_cases, head_of(pkg), first(pkg, "verification", "RUN_CASES_*.json"), "--evidence", Path(tmp) / "evidence", "--fuel", a.fuel, *trust],
                                 capture_output=True, text=True, cwd=tmp)
            code, said = ran.returncode, next((line for line in ran.stdout.splitlines() if "cases pass" in line), ran.stdout[-200:])
        tell(code == 0, f"the package verifies and runs from an empty folder: {said}")

        names = sorted(own(pkg))
        code, out = trace(pkg, names)
        traced = {b.split(", of kind ", 1)[0] for b in out.split("\n\n") if ", approved by " in b} if code == 0 else set()
        tell(bool(names) and traced == set(names), f"{len(traced)} of {len(names)} artifacts of the domain trace to rules that their owner approved" + ("" if code == 0 else f": {out[:300]}"))
        same, said = built_again(pkg, a.ri2, Path(tmp) / "again")
        tell(same, f"the rules in the package give what the package holds: {said}")

    with tempfile.TemporaryDirectory() as tmp:
        pkg = resign(copy(package, Path(tmp)), another_word)
        names = sorted(n for n, x in own(pkg).items() if x["envelope"]["kind"] == "atomic_workflow")
        (verified, _), (code, out) = verify(pkg), trace(pkg, names)
        tell(verified == 0 and code == 1 and "no change request in the package holds the rule RRSP" in out,
             f"a rule changed, and the root rewritten with it → {out.split(': ', 2)[-1][:150] if code else 'traced'}")

    with tempfile.TemporaryDirectory() as tmp:
        pkg = resign(copy(package, Path(tmp)), another_approver)
        code, out = trace(pkg, sorted(own(pkg)))
        tell(code == 1 and "the owner did not appoint the key" in out, f"a manifest that names another key, and the root rewritten with it → {out.split(': ', 2)[-1][:150] if code else 'traced'}")

    for case in REWRITTEN:
        refused(*case, rewrite=True)
    digest = hashlib.sha256(a.run_cases.read_bytes()).hexdigest()
    tell((package / "attestations" / f"{digest}.json").is_file(), f"the package attests the runtime that reran it, {a.run_cases.name} {digest[:12]}…")
    with tempfile.TemporaryDirectory() as tmp:
        other = Path(tmp) / "other.pub"
        other.write_text("58" + "66" * 31 + "\n")
        code, out = verify(package, ["--trust", str(other)])
        tell(code == 1 and ": signatures: " in out and "the verifier trusts" in out, "a reader who trusts another operator refuses the package")

    # a later release: altering the release before it, or leaving it out, breaks verification (P5)
    before = root_of(package)["predecessor"]
    if before != "none":
        def altered(p):
            f = first(p.parent / before, "requirements")
            f.write_bytes(f.read_bytes() + b"\n")
        refused("a past release altered", "predecessor", altered)
        refused("the release before it left out", "predecessor", lambda p: shutil.rmtree(p.parent / before))
    for case in FORGED:
        refused(*case)
    with tempfile.TemporaryDirectory() as tmp:
        pkg = copy(package, Path(tmp))
        edit_record(pkg, "observational")
        tell(verify(pkg)[0] == 0, "an evidence record's observational part changed → verified")
    print(f"\n{len(results)} cases, {results.count(False)} failed")
    return 1 if False in results else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
