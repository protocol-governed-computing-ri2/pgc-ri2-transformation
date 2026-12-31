"""Build a domain's release package (P3, `pgc-ri2-snapshot/SPECIFICATION.md` §7).

`tools/rules/checks/seal_and_run.py --package <folder>` calls it for each release that it seals and runs. The package holds one release
of one domain, in `<folder>/<release identity>/`:

| Folder | Holds |
|---|---|
| `release.json` | The package root: every member by path and digest |
| `snapshots/` | The chain of seals from the head back to the genesis, each in the folder its name gives, and `names.json`, which binds each name to its identity |
| `requirements/` | The domain's change requests up to this release's own, each with its rules and bindings, and the manifest with the owner's approvals |
| `verification/` | The cases that the rules give: those that run, and what each store then holds |
| `evidence/` | The record of each seal, each component check and the run, under the digest of its determinative part |
| `attestations/` | One attestation per runtime the cases ran on, named by the runtime's digest |

**The rules in the package give its artifacts.** The generator reads `requirements/` as it reads a dossier, so anyone can build the domain
again from the package and compare it with the head.

**The builder reads only what it is given.** It walks the chain through each root's `baseline`. It copies nothing from `data/`, no secrets
file (RP9), and no file whose name starts with a dot, such as a Finder file. Acceptance and the verifier ignore those too.

**An evidence member's digest covers only the record's determinative part (RP6).** The member's file name is that digest too, so a rebuild
from the same proposals gives the same release identity.

**Each attestation names the runtime that ran the cases, and what it found (P6).** It holds the runtime's name and the SHA-256 of its
binary, the head it ran against, the run record by its determinative digest, and the record's result, such as `19_of_19_pass`. A
runtime digest never enters the snapshot, because one snapshot runs on many runtimes.

**`changed` lists each artifact that differs from the predecessor's head (RP14).** The first release lists every artifact of its head. A
later release names its predecessor by release identity and the predecessor's head by snapshot identity. Its own chain of seals must pass
through that head, so the release builds on its predecessor and on nothing else (RP7).

The root is canonical JSON, and the release identity is the SHA-256 of its bytes. The builder writes the root last and names the folder by
it. Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import ledger  # noqa: E402
import store  # noqa: E402

FORMAT = "pgc-ri2-release-v0"
folder, where, leaf_file = store.folder, store.where, store.leaf_file


class Unpacked(Exception):
    """A release that cannot be packaged, and why."""


def leaves_of(root: dict) -> list:
    """Every leaf entry a snapshot root lists: each member's parts, then the projections (D41)."""
    return [leaf for m in root.get("members", []) for p in m["parts"] for leaf in p["leaves"]] + root.get("projections", [])


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def root_of(snapshot: Path) -> dict:
    return json.loads((snapshot / "root.json").read_bytes())


def artifacts(root: dict) -> dict:
    return {leaf["name"]: leaf["digest"] for leaf in leaves_of(root) if leaf["type"] == "artifact"}


def chain_of(snapshots: Path, head: str) -> list[str]:
    """The seals from the head back to the genesis."""
    chain, at = [], head
    while at != "none":
        try:
            held = where(snapshots, at)
        except FileNotFoundError:
            raise Unpacked(f"the chain names snapshot {at}, and {snapshots} does not hold it") from None
        chain.append(at)
        at = root_of(held)["provenance"]["baseline"]
    return chain


def add_snapshots(pkg: Path, snapshots: Path, chain: list[str]) -> None:
    index = []
    for s in chain:
        seal = where(snapshots, s)
        root = root_of(seal)
        shutil.copytree(seal, pkg / "snapshots" / folder(root["name"]), ignore=shutil.ignore_patterns(".*"))
        index.append({"identity": s, "name": root["name"]})
        # a signed platform's snapshot travels with the operator's signature over its identity
        signature = snapshots / "signatures" / f"{s}.json"
        if signature.is_file():
            (pkg / "snapshots" / "signatures").mkdir(exist_ok=True)
            shutil.copyfile(signature, pkg / "snapshots" / "signatures" / signature.name)
        # each artifact and component once, kept by the release that first sealed it (D43)
        for leaf in leaves_of(root):
            if leaf["type"] == "projection":
                continue
            held = leaf_file(seal, leaf)
            if held is None:
                raise Unpacked(f"{root['name']} lists {leaf['name']}, and no release down its chain keeps it")
            copy_to = pkg / "snapshots" / held.relative_to(snapshots)
            if not copy_to.exists():
                copy_to.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(held, copy_to)
    (pkg / "snapshots" / "names.json").write_bytes(canonical(sorted(index, key=lambda e: e["name"])))


