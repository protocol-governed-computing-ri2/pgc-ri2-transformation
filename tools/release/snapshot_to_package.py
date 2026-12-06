"""Build a domain's release package (P3, `reference/RELEASE_PACKAGE.md`).

    python3 -I tools/release/snapshot_to_package.py <domain folder> --head <snapshot> --snapshots <dir>
        --evidence <dir> --records <record>... --template <domain ledger template>
        --predecessor <release folder | none> --runtime <run-cases binary> --out <dir>
        [--planted <planted.json> <planted.wasm>]...

The package holds one release of one domain. It writes `<out>/<release identity>/`:

| Folder | Holds |
|---|---|
| `release.json` | The package root: every member by path and digest |
| `snapshots/` | The chain of seals from `--head` back to the genesis, each in the folder its name gives, and `names.json`, which binds each name to its identity |
| `requirements/` | The domain's `dossier/` files as they stood at the release's change request, and the ledger template they answer |
| `verification/` | The domain's run cases, its derivation record, and in `planted/` each planted module the run cases need |
| `views/` | A reading view of each artifact the domain's three proposals list |
| `evidence/` | Each record `--records` names, under the digest of its determinative part |
| `attestations/` | One attestation per runtime the run cases ran on, named by the runtime's digest |

**The requirements stand at the release's change request `n`,** which the derivation record names
through its ledger. The package holds each `CR_<k>_` file with `k` up to `n`, every other dossier
file byte for byte, and the decision log as it stood at `n`: the log only grows, so it ends with
its last entry of change request `n` or before.

**The builder reads only what it is given.** It walks the chain through each root's `baseline`.
Each `--records` entry names a record file in `--evidence` by its digest, as construction and the
checks print it. Every other file follows from the domain's name, as in `tools/build.py`. It
copies nothing from `state/`, no secrets file (RP9), and no file whose name starts with a dot, such
as a Finder file. Acceptance and the verifier ignore those too.

**A run case that plants a defective module needs that module.** Each `--planted` pair, as the
build hands it to `run-cases`, lands in `verification/planted/`: the case file and the module, named
after it with `.wasm`. So every run case reruns from the package alone.

**An evidence member's digest covers only the record's determinative part (RP6).** The member's file
name is that digest too, so a rebuild from the same proposals gives the same release identity.

**Each attestation names the runtime that ran the run cases, and what it found (P6).** It holds
the runtime's name and the SHA-256 of its binary, the head it ran against, the run record by its
determinative digest, and the record's result, such as `19_of_19_pass`. A runtime digest never
enters the snapshot, because one snapshot runs on many runtimes.

**`changed` lists each artifact that differs from the predecessor's head (RP14).** The first
release, `--predecessor none`, lists every artifact of its head. A later release names its
predecessor by release identity and the predecessor's head by snapshot identity. Its own chain of
seals must pass through that head, so the release builds on its predecessor and on nothing else
(RP7).

The root is canonical JSON, and the release identity is the SHA-256 of its bytes. The builder writes
the root last and names the folder by it. It prints `release <identity>`. Uses only the Python
standard library.
"""

from __future__ import annotations

import hashlib
import io
import json
import re
import shutil
import sys
import tempfile


def leaves_of(root: dict) -> list:
    """Every leaf entry a snapshot root lists: each member's parts, then the projections (D41)."""
    return [leaf for m in root.get("members", []) for p in m["parts"] for leaf in p["leaves"]] + root.get("projections", [])
from contextlib import redirect_stdout
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "lib")]
import ledger  # noqa: E402
import draw_reading_views  # noqa: E402

FORMAT = "pgc-ri2-release-v0"
FLAGS = ("--head", "--snapshots", "--evidence", "--records", "--template", "--predecessor", "--runtime", "--out")


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def refuse(why: str) -> int:
    print(f"refused: {why}")
    return 1


def folder(name: str) -> Path:
    """The folder a seal's name gives, relative to its store (D42): `<platform>.<n>/genesis/<part>`, or
    `<platform>.<n>/<domain>.<m>/<part>`."""
    release, part = name.rsplit(":", 1)
    own, _, platform = release.partition("@")
    return Path(platform, own, part) if platform else Path(own, "genesis", part)


def where(store: Path, identity: str) -> Path:
    """The folder of the snapshot an identity names, through the store's names index."""
    for e in json.loads((store / "names.json").read_bytes()):
        if e["identity"] == identity:
            return store / folder(e["name"])
    raise FileNotFoundError(f"{store / 'names.json'} names no snapshot {identity}")


