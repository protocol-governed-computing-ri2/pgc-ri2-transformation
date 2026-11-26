"""Build a domain's release package (P3, `doc/RELEASE_PACKAGE.md`).

    python3 -I tools/release/package.py <domain folder> --head <snapshot> --snapshots <dir>
        --evidence <dir> --records <record>... --template <domain ledger template>
        --predecessor <release folder | none> --out <dir> [--planted <planted.json> <planted.wasm>]...

The package holds one release of one domain. It writes `<out>/<release identity>/`:

| Folder | Holds |
|---|---|
| `release.json` | The package root: every member by path and digest |
| `snapshots/` | The chain of seals from `--head` back to the genesis, one folder per identity |
| `requirements/` | The domain's `dossier/` files, byte for byte, and the ledger template they answer |
| `verification/` | The domain's run cases, its derivation record, and in `planted/` each planted module the run cases need |
| `views/` | A reading view of each artifact the domain's three proposals list |
| `evidence/` | Each record `--records` names, under the digest of its determinative part |

**The builder reads only what it is given.** It walks the chain through each root's `baseline`.
Each `--records` entry names a record file in `--evidence` by its digest, as construction and the
checks print it. Every other file follows from the domain's name, as in `tools/build/build.py`. It
copies nothing from `state/`, no secrets file (RP9), and no file whose name starts with a dot, such
as a Finder file. Acceptance and the verifier ignore those too.

**A run case that plants a defective module needs that module.** Each `--planted` pair, as the
build hands it to `run-cases`, lands in `verification/planted/`: the case file and the module, named
after it with `.wasm`. So every run case reruns from the package alone.

**An evidence member's digest covers only the record's determinative part (RP6).** The member's file
name is that digest too, so a rebuild from the same proposals gives the same release identity.

**`changed` lists each artifact that differs from the predecessor's head (RP14).** The first
release, `--predecessor none`, lists every artifact of its head.

The root is canonical JSON, and the release identity is the SHA-256 of its bytes. The builder writes
the root last and names the folder by it. It prints `release <identity>`. Uses only the Python
standard library.
"""

from __future__ import annotations

import hashlib
import io
import json
import shutil
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "checker")]
import ledger  # noqa: E402
import reading_views  # noqa: E402

FORMAT = "pgc-ri2-release-v0"
FLAGS = ("--head", "--snapshots", "--evidence", "--records", "--template", "--predecessor", "--out")


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def refuse(why: str) -> int:
    print(f"refused: {why}")
    return 1


def root_of(snapshot: Path) -> dict:
    return json.loads((snapshot / "root.json").read_bytes())


def artifacts(root: dict) -> dict:
    return {leaf["name"]: leaf["digest"] for leaf in root["leaves"] if leaf["type"] == "artifact"}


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
        if not (snapshots / at / "root.json").is_file():
            return refuse(f"the chain names snapshot {at}, and {snapshots} does not hold it")
        chain.append(at)
        at = root_of(snapshots / at)["provenance"]["baseline"]

    Path(a["--out"]).mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a["--out"]) as tmp:
        pkg = Path(tmp) / "package"
        for s in chain:
            shutil.copytree(snapshots / s, pkg / "snapshots" / s, ignore=shutil.ignore_patterns(".*"))
        for f in sorted((domain / "dossier").rglob("*")):
            if f.is_file() and not f.name.startswith("."):
                (pkg / "requirements" / f.relative_to(domain / "dossier")).parent.mkdir(parents=True, exist_ok=True)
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
            if reading_views.main(["reading_views.py", str(pkg / "views"), *map(str, proposals)]) != 0:
                return refuse("the reading views could not be written")
        (pkg / "evidence").mkdir()
        for r in a["--records"]:
            f = evidence / f"{r}.json"
            if not f.is_file():
                return refuse(f"{evidence} holds no record {r}")
            data = f.read_bytes()
            (pkg / "evidence" / f"{hashlib.sha256(canonical(json.loads(data)['determinative'])).hexdigest()}.json").write_bytes(data)

        members = []
        for f in sorted(p for p in pkg.rglob("*") if p.is_file()):
            path = f.relative_to(pkg).as_posix()
            data = f.read_bytes()
            d = (hashlib.sha256(canonical(json.loads(data)["determinative"])).hexdigest() if path.startswith("evidence/")
                 else hashlib.sha256(data).hexdigest())
            members.append({"path": path, "digest": d})

        head = artifacts(root_of(snapshots / a["--head"]))
        if a["--predecessor"] == "none":
            changed, predecessor = sorted(head), "none"
        else:
            prev = Path(a["--predecessor"])
            prev_root = json.loads((prev / "release.json").read_bytes())
            before = artifacts(root_of(prev / "snapshots" / prev_root["head"]))
            changed = sorted(n for n in set(head) | set(before) if head.get(n) != before.get(n))
            predecessor = prev.name

        root = canonical({"format": FORMAT, "system": system, "predecessor": predecessor, "head": a["--head"],
                          "members": members, "changed": changed})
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
    sys.exit(ledger.guarded("tools/release/package.py", main, sys.argv))
