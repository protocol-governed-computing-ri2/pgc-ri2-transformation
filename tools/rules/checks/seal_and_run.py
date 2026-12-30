"""Seal a domain that the generator built, and run its cases on RI-2's engine.

    python3 -I seal_and_run.py <RI-2 workspace> <folder that the generator wrote> <new scratch folder> [<other run cases>]

It writes only into the scratch folder. The scratch store has an operator key of its own. The domain is sealed in one release on a
fresh genesis.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


class Refused(Exception):
    pass


def call(argv, cwd):
    r = subprocess.run([str(a) for a in argv], cwd=cwd, capture_output=True, text=True, env={**os.environ, "PGC_MACHINES_BUILT": "1"})
    if r.returncode:
        raise Refused((r.stdout + r.stderr).strip())
    return r.stdout


def seal(ri2, built, scratch):
    """The folder of the sealed, runnable snapshot, and its identity."""
    cases, = (built / "verification").glob("RUN_CASES_*.json")
    name = json.loads(cases.read_text())["domain"]
    platforms, domain, store = scratch / "platforms", scratch / name, scratch / "store"
    scratch.mkdir(parents=True)
    shutil.copytree(ri2 / "pgc-ri2-platforms", platforms, ignore=shutil.ignore_patterns("target", ".git"))
    shutil.copytree(built / "registry", domain / "registry")
    (domain / "construction_proposals").mkdir()
    for d in ("snapshots", "evidence"):
        (store / d).mkdir(parents=True)
    construct, draft = ri2 / "pgc-ri2-construction/target/release/construct", ri2 / "pgc-ri2-transformation/tools/proposal/registry_to_proposal.py"
    to = ["--seal", store / "snapshots", "--evidence", store / "evidence", "--components", ri2 / "component_cache"]
    platform = platforms / "platforms/signed_federated"
    call([construct, "--operator-key", store, "signed_federated"], platform)
    call([construct, "construction_proposals/GENESIS_SIGNED_FEDERATED.yaml", *to], platform)
    head_of = lambda n: {e["name"]: e["identity"] for e in json.loads((store / "snapshots/names.json").read_text())}[n]
    head = head_of("signed_federated.0:binding")
    for part in ("policy", "behavior", "binding"):
        files = sorted(p.relative_to(domain) for p in (domain / f"registry/domain-{part}").rglob("*.yaml"))
        proposal = f"construction_proposals/{name.upper()}_{part.upper()}.yaml"
        call([sys.executable, "-I", draft, "registry", f"{name.upper()}_{part.upper()}", "platform::PPNP_SIGNED_FEDERATED", "forward_deployed_business_architect",
              proposal, "--name", f"{name}.0@signed_federated.0", "--baseline", head, *files], domain)
        call([construct, proposal, "--snapshots", store / "snapshots", *to], domain)
        head = head_of(f"{name}.0@signed_federated.0:{part}")
    return store / f"snapshots/signed_federated.0/{name}/releases/0/binding", head, cases


def run(ri2, scratch, snapshot, cases):
    r = subprocess.run([ri2 / "pgc-ri2-execution/target/release/run-cases", snapshot, cases, "--evidence", scratch / "evidence", "--fuel", "1000000000"], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).splitlines()


if __name__ == "__main__":
    ri2, built, scratch, *other = (Path(a).resolve() for a in sys.argv[1:])
    try:
        snapshot, identity, cases = seal(ri2, built, scratch)
    except Refused as e:
        sys.exit(f"construction refused:\n{e}")
    code, lines = run(ri2, scratch, snapshot, other[0] if other else cases)
    print(f"sealed {identity}")
    failed = [x[:600] for x in lines if x.startswith("FAIL")]
    print("\n".join([*failed, *lines[-1:]] if code else [f"all {len(json.loads(cases.read_text())['run_cases'])} cases pass"] if not other else lines[-3:]))
    sys.exit(code)