def leaf_rel(leaf: dict) -> Path:
    """Where a leaf sits: a projection in its seal's folder, an artifact or a component in a release
    folder (D43)."""
    if leaf["type"] == "projection":
        return Path("projections", f"{leaf['name']}.json")
    ns, nm = leaf["name"].split("::")
    if leaf["type"] == "component":
        return Path("components", ns, f"{nm}.wasm")
    return Path("artifacts", ns, leaf["kind"].upper(), f"{nm}.json")


def holders(seal: Path) -> list[Path]:
    """The release folders that may hold a seal's artifacts and components, nearest first: its own,
    then each one down its baseline chain (D43)."""
    out, at, store = [], seal, seal.parents[2]
    while True:
        if at.parent not in out:
            out.append(at.parent)
        base = json.loads((at / "root.json").read_bytes())["provenance"]["baseline"]
        if base == "none":
            return out
        try:
            at = where(store, base)
        except Exception:
            return out
        if not (at / "root.json").is_file():
            return out


def leaf_file(seal: Path, leaf: dict) -> Path | None:
    """The file that holds a listed leaf's bytes, found as acceptance finds it (D43)."""
    rel = leaf_rel(leaf)
    if leaf["type"] == "projection":
        return seal / rel
    for h in holders(seal):
        f = h / rel
        if f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() == leaf["digest"]:
            return f
    return None

def root_of(snapshot: Path) -> dict:
    return json.loads((snapshot / "root.json").read_bytes())


def artifacts(root: dict) -> dict:
    return {leaf["name"]: leaf["digest"] for leaf in leaves_of(root) if leaf["type"] == "artifact"}


def args_of(argv: list[str]) -> dict | None:
    if len(argv) < 2 or argv[1].startswith("--"):
        return None
    out: dict = {"domain": Path(argv[1]), "--records": [], "--planted": []}
    i = 2
    while i < len(argv):
        flag = argv[i]
        if flag == "--planted":
            if i + 2 >= len(argv):
                return None
            out["--planted"].append((Path(argv[i + 1]), Path(argv[i + 2])))
            i += 3
            continue
        if flag not in FLAGS:
            return None
        if flag == "--records":
            i += 1
            while i < len(argv) and not argv[i].startswith("--"):
                out["--records"].append(argv[i])
                i += 1
            continue
        if i + 1 >= len(argv):
            return None
        out[flag] = argv[i + 1]
        i += 2
    return out if all(f in out for f in FLAGS) else None


