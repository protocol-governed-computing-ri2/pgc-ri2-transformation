"""Check a domain's object types, link types and workflow intents against their kind contracts.

    python3 -I tools/lanes/check_models.py <kind contract>... -- <artifact>...
    python3 -I tools/lanes/check_models.py --view -- <artifact>...

It reads only the files it is given, never a folder and never the ledger, so it judges the
generated artifacts independently of the generator (GC-4). It uses the reference checker's reader,
its field language and the shared condition language (`check_lanes.py`, `condition_language.py`).

For each artifact it checks:

- the kind: a contract given here is for the artifact's `envelope.kind`;
- the identity: it fits the contract's pattern;
- the declaration: it fits the contract's fields, and names no other field. A workflow is judged on
  its `intent` section only, the part of it the model holds (`model_view.MODEL_PART`);
- the contract's `conditions`, each in the condition language. A condition reads the artifact as
  `x`, and every artifact given here as `admitted`. The laws live in the conditions, and this code
  holds none of them.

It prints each finding with its file, condition and message, and exits 1 when it finds any.

`--view` prints the model view the artifacts give, as canonical JSON (`tools/lib/model_view.py`).
It equals the view `check_ledger.py view` works out from the ledger, when the generators wrote what the
ledger says. Uses only the Python standard library.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import check_lanes as cl  # noqa: E402
import model_view  # noqa: E402


def block_of(path: Path) -> dict:
    blocks = cl.blocks_in(path)
    if len(blocks) != 1:
        raise SystemExit(f"refused: {path} holds {len(blocks)} machine blocks, not one")
    return cl.read_block(blocks[0])


def main(contract_paths: list[Path], artifact_paths: list[Path]) -> int:
    contracts = {}
    for p in contract_paths:
        d = block_of(p)["declaration"]
        contracts[d["contract_for"]] = d
    blocks = {p: block_of(p) for p in artifact_paths}
    index = {b["envelope"]["identity"]: b for b in blocks.values()}
    run = cl.Run(index, set(index), set(contracts))
    # the artifacts given stand for a proposal: each is admitted and proposed
    env = {"admitted": index, "proposed": list(index.values())}
    findings = 0
    for path, b in blocks.items():
        env_ = b.get("envelope", {})
        found: list[tuple[str, str]] = []
        contract = contracts.get(env_.get("kind"))
        if contract is None:
            found.append(("kind_absent_or_unregistered", f"no contract given for kind {env_.get('kind')!r}"))
        else:
            rules = contract["identity_rules"]
            code = rules["pattern"].split("_<")[0]
            m = re.fullmatch(r"([a-z_]+)::" + code + r"_([A-Z0-9_]+)", str(env_.get("identity")))
            if not m:
                found.append(("candidate_declares_no_identity", f"{env_.get('identity')!r} does not fit {rules['pattern']}"))
            kind = env_.get("kind")
            decl = model_view.model_part(kind, b.get("declaration", {}))
            run.root = decl
            raw: list = []
            cl.fits_mapping(decl, model_view.model_part(kind, contract["fields"]), "declaration", run, raw)
            found += [(cl.condition(kind, where), f"{where}: {what}") for kind, where, what in raw]
            if not raw:
                for _, (condition, at, says) in cl.LANGUAGE.apply(contract.get("conditions") or [], [b], env):
                    found.append((condition, f"{at}: {says}"))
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
    if args[:i] == ["--view"]:
        print(model_view.canonical(model_view.from_blocks([block_of(Path(a)) for a in args[i + 1:]])), end="")
        sys.exit(0)
    sys.exit(main([Path(a) for a in args[:i]], [Path(a) for a in args[i + 1:]]))
