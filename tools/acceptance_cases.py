"""Test acceptance against the claimed profile on forged snapshots.

Run: python3 -I tools/acceptance_cases.py <path-to-construct>

The tool seals the frozen genesis into a temporary folder. It then forges snapshots from it: it
changes or removes a leaf and recomputes every digest, the store index and the root, so identity,
integrity and totality all hold. Only the checks against the claimed profile can refuse such a
snapshot. Each case names the text the refusal must carry. The tool exits 1 when any case fails.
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

REPO = Path(__file__).resolve().parent.parent
GENESIS = "proposals/GENESIS_LOCAL_UNSIGNED_V0.yaml"
PROFILE = "artifacts/platform/PLATFORM_PROFILE/PPNP_LOCAL_UNSIGNED_V0.json"


def canonical(value) -> bytes:
    """The canonical form for the plain data a snapshot holds: sorted keys, no spaces, UTF-8. It
    matches RFC 8785 for keys in ASCII, and the tool checks that on every genesis leaf first."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def digest(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def leaf_file(snap: Path, leaf: dict) -> Path:
    if leaf["type"] == "projection":
        return snap / "projections" / f"{leaf['name']}.json"
    ns, name = leaf["name"].split("::")
    return snap / "artifacts" / ns / leaf["kind"].upper() / f"{name}.json"


def reseal(snap: Path) -> Path:
    """Recompute every leaf digest, the store index and the root, and rename the folder to match."""
    root = json.loads((snap / "root.json").read_bytes())
    entries = []
    for leaf in root["leaves"]:
        if leaf["type"] == "projection" and leaf["name"] == "store_index":
            continue
        b = leaf_file(snap, leaf).read_bytes()
        leaf["digest"] = digest(b)
        entries.append({"digest": leaf["digest"], "leaf_type": leaf["type"], "size": len(b)})
    store = canonical(sorted(entries, key=lambda e: e["digest"]))
    (snap / "projections/store_index.json").write_bytes(store)
    for leaf in root["leaves"]:
        if leaf["type"] == "projection" and leaf["name"] == "store_index":
            leaf["digest"] = digest(store)
    root_bytes = canonical(root)
    (snap / "root.json").write_bytes(root_bytes)
    moved = snap.with_name(digest(root_bytes))
    snap.rename(moved)
    return moved


def change(path: Path, edit) -> None:
    value = json.loads(path.read_bytes())
    edit(value)
    path.write_bytes(canonical(value))


def drop_projection(snap: Path, name: str) -> None:
    root = json.loads((snap / "root.json").read_bytes())
    root["leaves"] = [l for l in root["leaves"] if not (l["type"] == "projection" and l["name"] == name)]
    (snap / "root.json").write_bytes(canonical(root))
    (snap / "projections" / f"{name}.json").unlink()


def add_role(v: dict) -> None:
    v["declaration"]["roles"].insert(0, "coordinator")


def drop_gap(v: dict) -> None:
    row = next(r for r in v["declaration"]["enforcement"] if r["requirement"] == "EX-11")
    del row["gap"]


def add_discharge(v: dict) -> None:
    v["declaration"]["genesis_discharge"]["discharged_by"].append("checker_rederives_closure")


# (name, how the forger changes the sealed genesis, the text acceptance must print)
CASES = [
    ("the sealed genesis", None, "pending: externality"),
    ("a projection the profile selects is gone", lambda s: drop_projection(s, "kind_index"),
     "selects projections the snapshot lacks: kind_index"),
    ("a placement leaf adds a coordinator", lambda s: change(s / "artifacts/platform/PLACEMENT/PBPL_LOCAL_UNSIGNED_V0.json", add_role),
     "platform::PPCN_PLATFORM_PROFILE_V0#NP-6"),
    ("a constitution leaf leaves an obligation without an assertion", lambda s: change(s / "artifacts/platform/PLATFORM_CONSTITUTION/PPCN_EXECUTION_V0.json", drop_gap),
     "platform::PPCN_ENFORCEMENT_V0#EN-1"),
    ("the profile names a discharge acceptance cannot perform", lambda s: change(s / PROFILE, add_discharge),
     "checker_rederives_closure, which this acceptance cannot perform"),
]


def main(binary: str) -> int:
    binary = str(Path(binary).resolve())
    failed = 0
    with tempfile.TemporaryDirectory() as tmp:
        store = Path(tmp)
        sealed = subprocess.run([binary, GENESIS, "--seal", str(store / "sealed"), "--evidence", str(store / "evidence")],
                                cwd=REPO, capture_output=True, text=True)
        base = store / "sealed" / re.search(r"sealed snapshot (\w+)", sealed.stdout).group(1)
        for f in sorted(base.rglob("*.json")):
            if canonical(json.loads(f.read_bytes())) != f.read_bytes():
                print(f"this forger's canonical form differs from construction's on {f.relative_to(base)}")
                return 1
        for i, (name, forge, expected) in enumerate(CASES):
            snap = base
            if forge:
                snap = store / f"forged{i}" / "x"
                shutil.copytree(base, snap)
                forge(snap)
                snap = reseal(snap)
            out = subprocess.run([binary, "--accept", str(snap)], capture_output=True, text=True)
            said = (out.stdout + out.stderr).strip()
            ok = expected in said and (out.returncode == 0) == (forge is None)
            print(f"{'ok  ' if ok else 'FAIL'} {name}")
            if not ok:
                failed += 1
                print(f"     expected: {expected}\n     {said}")
    print(f"\n{len(CASES)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]) if len(sys.argv) == 2 else 2)
