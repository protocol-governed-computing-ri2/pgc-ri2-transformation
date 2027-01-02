"""Build a domain from the rules in its change request.

    python3 -I generate.py say <folder of the change request>
    python3 -I generate.py key <new key file> --ri2 <RI-2 workspace>
    python3 -I generate.py appoint <folder of a change request> <public key> --ri2 <RI-2 workspace> --key <owner's key file>
    python3 -I generate.py approve <folder of the change request> --ri2 <RI-2 workspace> --key <key file>
    python3 -I generate.py build <folder of the change request> --ri2 <RI-2 workspace> --into <folder> [--trial]

`say` writes each rule's sentence above it. `key` makes the private key of somebody who approves, in
a file that only they can read. `appoint` signs, with the owner's key, who approves the domain's rules. `approve` signs the rules
with the key of that person. `build` writes the domain's artifacts
and its cases. It builds nothing while a sentence is out of date, while a question is open, while a case and the rules disagree, or
before the rules are approved. A trial goes on with an open question, takes the answer that the rule proposes, and needs no
approval. It binds nobody.

A later change builds on the ones before it, which stand in the folders beside its own.

The bindings stand beside the change request, in `CR_<n>_BINDINGS_<DOMAIN>.yaml`.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
sys.dont_write_bytecode = True
import writer as layout  # noqa: E402
from approval import appoint, approve, approved, construct  # noqa: E402
from artifacts import Writer  # noqa: E402
from cases import Player  # noqa: E402
from catalog import Stop  # noqa: E402
from change_request import ChangeRequest, load  # noqa: E402
from domain import Domain  # noqa: E402
from outside import platform  # noqa: E402

LANES = {"DP": "domain-policy", "DB": "domain-behavior", "DE": "domain-binding"}


def read(folder, ri2):
    """The rules of a change request, and what carries them out."""
    domain = Domain(ChangeRequest(folder))
    bound = bindings(domain.change)
    if bound["domain"] != domain.name:
        raise Stop(f"{domain.change.folder}: the bindings carry out {bound['domain']}, and the rules are those of {domain.name}")
    return Writer(domain, bound, platform(Path(ri2) / "pgc-ri2-platforms", bound["platform"]))


def bindings(change):
    """What carries out the rules after a change. A later file adds to an earlier one, and takes the
    place of what it names again. A later change that brings nothing to carry out has none."""
    found, out = list(change.folder.glob("CR_*_BINDINGS_*.yaml")), bindings(change.before) if change.before else {}
    if len(found) > 1 or not found and not change.before:
        raise Stop(f"{change.folder}: it holds {len(found)} files of bindings, and a first change has one")
    for part, x in load(found[0].read_text()).items() if found else ():
        out[part] = {**out.get(part, {}), **x} if isinstance(x, dict) else x
    return out


def build(folder, ri2, trial=False):
    """Each file of a domain by its path, and the player that checked its cases."""
    made = drawn(folder, ri2, trial)
    if not trial:
        approved(made[1].d.change, ri2)
    return made


def drawn(folder, ri2, trial=False):
    """What `build` gives, before it asks for the owner's approval."""
    x, ri2 = read(folder, ri2), Path(ri2)
    change = x.d.change
    if stale := [f.name for f, text in change.texts(x.d).items() if text != f.text]:
        raise Stop(f"{stale[0]}: its sentences are out of date. Run: generate.py say")
    if (asked := change.questions()) and not trial:
        raise Stop(f"{len(asked)} open question{'s' * (len(asked) > 1)}. The first, in {asked[0][0].name}, {asked[0][1]}: {asked[0][2]}")
    player = Player(x, json.loads((ri2 / "pgc-ri2-conformance/cast/CAST.json").read_text()))
    kinds, out = layout.Kinds.from_registry(ri2 / "pgc-ri2-platforms/registry"), {}
    for n, a in x.artifacts().items():
        e = a["envelope"]
        out[f"registry/{LANES[n[:2]]}/{e['kind'].upper()}/{n}.yaml"] = layout.render(
            f"# {e['identity']}: generated from the rules of {x.ns}. Nobody edits this file.", e, a["declaration"], kinds.envelope, kinds.of(e["kind"]))
    out[f"verification/RUN_CASES_{x.ns.upper()}.json"] = json.dumps(player.run_cases(), indent=1, ensure_ascii=False) + "\n"
    out[f"verification/STORE_CASES_{x.ns.upper()}.json"] = json.dumps(player.store_cases(), indent=1, ensure_ascii=False) + "\n"
    for w in x.flows:
        if w.outside:
            out |= x.worked_crates(w) if w.worked else x.crate(w)
            out[f"implementation/{w.op}/INPUT_SETS.json"] = json.dumps(player.input_sets(w), indent=1, ensure_ascii=False) + "\n"
    return out, player


def main(args):
    trial = "--trial" in args
    args = [a for a in args if a != "--trial"]
    options = {a: args[i + 1] for i, a in enumerate(args[:-1]) if a.startswith("--")}
    if args[:1] == ["say"]:
        domain = Domain(ChangeRequest(args[1]))
        for f, text in domain.change.texts(domain).items():
            f.path.write_text(text)
        print(f"wrote the sentences of {len(domain.change.files)} files")
    elif args[:1] == ["appoint"]:
        path, system = appoint(ChangeRequest(args[1]), options["--ri2"], options["--key"], args[2])
        print(f"the owner appoints the key {args[2]} to approve the rules of {system}, in {path.name}")
    elif args[:1] == ["approve"]:
        change = drawn(args[1], options["--ri2"])[1].d.change
        path, rules, public = approve(change, options["--ri2"], options["--key"])
        print(f"{change.whole_parent.block['owner']} approves the rules of CR_{change.number}, {rules}, in {path.name}, with the key {public}")
    elif args[:1] == ["key"]:
        made, said = construct(options["--ri2"], "--person-key", args[1])
        if not made:
            raise Stop(said)
        print(f"wrote a private key to {args[1]}. Only you can read it. Its public key is {said}")
    elif args[:1] == ["build"]:
        made, player = build(args[1], options["--ri2"], trial)
        for path, text in made.items():
            at = Path(options["--into"]) / path
            at.parent.mkdir(parents=True, exist_ok=True)
            at.write_text(text)
        change = player.d.change
        for x in [*player.d.concerns, *(f"no case meets {n}" for n in player.unnoticed()), *(f"open question, {f.name}, {n}: {q}" for f, n, q in change.questions())]:
            print(f"look at this: {x}")
        print(f"{sum(p.startswith('registry/') for p in made)} artifacts and {len(player.cases)} cases from {sum(len(r) for r in [player.d.shared, *(w.rules for w in player.d.workflows.values())])} rules")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except Stop as e:
        sys.exit(f"stopped at {e}")
