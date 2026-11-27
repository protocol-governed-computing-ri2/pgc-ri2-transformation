"""Test acceptance against the claimed profile on forged snapshots.

Run: python3 -I tools/tests/acceptance_cases.py <construct> <genesis-proposal> <cases.json> --modules <dir>

The tool seals the genesis into a temporary folder. It then forges snapshots from it, one per case
in the platform's case file: it changes or removes a leaf and recomputes every digest, the store
index and the root, so identity, integrity and totality all hold. Only the checks against the
claimed profile can refuse such a snapshot. A case's `forge` is one step:

| `do` | Fields | Does |
|---|---|---|
| `drop_projection` | `name` | Removes the projection and its leaf |
| `insert` | `leaf`, `at`, `index`, `value` | Inserts `value` into the list at `at` |
| `append` | `leaf`, `at`, `value` | Appends `value` to the list at `at` |
| `remove` | `leaf`, `at`, `key` | Removes `key` from the mapping at `at` |

`at` is a path of keys. A mapping in the path picks the list item whose fields match it. Each case
names the text acceptance must print. The tool exits 1 when any case fails.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path



def canonical(value) -> bytes:
    """The canonical form for the plain data a snapshot holds: sorted keys, no spaces, UTF-8. It
    matches RFC 8785 for keys in ASCII, and the tool checks that on every genesis leaf first."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def digest(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def leaf_file(snap: Path, leaf: dict) -> Path:
    if leaf["type"] == "projection":
        return snap / "projections" / f"{leaf['name']}.json"
    # an artifact or a component sits in the release folder, shared by its seals (D43); a genesis
    # stores every one of its own there
    ns, name = leaf["name"].split("::")
    if leaf["type"] == "component":
        return snap.parent / "components" / ns / f"{name}.wasm"
    return snap.parent / "artifacts" / ns / leaf["kind"].upper() / f"{name}.json"


def leaves_of(root: dict) -> list:
    """Every leaf entry a snapshot root lists: each member's parts, then the projections (D41)."""
    return [leaf for m in root.get("members", []) for p in m["parts"] for leaf in p["leaves"]] + root.get("projections", [])


def reseal(snap: Path) -> Path:
    """Recompute every leaf digest, the store index and the root, and rename the folder to match."""
    root = json.loads((snap / "root.json").read_bytes())
    entries = []
    for leaf in leaves_of(root):
        if leaf["type"] == "projection" and leaf["name"] == "store_index":
            continue
        b = leaf_file(snap, leaf).read_bytes()
        leaf["digest"] = digest(b)
        entries.append({"digest": leaf["digest"], "leaf_type": leaf["type"], "size": len(b)})
    store = canonical(sorted(entries, key=lambda e: e["digest"]))
    (snap / "projections/store_index.json").write_bytes(store)
    for leaf in root["projections"]:
        if leaf["name"] == "store_index":
            leaf["digest"] = digest(store)
    for m in root["members"]:
        for part in m["parts"]:
            part["digest"] = digest(canonical(part["leaves"]))
    root_bytes = canonical(root)
    (snap / "root.json").write_bytes(root_bytes)
    # the forged store's names index binds the snapshot's name to its new identity (D42)
    store = snap.parents[2]
    (store / "names.json").write_bytes(canonical([{"identity": digest(root_bytes), "name": root["name"]}]))
    return snap


def change(path: Path, edit) -> None:
    value = json.loads(path.read_bytes())
    edit(value)
    path.write_bytes(canonical(value))


def drop_projection(snap: Path, name: str) -> None:
    root = json.loads((snap / "root.json").read_bytes())
    root["projections"] = [l for l in root["projections"] if l["name"] != name]
    (snap / "root.json").write_bytes(canonical(root))
    (snap / "projections" / f"{name}.json").unlink()


def walk(value, at: list):
    for k in at:
        value = next(i for i in value if all(i.get(f) == v for f, v in k.items())) if isinstance(k, dict) else value[k]
    return value


def forge(snap: Path, step: dict) -> None:
    if step["do"] == "drop_projection":
        drop_projection(snap, step["name"])
        return
    # an artifact or a component sits in the release folder, a projection in the seal folder (D43)
    f = (snap.parent if step["leaf"].startswith(("artifacts/", "components/")) else snap) / step["leaf"]
    value = json.loads(f.read_bytes())
    target = walk(value, step["at"])
    if step["do"] == "insert":
        target.insert(step["index"], step["value"])
    elif step["do"] == "append":
        target.append(step["value"])
    elif step["do"] == "remove":
        del target[step["key"]]
    else:
        raise SystemExit(f"unknown forge {step['do']!r}")
    f.write_bytes(canonical(value))


def main(binary: str, genesis: Path, cases_file: Path, modules: Path) -> int:
    binary = str(Path(binary).resolve())
    cases = json.loads(cases_file.read_text())
    failed = 0
    with tempfile.TemporaryDirectory() as tmp:
        store = Path(tmp)
        sealed = subprocess.run([binary, str(genesis.resolve()), "--seal", str(store / "sealed"), "--evidence", str(store / "evidence"), "--modules", str(modules)],
                                capture_output=True, text=True)
        identity = re.search(r"sealed snapshot (\w+)", sealed.stdout).group(1)
        named = next(e["name"] for e in json.loads((store / "sealed" / "names.json").read_bytes()) if e["identity"] == identity)
        release, seal_part = named.rsplit(":", 1)
        own, _, platform = release.partition("@")
        within = Path(platform, own, seal_part) if platform else Path(own, "genesis", seal_part)
        base = store / "sealed" / within
        for f in sorted(base.parent.rglob("*.json")):
            if canonical(json.loads(f.read_bytes())) != f.read_bytes():
                print(f"this forger's canonical form differs from construction's on {f.relative_to(base.parent)}")
                return 1
        for i, case in enumerate(cases):
            name, step, expected = case["name"], case["forge"], case["expect"]
            snap = base
            if step:
                snap = store / f"forged{i}" / within
                shutil.copytree(base.parent, snap.parent)
                forge(snap, step)
                snap = reseal(snap)
            out = subprocess.run([binary, "--accept", str(snap)], capture_output=True, text=True)
            said = (out.stdout + out.stderr).strip()
            ok = expected in said and (out.returncode == 0) == (step is None)
            print(f"{'ok  ' if ok else 'FAIL'} {name}")
            if not ok:
                failed += 1
                print(f"     expected: {expected}\n     {said}")
    print(f"\n{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 6 or sys.argv[4] != "--modules":
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[5]).resolve()))
