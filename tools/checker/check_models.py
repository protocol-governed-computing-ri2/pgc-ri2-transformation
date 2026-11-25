"""Check a domain's object types and link types against their kind contracts and the structural laws.

    python3 -I tools/checker/check_models.py <kind contract>... -- <artifact>...

It reads only the files it is given, never a folder and never the ledger, so it judges the
generated artifacts independently of the generator (GC-4). It uses the reference checker's reader
and field language (`check_lanes.py`).

For each artifact it checks:

- the kind: a contract given here is for the artifact's `envelope.kind`;
- the identity: it fits the contract's pattern, and its version suffix equals the envelope's;
- the declaration: it fits the contract's fields, and names no other field;
- the laws the contract lists:
  - S1: an identity is assigned, or names fields that exist and hold the role identity;
  - S2: every field type comes from the contract's closed list (checked by the contract);
  - S3: a link joins two object types given here (checked by the contract's references);
  - S4: initial and final states and every transition end are declared states. Every state is
    reachable from an initial state, and every state that is not final has a transition to
    another state;
  - G1: the object type names its store owner, and its object owner is one of its fields.

It prints each finding with its file and the law or condition behind it, and exits 1 when it finds
any. Uses only the Python standard library.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_lanes as cl  # noqa: E402


def block_of(path: Path) -> dict:
    blocks = cl.blocks_in(path)
    if len(blocks) != 1:
        raise SystemExit(f"refused: {path} holds {len(blocks)} machine blocks, not one")
    return cl.read_block(blocks[0])


def s1(decl: dict) -> list[str]:
    ident = decl.get("identity")
    if ident == "assigned":
        return []
    roles = {f.get("name"): f.get("role") for f in decl.get("fields") or [] if isinstance(f, dict)}
    return [f"identity names {n!r}, which is not a field with the role identity"
            for n in ident or [] if roles.get(n) != "identity"]


def s4(decl: dict) -> list[str]:
    life = decl.get("lifecycle") or {}
    states = set(life.get("states") or [])
    out = [f"{part} {s!r} is not a declared state" for part in ("initial", "final")
           for s in life.get(part) or [] if s not in states]
    moves = life.get("transitions") or []
    for t in moves:
        for end in ("from", "to"):
            if end in t and t[end] not in states:
                out.append(f"transition by {t.get('by')!r}: {end} {t[end]!r} is not a declared state")
        if "from" not in t and t.get("to") not in (life.get("initial") or []):
            out.append(f"transition by {t.get('by')!r} creates the object in {t.get('to')!r}, which is not initial")
    reached, frontier = set(life.get("initial") or []), list(life.get("initial") or [])
    while frontier:
        s = frontier.pop()
        for t in moves:
            if t.get("from") == s and t.get("to") in states and t["to"] not in reached:
                reached.add(t["to"])
                frontier.append(t["to"])
    out += [f"state {s!r} cannot be reached from an initial state" for s in sorted(states - reached)]
    final = set(life.get("final") or [])
    for s in sorted(states - final):
        if not any(t.get("from") == s and t.get("to") != s for t in moves):
            out.append(f"state {s!r} is not final, and no transition leaves it")
    return out


def g1(decl: dict) -> list[str]:
    owner = decl.get("object_owner")
    names = {f.get("name") for f in decl.get("fields") or [] if isinstance(f, dict)}
    return [f"object_owner {owner!r} is not one of its fields"] if owner is not None and owner not in names else []


LAWS = {"S1": s1, "S4": s4, "G1": g1}


def main(contract_paths: list[Path], artifact_paths: list[Path]) -> int:
    contracts = {}
    for p in contract_paths:
        d = block_of(p)["declaration"]
        contracts[d["contract_for"]] = d
    blocks = {p: block_of(p) for p in artifact_paths}
    index = {b["envelope"]["identity"]: b for b in blocks.values()}
    run = cl.Run(index, set(index), set(contracts))
    findings = 0
    for path, b in blocks.items():
        env, decl = b.get("envelope", {}), b.get("declaration", {})
        found: list[tuple[str, str]] = []
        contract = contracts.get(env.get("kind"))
        if contract is None:
            found.append(("kind_absent_or_unregistered", f"no contract given for kind {env.get('kind')!r}"))
        else:
            rules = contract["identity_rules"]
            code = rules["pattern"].split("_<")[0]
            m = re.fullmatch(r"([a-z_]+)::" + code + r"_([A-Z0-9_]+)_V(\d+)", str(env.get("identity")))
            if not m:
                found.append(("candidate_declares_no_identity", f"{env.get('identity')!r} does not fit {rules['pattern']}"))
            elif int(m.group(3)) != env.get("version"):
                found.append(("candidate_declares_no_identity", f"suffix V{m.group(3)} differs from version {env.get('version')}"))
            run.root = decl
            raw: list = []
            cl.fits_mapping(decl, contract["fields"], "declaration", run, raw)
            found += [(cl.condition(kind, where), f"{where}: {what}") for kind, where, what in raw]
            for law in contract.get("laws") or []:
                found += [(law, what) for what in LAWS.get(law, lambda d: [])(decl)]
        for why, what in found:
            print(f"refused  {path.name}  {why}  {what}")
        if not found:
            print(f"admitted {path.name}")
        findings += len(found)
    print(f"{len(blocks)} artifacts, {findings} findings")
    return 1 if findings else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--" not in args or args.index("--") == 0:
        print(__doc__)
        sys.exit(2)
    i = args.index("--")
    sys.exit(main([Path(a) for a in args[:i]], [Path(a) for a in args[i + 1:]]))