def main(argv: list[str]) -> int:
    a = args_of(argv)
    if a is None:
        print(__doc__)
        return 2
    domain, snapshots, evidence = a["domain"].resolve(), Path(a["--snapshots"]), Path(a["--evidence"])
    name = domain.name.upper()
    derivation = domain / "verification" / f"DERIVATION_{name}.json"
    if not derivation.is_file():
        return refuse(f"{domain.name} holds no derivation record, {derivation.name}; build the domain first")
    system = json.loads(derivation.read_text())["domain"]

    # the chain of seals, from the head back to the genesis
    chain, at = [], a["--head"]
    while at != "none":
        try:
            held = where(snapshots, at)
        except FileNotFoundError:
            return refuse(f"the chain names snapshot {at}, and {snapshots} does not hold it")
        chain.append(at)
        at = root_of(held)["provenance"]["baseline"]

    Path(a["--out"]).mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a["--out"]) as tmp:
        pkg = Path(tmp) / "package"
        index = []
        for s in chain:
            seal = where(snapshots, s)
            root = root_of(seal)
            seal_name = root["name"]
            shutil.copytree(seal, pkg / "snapshots" / folder(seal_name), ignore=shutil.ignore_patterns(".*"))
            index.append({"identity": s, "name": seal_name})
            # each artifact and component once, in the release folder that stores it (D43)
            for leaf in leaves_of(root):
                if leaf["type"] == "projection":
                    continue
                held = leaf_file(seal, leaf)
                if held is None:
                    return refuse(f"{seal_name} lists {leaf['name']}, and no release folder down its chain holds it")
                copy_to = pkg / "snapshots" / held.relative_to(snapshots)
                if not copy_to.exists():
                    copy_to.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(held, copy_to)
        (pkg / "snapshots" / "names.json").write_bytes(canonical(sorted(index, key=lambda e: e["name"])))
        # the requirements as they stood at the release's change request: each change request up to
        # it, and the decision log as it stood then
        n = int(re.match(r"CR_(\d+)_", json.loads(derivation.read_text())["ledger"]["file"]).group(1))
        for f in sorted((domain / "dossier").rglob("*")):
            later = re.match(r"CR_(\d+)_", f.name)
            if not f.is_file() or f.name.startswith(".") or (later and int(later.group(1)) > n):
                continue
            (pkg / "requirements" / f.relative_to(domain / "dossier")).parent.mkdir(parents=True, exist_ok=True)
            if f.name == f"DOMAIN_DECISIONS_{name}.md":
                (pkg / "requirements" / f.name).write_text(ledger.decisions_at(f, n))
            else:
                shutil.copyfile(f, pkg / "requirements" / f.relative_to(domain / "dossier"))
        shutil.copyfile(a["--template"], pkg / "requirements" / Path(a["--template"]).name)
        (pkg / "verification").mkdir()
        for f in (f"RUN_CASES_{name}.json", f"DERIVATION_{name}.json"):
            shutil.copyfile(domain / "verification" / f, pkg / "verification" / f)
        for case, module in a["--planted"]:
            (pkg / "verification" / "planted").mkdir(exist_ok=True)
            shutil.copyfile(case, pkg / "verification" / "planted" / case.name)
            shutil.copyfile(module, pkg / "verification" / "planted" / f"{case.stem}.wasm")
        proposals = [domain / "construction_proposals" / f"{name}_{k}.yaml" for k in ("POLICY", "BEHAVIOR", "BINDING")]
        with redirect_stdout(io.StringIO()):
            if draw_reading_views.main(["draw_reading_views.py", str(pkg / "views"), *map(str, proposals)]) != 0:
                return refuse("the reading views could not be written")
        (pkg / "evidence").mkdir()
        runs = []
        for r in a["--records"]:
            f = evidence / f"{r}.json"
            if not f.is_file():
                return refuse(f"{evidence} holds no record {r}")
            data = f.read_bytes()
            det = json.loads(data)["determinative"]
            named = hashlib.sha256(canonical(det)).hexdigest()
            (pkg / "evidence" / f"{named}.json").write_bytes(data)
            if det.get("record_type") == "run_cases" and det.get("input_ref") == a["--head"]:
                runs.append((named, det["resulting_state"]))
        if len(runs) != 1:
            return refuse(f"the records hold {len(runs)} run records against the head, and an attestation needs one")
        runtime = Path(a["--runtime"])
        digest = hashlib.sha256(runtime.read_bytes()).hexdigest()
        (pkg / "attestations").mkdir()
        (pkg / "attestations" / f"{digest}.json").write_bytes(canonical(
            {"runtime": {"name": runtime.name, "digest": digest}, "head": a["--head"], "record": runs[0][0], "held": runs[0][1]}))

        members = []
        for f in sorted(p for p in pkg.rglob("*") if p.is_file()):
            path = f.relative_to(pkg).as_posix()
            data = f.read_bytes()
            d = (hashlib.sha256(canonical(json.loads(data)["determinative"])).hexdigest() if path.startswith("evidence/")
                 else hashlib.sha256(data).hexdigest())
            members.append({"path": path, "digest": d})

        head_root = root_of(where(snapshots, a["--head"]))
        head = artifacts(head_root)
        named = {"format": FORMAT, "system": system, "name": head_root["name"].rsplit(":", 1)[0], "predecessor": "none",
                 "head": a["--head"], "members": members}
        if a["--predecessor"] == "none":
            named["changed"] = sorted(head)
        else:
            # a later release builds on its predecessor's head, which its own chain holds (RP7)
            prev = Path(a["--predecessor"])
            prev_root = json.loads((prev / "release.json").read_bytes())
            if prev_root["system"] != system:
                return refuse(f"the predecessor {prev.name} releases {prev_root['system']}, and this release {system}")
            if prev_root["head"] not in chain or prev_root["head"] == a["--head"]:
                return refuse(f"the chain from {a['--head']} does not pass through the predecessor's head {prev_root['head']}")
            before = artifacts(root_of(where(snapshots, prev_root["head"])))
            named |= {"predecessor": prev.name, "predecessor_head": prev_root["head"],
                      "changed": sorted(n for n in set(head) | set(before) if head.get(n) != before.get(n))}
        changed = named["changed"]
        root = canonical(named)
        (pkg / "release.json").write_bytes(root)
        identity = hashlib.sha256(root).hexdigest()
        final = Path(a["--out"]) / identity
        if final.exists():
            shutil.rmtree(final)
        pkg.rename(final)
    print(f"release {identity}")
    print(f"{len(members)} members, {len(chain)} snapshots, {len(changed)} changed artifacts")
    return 0


if __name__ == "__main__":
    sys.exit(ledger.guarded("tools/release/snapshot_to_package.py", main, sys.argv))