def add_requirements(pkg: Path, dossier: Path, system: str, release: int) -> None:
    """The change requests up to the release's own, and the manifest cut at it."""
    manifest = dossier / f"MANIFEST_{system.upper()}.yaml"
    changes = ledger.read_yaml(manifest.read_text())["changes"]
    if release >= len(changes) or not all("approval" in c for c in changes[: release + 1]):
        raise Unpacked(f"{manifest.name} holds no approval of each change up to {release}")
    out = pkg / "requirements"
    out.mkdir()
    (out / manifest.name).write_text(re.split(rf"^  - cr: {release + 1}$", manifest.read_text(), flags=re.M)[0])
    for c in changes[: release + 1]:
        at = (dossier / c["request"]).parent
        shutil.copytree(at, out / at.relative_to(dossier), ignore=shutil.ignore_patterns(".*"))


def package(dossier: Path, cases: Path, head: str, snapshots: Path, records: list[Path], predecessor: Path | None, runtime: Path, out: Path) -> Path:
    """Write the package of the release whose binding seal is `head`, and give its folder. `cases` is the folder of the cases that the
    rules gave, `records` the evidence of the seals, the checks and the run, and `predecessor` the package before it."""
    chain = chain_of(snapshots, head)
    head_root = root_of(where(snapshots, head))
    name = head_root["name"].rsplit(":", 1)[0]
    system, release = re.fullmatch(r"(\w+)\.(\d+)@.+", name).groups()
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        pkg = Path(tmp) / "package"
        add_snapshots(pkg, snapshots, chain)
        add_requirements(pkg, dossier, system, int(release))
        (pkg / "verification").mkdir()
        for kind in ("RUN", "STORE"):
            shutil.copyfile(cases / f"{kind}_CASES_{system.upper()}.json", pkg / "verification" / f"{kind}_CASES_{system.upper()}.json")
        (pkg / "evidence").mkdir()
        runs = []
        for f in records:
            data = f.read_bytes()
            det = json.loads(data)["determinative"]
            named = hashlib.sha256(canonical(det)).hexdigest()
            (pkg / "evidence" / f"{named}.json").write_bytes(data)
            if det.get("record_type") == "run_cases" and det.get("input_ref") == head:
                runs.append((named, det["resulting_state"]))
        if len(runs) != 1:
            raise Unpacked(f"the records hold {len(runs)} run records against the head, and an attestation needs one")
        digest = hashlib.sha256(runtime.read_bytes()).hexdigest()
        (pkg / "attestations").mkdir()
        (pkg / "attestations" / f"{digest}.json").write_bytes(canonical(
            {"runtime": {"name": runtime.name, "digest": digest}, "head": head, "record": runs[0][0], "held": runs[0][1]}))

        members = []
        for f in sorted(p for p in pkg.rglob("*") if p.is_file()):
            path, data = f.relative_to(pkg).as_posix(), f.read_bytes()
            members.append({"path": path, "digest": f.stem if path.startswith("evidence/") else hashlib.sha256(data).hexdigest()})
        now = artifacts(head_root)
        root = {"format": FORMAT, "system": system, "name": name, "predecessor": "none", "head": head, "members": members, "changed": sorted(now)}
        if predecessor:
            # a later release builds on its predecessor's head, which its own chain holds (RP7)
            before = json.loads((predecessor / "release.json").read_bytes())
            if before["system"] != system:
                raise Unpacked(f"the predecessor {predecessor.name} releases {before['system']}, and this release {system}")
            if before["head"] not in chain[1:]:
                raise Unpacked(f"the chain from {head} does not pass through the predecessor's head {before['head']}")
            then = artifacts(root_of(where(snapshots, before["head"])))
            root |= {"predecessor": predecessor.name, "predecessor_head": before["head"],
                     "changed": sorted(n for n in {*now, *then} if now.get(n) != then.get(n))}
        (pkg / "release.json").write_bytes(canonical(root))
        final = out / hashlib.sha256(canonical(root)).hexdigest()
        if final.exists():
            shutil.rmtree(final)
        pkg.rename(final)
    return final
