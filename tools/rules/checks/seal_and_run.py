"""Seal a domain that the generator built, and run its cases on RI-2's engine.

    python3 -I seal_and_run.py <RI-2 workspace> <new scratch folder> <folder that the generator wrote>...

Each folder is one release: the first stands on a fresh genesis, and each other one on the release before it. The cases of the last
one run, and after each case the store must hold exactly what the rules leave there. It writes only into the scratch folder, and the scratch store has an operator key of its own.
"""
import json
import os
import secrets
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
import stores  # noqa: E402


class Refused(Exception):
    pass


def call(argv, cwd):
    r = subprocess.run([str(a) for a in argv], cwd=cwd, capture_output=True, text=True, env={**os.environ, "PGC_MACHINES_BUILT": "1"})
    if r.returncode:
        raise Refused((r.stdout + r.stderr).strip())
    return r.stdout


def seal(ri2, releases, scratch):
    """The folder of the last sealed, runnable snapshot, its identity and its cases."""
    cases, = (releases[-1] / "verification").glob("RUN_CASES_*.json")
    name = json.loads(cases.read_text())["domain"]
    platforms, domain, store = scratch / "platforms", scratch / name, scratch / "store"
    scratch.mkdir(parents=True)
    shutil.copytree(ri2 / "pgc-ri2-platforms", platforms, ignore=shutil.ignore_patterns("target", ".git"))
    for d in (domain / "construction_proposals", store / "snapshots", store / "evidence"):
        d.mkdir(parents=True)
    construct, draft = ri2 / "pgc-ri2-construction/target/release/construct", ri2 / "pgc-ri2-transformation/tools/proposal/registry_to_proposal.py"
    to = ["--seal", store / "snapshots", "--evidence", store / "evidence", "--components", ri2 / "component_cache"]
    platform = platforms / "platforms/signed_federated"
    call([construct, "--operator-key", store, "signed_federated"], platform)
    call([construct, "construction_proposals/GENESIS_SIGNED_FEDERATED.yaml", *to], platform)
    head_of = lambda n: {e["name"]: e["identity"] for e in json.loads((store / "snapshots/names.json").read_text())}[n]
    head = head_of("signed_federated.0:binding")
    for n, built in enumerate(releases):
        before = {p.relative_to(domain): p.read_bytes() for p in (domain / "registry").rglob("*.yaml")}
        shutil.rmtree(domain / "registry", ignore_errors=True)
        shutil.copytree(built / "registry", domain / "registry")
        # the new policy may refuse the old behavior. So the policy proposal removes it, and the next two bring the new
        gone = [f"{name}::{p.stem}" for p in before if p.parts[1] != "domain-policy" or not (domain / p).exists()]
        for part in ("policy", "behavior", "binding"):
            files = sorted(q for p in (domain / f"registry/domain-{part}").rglob("*.yaml") if (q := p.relative_to(domain)) not in before or part != "policy" or before[q] != p.read_bytes())
            proposal = f"construction_proposals/{name.upper()}_{n}_{part.upper()}.yaml"
            call([sys.executable, "-I", draft, "registry", f"{name.upper()}_{n}_{part.upper()}", "platform::PPNP_SIGNED_FEDERATED", "forward_deployed_business_architect",
                  proposal, "--name", f"{name}.{n}@signed_federated.0", "--baseline", head, *files, *(["--removes", *sorted(gone)] if gone and part == "policy" else [])], domain)
            call([construct, proposal, "--snapshots", store / "snapshots", *to], domain)
            head = head_of(f"{name}.{n}@signed_federated.0:{part}")
    return store / f"snapshots/signed_federated.0/{name}/releases/{len(releases) - 1}/binding", head, cases


def run(ri2, scratch, snapshot, cases):
    r = subprocess.run([ri2 / "pgc-ri2-execution/target/release/run-cases", snapshot, cases, "--evidence", scratch / "evidence", "--fuel", "1000000000"], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).splitlines()


def leaves(ri2, scratch, snapshot, cases):
    """What a store holds after each case, against what the rules leave there. It gives a line for each difference."""
    stories = json.loads(cases.with_name(cases.name.replace("RUN_CASES", "STORE_CASES")).read_text())

    def one(at):
        n, x = at
        data = scratch / f"stores/{n}"
        (data / "platform/secrets").mkdir(parents=True)
        (data / "evidence").mkdir()
        (data / f"platform/secrets/{stories['domain']}.secret").write_text(secrets.token_hex(32))
        (data / "story.json").write_text(json.dumps({"domain": stories["domain"], "about": x["name"], "steps": x["steps"]}))
        r = subprocess.run([ri2 / "pgc-ri2-execution/target/release/run-scenario", snapshot, data / "story.json", "--data", data, "--evidence", data / "evidence", "--fuel", "1000000000"],
                           capture_output=True, text=True)
        bad = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith(("FAIL step", "refused"))]
        held = {} if bad else (stores.read(data / stories["domain"]) or {"records": {}})["records"]
        held = {t: dict(sorted(rs.items(), key=lambda i: int(i[0]))) for t, rs in held.items()}
        place = {t: {i: f"#{k}" for k, i in enumerate(rs)} for t, rs in held.items()}
        for t, want in {} if bad else x["leaves"].items():
            got = list(held.get(t, {}).values())
            shown = [{k: place[k][v] if k in place and v in place[k] else v for k, v in r.items()} for r in got]
            if shown != want:
                bad.append(f"it leaves {json.dumps(shown)}, and the rules leave {json.dumps(want)}")
        return [f"FAIL store of {x['name']}: {b}" for b in bad]

    with ThreadPoolExecutor(6) as pool:
        return len(stories["store_cases"]), [b for bad in pool.map(one, enumerate(stories["store_cases"])) for b in bad]


if __name__ == "__main__":
    ri2, scratch, *releases = (Path(a).resolve() for a in sys.argv[1:])
    try:
        snapshot, identity, cases = seal(ri2, releases, scratch)
    except Refused as e:
        sys.exit(f"construction refused:\n{e}")
    code, lines = run(ri2, scratch, snapshot, cases)
    print(f"sealed {identity}")
    failed = [x[:600] for x in lines if x.startswith("FAIL")]
    print("\n".join([*failed, *lines[-1:]] if code else [f"all {len(json.loads(cases.read_text())['run_cases'])} cases pass"]))
    count, wrong = leaves(ri2, scratch, snapshot, cases)
    print("\n".join(x[:900] for x in wrong) or f"all {count} stores hold what the rules leave")
    sys.exit(code or bool(wrong))
