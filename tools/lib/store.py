"""Where a store keeps each snapshot and each leaf (D42, D43). The format crate's `names.rs`,
`layout.rs` and `accept::holders` fix the same rules byte for byte; every Python tool reads paths
through this module, so one rule places every seal and every leaf.

A store keeps one folder per system on each platform release, and each system keeps its releases
inside it:

    <store>/names.json                                     each name, bound to its identity
    <store>/<platform>.<n>/genesis/                        the platform's own system
    <store>/<platform>.<n>/<domain>/                       one folder per domain
    <store>/federations/<federation>/                      one folder per federation; each system's folder holds:
      artifacts/<namespace>/<KIND>/<NAME>/<m>.json         each version, under the release that first sealed it
      components/<namespace>/<NAME>/<m>.wasm
      releases/<m>/<part>/root.json                        each seal: its root and its projections
      releases/<m>/<part>/projections/<name>.json

Run it to answer the regression's two path questions:

    python3 -I tools/lib/store.py at <store> <identity>    the folder of the snapshot an identity names
    python3 -I tools/lib/store.py folders <store>          every seal folder the names index lists

Uses only the Python standard library.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

INDEX = "names.json"
GENESIS = "genesis"
RELEASES = "releases"
FEDERATIONS = "federations"
MANIFEST = "manifest"


def _parts(name: str) -> tuple[str, str, str]:
    """A seal's name read apart: its own release, its platform release (empty for a genesis), its part."""
    release, part = name.rsplit(":", 1)
    own, _, platform = release.partition("@")
    return own, platform, part


def system_folder(name: str) -> Path:
    """The system a seal's name belongs to, relative to the store: `<platform>.<n>/genesis`,
    `<platform>.<n>/<domain>`, or `federations/<federation>` for a manifest."""
    own, platform, part = _parts(name)
    if part == MANIFEST:
        return Path(FEDERATIONS, own.rsplit(".", 1)[0])
    return Path(platform, own.rsplit(".", 1)[0]) if platform else Path(own, GENESIS)


def release_number(name: str) -> int:
    """The release a seal's name gives: the domain's change request, or the platform's release."""
    return int(_parts(name)[0].rsplit(".", 1)[1])


def folder(name: str) -> Path:
    """The folder a seal's name gives, relative to the store: `<system>/releases/<m>/<part>`."""
    return system_folder(name) / RELEASES / str(release_number(name)) / _parts(name)[2]


def index(store: Path) -> list[dict]:
    """The store's names index: each name, bound to its identity."""
    return json.loads((store / INDEX).read_bytes())


def where(store: Path, identity: str) -> Path:
    """The folder of the snapshot an identity names, through the store's names index. Refuse an
    identity the index does not list."""
    for e in index(store):
        if e["identity"] == identity:
            return store / folder(e["name"])
    raise FileNotFoundError(f"{store / INDEX} names no snapshot {identity}")


def store_of(seal: Path) -> Path:
    """The store a seal folder sits in: every name gives a folder five deep."""
    return seal.resolve().parents[4]


def leaf_rel(leaf: dict, release: int) -> Path:
    """Where a listed leaf sits: a projection in its seal's folder, an artifact or a component in its
    system's folder, under the release that first sealed those bytes."""
    if leaf["type"] == "projection":
        return Path("projections", f"{leaf['name']}.json")
    ns, nm = leaf["name"].split("::")
    if leaf["type"] == "component":
        return Path("components", ns, nm, f"{release}.wasm")
    return Path("artifacts", ns, leaf["kind"].upper(), nm, f"{release}.json")


def holders(seal: Path) -> list[tuple[Path, int]]:
    """The (system folder, release number) pairs that may keep a seal's artifacts and components,
    nearest first: its own release, then each one down its baseline chain (D43)."""
    store, out, at = store_of(seal), [], seal
    while True:
        root = json.loads((at / "root.json").read_bytes())
        h = (store / system_folder(root["name"]), release_number(root["name"]))
        if h not in out:
            out.append(h)
        base = root["provenance"]["baseline"]
        if base == "none":
            return out
        try:
            at = where(store, base)
        except FileNotFoundError:
            return out
        if not (at / "root.json").is_file():
            return out


def leaf_file(seal: Path, leaf: dict) -> Path | None:
    """The file that holds a listed leaf's bytes, found as acceptance finds it (D43)."""
    if leaf["type"] == "projection":
        return seal / leaf_rel(leaf, 0)
    for system, release in holders(seal):
        f = system / leaf_rel(leaf, release)
        if f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() == leaf["digest"]:
            return f
    return None


def main(argv: list[str]) -> int:
    if len(argv) == 4 and argv[1] == "at":
        print(where(Path(argv[2]), argv[3]))
        return 0
    if len(argv) == 3 and argv[1] == "folders":
        for e in index(Path(argv[2])):
            print(Path(argv[2]) / folder(e["name"]))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
