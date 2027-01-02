"""Seal a domain that the generator built, and run its cases on RI-2's engine.

    python3 -I seal_and_run.py <RI-2 workspace> <new scratch folder> <folder that the generator wrote>... [--store <folder>]
        [--package <folder> --dossier <folder of the domain's change requests and their manifest>]

Each folder is one release: the first stands on a genesis, and each other one on the release before it. The cases of each release run,
and after each case the store must hold exactly what the rules leave there. It seals into a store in the scratch folder, with a fresh
genesis and an operator key of its own, or into the store that --store names, which holds a genesis. There it also makes the domain's
secret, unless the store has one.

With `--package`, each release that passes becomes a release package in that folder, on the one before it (`tools/release/snapshot_to_package.py`).
"""
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parents[2] / "release")]
import roles  # noqa: E402
import stores  # noqa: E402
from realize import Unfit, realize  # noqa: E402
from snapshot_to_package import Unpacked, package  # noqa: E402


class Refused(Exception):
    pass


def call(argv, cwd):
    r = subprocess.run([str(a) for a in argv], cwd=cwd, capture_output=True, text=True, env={**os.environ, "PGC_MACHINES_BUILT": "1"})
    if r.returncode:
        raise Refused((r.stdout + r.stderr).strip())
    return r.stdout


def tools(ri2, store):
    """The construction program, and where it writes what it seals."""
    return ri2 / "pgc-ri2-construction/target/release/construct", ["--seal", store / "snapshots", "--evidence", store / "evidence", "--components", ri2 / "component_cache"]


def genesis(ri2, scratch):
    """A store that holds only a fresh genesis."""
    platforms, store = scratch / "platforms", scratch / "store"
    construct, to = tools(ri2, store)
    shutil.copytree(ri2 / "pgc-ri2-platforms", platforms, ignore=shutil.ignore_patterns("target", ".git"))
    for d in ("snapshots", "evidence"):
        (store / d).mkdir(parents=True)
    platform = platforms / "platforms/signed_federated"
    call([construct, "--operator-key", store, "signed_federated"], platform)
    call([construct, "construction_proposals/GENESIS_SIGNED_FEDERATED.yaml", *to], platform)
    return store


def recorded(said):
    """The evidence that a program says it wrote."""
    return re.findall(r"^record(?:ed)? ([0-9a-f]{64})$", said, re.M)


def seal(ri2, releases, scratch, store=None, amend=None, wrote=None):
    """The folder of the last sealed, runnable snapshot, its identity and its cases. The releases go into `store`, which holds a
    genesis, or into a new one in the scratch folder. Before a binding seals, each component builds
    and passes its check, and what realizes it joins the registry in the scratch folder. There `amend` may plant a fault.
    `wrote` takes each release's evidence: of its seals, and of the check of each component."""
    cases, = (releases[-1] / "verification").glob("RUN_CASES_*.json")
    name = json.loads(cases.read_text())["domain"]
    store, domain = store or genesis(ri2, scratch), scratch / name
    (domain / "construction_proposals").mkdir(parents=True)
    construct, to = tools(ri2, store)
    proposer = roles.proposer(ri2 / "pgc-ri2-platforms/platforms/signed_federated/registry", "domain")
    draft = ri2 / "pgc-ri2-transformation/tools/proposal/registry_to_proposal.py"
    head_of = lambda n: {e["name"]: e["identity"] for e in json.loads((store / "snapshots/names.json").read_text())}[n]
    head = head_of("signed_federated.0:binding")
    for n, built in enumerate(releases):
        evidence = []
        if wrote is not None:
            wrote.append(evidence)
        before = {p.relative_to(domain): p.read_bytes() for p in (domain / "registry").rglob("*.yaml")}
        shutil.rmtree(domain / "registry", ignore_errors=True)
        shutil.copytree(built / "registry", domain / "registry")
        # the new policy may refuse the old behavior. So the policy proposal removes it, and the next two bring the new
        gone = [f"{name}::{p.stem}" for p in before if p.parts[1] != "domain-policy" or not (domain / p).exists()]
        for part in ("policy", "behavior", "binding"):
            if part == "binding" and (built / "implementation").is_dir():
                shutil.rmtree(domain / "implementation", ignore_errors=True)
                shutil.copytree(built / "implementation", domain / "implementation")
                try:
                    evidence += realize(ri2, domain / "implementation", store / f"snapshots/signed_federated.0/{name}/releases/{n}/behavior", cases, store / "evidence", domain / "registry")
                except Unfit as e:
                    raise Refused(str(e)) from None
                if amend:
                    amend(domain / "registry")
            files = sorted(q for p in (domain / f"registry/domain-{part}").rglob("*.yaml") if (q := p.relative_to(domain)) not in before or part != "policy" or before[q] != p.read_bytes())
            proposal = f"construction_proposals/{name.upper()}_{n}_{part.upper()}.yaml"
            call([sys.executable, "-I", draft, "registry", f"{name.upper()}_{n}_{part.upper()}", "platform::PPNP_SIGNED_FEDERATED", proposer,
                  proposal, "--name", f"{name}.{n}@signed_federated.0", "--baseline", head, *files, *(["--removes", *sorted(gone)] if gone and part == "policy" else [])], domain)
            evidence += recorded(call([construct, proposal, "--snapshots", store / "snapshots", *to], domain))
            head = head_of(f"{name}.{n}@signed_federated.0:{part}")
    secret = store / f"data/platform/secrets/{name}.secret"
    if not secret.exists():
        secret.parent.mkdir(parents=True, exist_ok=True)
        with open(os.open(secret, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as f:
            f.write(secrets.token_hex(32))
    return store / f"snapshots/signed_federated.0/{name}/releases/{len(releases) - 1}/binding", head, cases


def run(ri2, scratch, snapshot, cases):
    r = subprocess.run([ri2 / "pgc-ri2-execution/target/release/run-cases", snapshot, cases, "--evidence", scratch / "evidence", "--fuel", "1000000000"], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).splitlines()


def tell(ri2, snapshot, data, domain, about, steps):
    """Run a story on a new store in `data`, and give each step that went another way. A story need not run every workflow."""
    (data / "platform/secrets").mkdir(parents=True)
    (data / "evidence").mkdir()
    (data / f"platform/secrets/{domain}.secret").write_text(secrets.token_hex(32))
    (data / "story.json").write_text(json.dumps({"domain": domain, "about": about, "steps": steps}))
    r = subprocess.run([ri2 / "pgc-ri2-execution/target/release/run-scenario", snapshot, data / "story.json", "--data", data, "--evidence", data / "evidence", "--fuel", "1000000000"],
                       capture_output=True, text=True)
    return [l for l in (r.stdout + r.stderr).splitlines() if l.startswith(("FAIL step", "refused"))]


def leaves(ri2, scratch, snapshot, cases):
    """What a store holds after each case, against what the rules leave there. It gives a line for each difference."""
    stories = json.loads(cases.with_name(cases.name.replace("RUN_CASES", "STORE_CASES")).read_text())

    def one(at):
        n, x = at
        data = scratch / f"stores/{n}"
        bad = tell(ri2, snapshot, data, stories["domain"], x["name"], x["steps"])
        held = {} if bad else stores.records(data / stories["domain"])
        # in the order in which the runs made them, which the trail tells. An address may hide its own number
        made = [(c["type"], c["id"]) for entry in ([] if bad else stores.trail(data / stories["domain"])) for c in entry.get("changed", []) if c["change"] == "created"]
        held = {t: {i: rs[i] for k, i in made if k == t and i in rs} for t, rs in held.items()}
        place = {t: {i: f"#{k}" for k, i in enumerate(rs)} for t, rs in held.items()}
        for t, want in {} if bad else x["leaves"].items():
            got = list(held.get(t, {}).values())
            shown = [{k: place[k][v] if k in place and v in place[k] else v for k, v in r.items()} for r in got]
            if shown != want:
                bad.append(f"it leaves {json.dumps(shown)}, and the rules leave {json.dumps(want)}")
        return [f"FAIL store of {x['name']}: {b}" for b in bad]

    with ThreadPoolExecutor(6) as pool:
        return len(stories["store_cases"]), [b for bad in pool.map(one, enumerate(stories["store_cases"])) for b in bad]


def option(args, name):
    """Take an option and its folder out of the arguments."""
    if name not in args:
        return None
    at = args.index(name)
    value = Path(args[at + 1]).resolve()
    del args[at:at + 2]
    return value


def main(args):
    store, packages, dossier = (option(args, name) for name in ("--store", "--package", "--dossier"))
    ri2, scratch, *releases = (Path(a).resolve() for a in args)
    wrote = []
    try:
        last, identity, _ = seal(ri2, releases, scratch, store, wrote=wrote)
    except Refused as e:
        sys.exit(f"construction refused:\n{e}")
    bad, before, kept = False, None, store or scratch / "store"
    for n, built in enumerate(releases):
        snapshot, at, (cases,) = last.parents[1] / f"{n}/binding", scratch / f"release_{n}", (built / "verification").glob("RUN_CASES_*.json")
        code, lines = run(ri2, at, snapshot, cases)
        count, wrong = leaves(ri2, at, snapshot, cases)
        failed = [x[:600] for x in lines if x.startswith("FAIL")]
        print("\n".join([*failed, *lines[-1:]] if code else [f"release {n}: all {len(json.loads(cases.read_text())['run_cases'])} cases pass"]))
        if count:
            print("\n".join(x[:900] for x in wrong) or f"release {n}: all {count} stores hold what the rules leave")
        bad = bad or code or wrong
        if packages and not bad:
            name = json.loads((snapshot / "root.json").read_text())["name"]
            head = next(e["identity"] for e in json.loads((kept / "snapshots/names.json").read_text()) if e["name"] == name)
            records = [*(kept / f"evidence/{r}.json" for r in wrote[n]), *(at / f"evidence/{r}.json" for r in recorded("\n".join(lines)))]
            try:
                before = package(dossier, cases.parent, head, kept / "snapshots", records, before, ri2 / "pgc-ri2-execution/target/release/run-cases", packages)
            except Unpacked as e:
                sys.exit(f"no package: {e}")
            print(f"release {before.name}")
    print(f"sealed {identity}")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main(sys.argv[1:])
