"""Build a platform, or a federation on members already sealed, with one command (M8).

    python3 -I tools/build.py platform <platform folder> --workspace <dir> [--into <dir>] [--through <stage>] [--log <file>]
    python3 -I tools/build.py federation <federation folder> --workspace <dir> [--into <dir>] [--through <stage>] [--log <file>]

A domain builds from its rules: `tools/rules/generate.py` writes it, and `tools/rules/checks/seal_and_run.py` seals it
and runs its cases.

The workspace is the RI-2 root. It holds the machine repositories and the component cache `component_cache/`.
The build first builds the three machine repositories, unless `PGC_MACHINES_BUILT=1` says its caller
built and tested them already, as `conform.sh` does once before its streams run side by side.
The build seals snapshots into `<into>/snapshots` and writes records into `<into>/evidence`. `<into>`
is the workspace unless given. `--through <stage>` stops the build once that stage completes. `--log <file>`
appends one JSON line for each command the build runs: the time, the stage, the command, its exit
code, how long it ran, and the files it wrote, the snapshot it sealed and the record it made.

The build runs the existing tools in a fixed order and decides nothing of its own. Each tool still
decides what it decides. Every folder and file the build reads follows from the system's name and its dossier's
manifest. The build never scans a folder for candidates. Each generator prints one `wrote <path>` line per file, and a
proposal lists exactly those files.

A platform builds in five stages:

1. the seeds, from the platform ledger;
2. the platform's own lanes, from the seeds;
3. the genesis proposal, over the platform's registry and the shared one. The build leaves out
   each read operation and capability that the capability map says no answer implies, and the
   rest must match the map;
4. the platform's components: each `PBCS` the proposal lists names its crate, `implementation/<name>/`,
   and its `PERB` must bind the component the crate builds;
5. the genesis seal.

A federation seals one manifest version for each change of its dossier, each in three stages: the ledger, the profile and the
manifest it gives, and the seal.

A stage that refuses stops the build. The build names the stage and the cause:

- the designer's ledger, when a ledger check or a generator refuses the answers;
- a generator, when a generator crashes, whatever its stage;
- the baseline, when construction refuses the snapshot a proposal builds on;
- construction or a check, when construction refuses a proposal.

It prints each identity it seals. Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import time
import datetime
import fcntl


def leaves_of(root: dict) -> list:
    """Every leaf entry a snapshot root lists: each member's parts, then the projections (D41)."""
    return [leaf for m in root.get("members", []) for p in m["parts"] for leaf in p["leaves"]] + root.get("projections", [])
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
CATALOGS = TOOLS.parent / "catalogs"
LANE_MAP = CATALOGS / "PLATFORM_LANE_MAP.md"
CAPABILITY_MAP = CATALOGS / "CAPABILITY_MAP.md"
CAUSES = {
    "ledger": "the designer's ledger",
    "generator": "a generator",
    "baseline": "the baseline",
    "construction": "construction or a check",
}
sys.path[:0] = [str(TOOLS / "ledger"), str(TOOLS / "lanes"), str(TOOLS / "lib")]
import check_lanes  # noqa: E402
import ledger  # noqa: E402
import roles  # noqa: E402
import store as snapshot_store  # noqa: E402
import manifest  # noqa: E402


class Refused(Exception):
    pass


class Stopped(Exception):
    """The build completed the stage `--through` names."""


THROUGH: int | None = None
LOG: Path | None = None
SEQ = 0


def done(n: int) -> None:
    """Stage `n` is complete. Stop here if `--through` names it."""
    if THROUGH == n:
        raise Stopped(n)


def call(n: int, name: str, cmd: list, cwd: Path, env: dict | None = None) -> subprocess.CompletedProcess:
    """Run one command, and log it when `--log` names a file."""
    global SEQ
    argv = [str(c) for c in cmd]
    t = time.time()
    r = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, env=env or environment())
    if LOG is not None:
        SEQ += 1
        out = r.stdout + r.stderr
        line = {"at": datetime.datetime.fromtimestamp(t, datetime.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z"),
                "source": "build", "seq": SEQ, "stage": n, "name": name, "argv": argv, "cwd": str(cwd),
                "exit": r.returncode, "ms": round((time.time() - t) * 1000),
                "wrote": [str(f) for f in ((Path(cwd) / m).resolve() for m in re.findall(r"^wrote (\S+?):?(?: |$)", out, re.M)) if f.exists()],
                "sealed": re.findall(r"^sealed snapshot (\w+)", out, re.M),
                "record": re.findall(r"^(?:record|recorded) (\w+)", out, re.M),
                # a check's verdict on each thing it tried, such as each planted defect
                "report": re.findall(r"^(?:ok|FAIL)\s.*$", out, re.M)[:100]}
        with LOG.open("a") as f:
            f.write(json.dumps(line) + "\n")
    return r


def environment() -> dict:
    """The tools' environment: cargo on the path."""
    env = dict(os.environ)
    cargo = Path.home() / ".cargo" / "bin"
    if cargo.is_dir():
        env["PATH"] = f"{cargo}{os.pathsep}{env.get('PATH', '')}"
    return env


def stage(n: int, name: str, cmd: list, cwd: Path, cause: str, env: dict | None = None) -> str:
    """Run one command of a stage. Give its output, or refuse with the stage and its cause."""
    print(f"{n}. {name}", flush=True)
    r = call(n, name, cmd, cwd, env)
    out = r.stdout + r.stderr
    if r.returncode != 0:
        if "Traceback (most recent call last)" in out or ledger.DEFECT in out:
            cause = "generator"
        elif cause == "construction" and re.search(r"^refused: (the proposal names baseline |baseline \w+: |the proposal claims .*, and its baseline claims)", out, re.M):
            cause = "baseline"
        # a refused seal shows every refused candidate with its reasons; any other refusal, its last lines
        said = out.strip().splitlines()
        first = next((i for i, line in enumerate(said) if re.match(r"\s+refused \S+$", line)), None)
        tail = "\n".join(f"   {line}" for line in (said[first:] if first is not None else said[-12:]))
        raise Refused(f"refused at stage {n}, {name}: the cause is {CAUSES[cause]}\n{tail}")
    return out


def wrote(out: str, cwd: Path) -> list[str]:
    """The files a generator says it wrote, relative to `cwd`."""
    found = []
    for line in out.splitlines():
        m = re.match(r"wrote (\S+)$", line)
        if m and (cwd / m.group(1)).is_file():
            path = Path(m.group(1))
            found.append(str(path.relative_to(cwd) if path.is_absolute() else path))
    return list(dict.fromkeys(found))


def sealed(out: str, n: int, name: str) -> str:
    m = re.search(r"^sealed snapshot (\w+)", out, re.M)
    if not m:
        raise Refused(f"refused at stage {n}, {name}: construction reports no sealed snapshot\n{out}")
    return m.group(1)


def template_of(path: Path) -> Path:
    """The template a ledger names in its header."""
    m = re.search(r"template `[a-z_]+::([A-Z0-9_]+)`", path.read_text())
    if not m:
        raise Refused(f"refused: {path.name} names no template in its header")
    found = CATALOGS / f"{m.group(1)}.md"
    if not found.is_file():
        raise Refused(f"refused: {path.name} names the template {m.group(1)}, which {CATALOGS} lacks")
    return found


def listed(dossier: Path, read):
    """What the dossier's manifest gives (D62). Refuse a dossier whose manifest is missing or wrong."""
    try:
        return read(dossier)
    except manifest.ManifestError as e:
        raise Refused(f"refused: {e}") from None


def files(*paths: Path) -> None:
    for f in paths:
        if not f.is_file():
            raise Refused(f"refused: {f} is missing")


def wasm_env(crate: Path) -> dict:
    """Map the standard library's local paths back to /rustc/<commit>, as rustc does without rust-src,
    so every machine builds the same component digest."""
    env = environment()
    sysroot = call(0, "rustc sysroot", ["rustc", "--print", "sysroot"], crate, env).stdout.strip()
    version = call(0, "rustc version", ["rustc", "-vV"], crate, env).stdout
    commit = re.search(r"^commit-hash: (\S+)", version, re.M)
    if not sysroot or not commit:
        raise Refused(f"refused: rustc in {crate} gives no sysroot or commit hash")
    env["CARGO_TARGET_WASM32_UNKNOWN_UNKNOWN_RUSTFLAGS"] = f"--remap-path-prefix={sysroot}/lib/rustlib/src/rust=/rustc/{commit.group(1)}"
    return env


def build_component(n: int, crate: Path, cache: Path) -> tuple[Path, str]:
    """Compile one component crate. Put its component in the component store under its digest. Give the component's path and digest."""
    files(crate / "Cargo.toml")
    m = re.search(r'^name = "([^"]+)"', (crate / "Cargo.toml").read_text(), re.M)
    if not m:
        raise Refused(f"refused: {crate / 'Cargo.toml'} names no crate")
    cmd = ["cargo", "build", "-q", "--target", "wasm32-unknown-unknown", "--release"]
    target = crate / "target"
    # cargo links its output again on every build, so two builds of one crate at once take turns: each
    # holds the crate's lock until it has read its component
    target.mkdir(parents=True, exist_ok=True)
    with open(target / ".pgc-build.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        stage(n, f"build {crate.name}", cmd, crate, "construction", wasm_env(crate))
        wasm = target / "wasm32-unknown-unknown" / "release" / f"{m.group(1).replace('-', '_')}.wasm"
        data = wasm.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    cache.mkdir(parents=True, exist_ok=True)
    # copy beside, then rename: two builds that run at once never leave a half-written component
    part = cache / f".{digest}.{os.getpid()}.part"
    part.write_bytes(data)
    os.replace(part, cache / f"{digest}.wasm")
    return wasm, digest


def machines(workspace: Path) -> None:
    # a caller that built the machines once keeps builds that run side by side from relinking them
    # while another build runs one
    if os.environ.get("PGC_MACHINES_BUILT") == "1":
        return
    for repo in ("pgc-ri2-construction", "pgc-ri2-snapshot", "pgc-ri2-execution"):
        stage(0, f"build {repo}", ["cargo", "build", "--release", "-q"], workspace / repo, "construction")


def operator(folder: Path, into: Path, construct: Path) -> None:
    """The operator key of a platform whose profile asks for signed snapshots (A-7, A-15). The private
    key lives in `signer/`, beside the store and apart from `data/`, the folder a worker reads. Its
    public key lives in `data/keys/`. Both stay outside every repository, snapshot and record. The
    build makes the key the first time and keeps it. Construction and the runtime find each at its
    place, so nobody names one. A platform whose profile asks for no signature gets no key."""
    name = folder.name.upper()
    profile = folder / "registry" / "platform-policy" / "PLATFORM_PROFILE" / f"PPNP_{name}.yaml"
    if "signed_manifest_verified_by_every_node" not in profile.read_text():
        return
    new = not (into / "signer" / f"{folder.name}.key").exists()
    out = stage(5, "the operator key", [construct, "--operator-key", into, folder.name], folder, "construction")
    if new:
        print(out.strip().splitlines()[-1])


def reader(workspace: Path, into: Path) -> None:
    """Name the operator token and the evidence folder for every read through the inspector (SM-13,
    AI-18). The token lives in the store's `data/platform/operator.token`, outside every repository,
    snapshot and record, and only its owner can read it. The build writes it the first time, as it
    writes the operator key. `tools/lib/baseline.py` passes both to each read."""
    token = into / "data" / "platform" / "operator.token"
    if not token.exists():
        token.parent.mkdir(parents=True, exist_ok=True)
        r = call(0, "the operator token", [workspace / "pgc-ri2-snapshot" / "target" / "release" / "inspect", "--new-token", token], token.parent)
        if r.returncode != 0:
            raise Refused(f"refused: the inspector wrote no operator token: {(r.stdout + r.stderr).strip()}")
    os.environ["RI2_READER_TOKEN"] = str(token)
    os.environ["RI2_READER_EVIDENCE"] = str(into / "evidence")


def platform(folder: Path, workspace: Path, into: Path) -> tuple[str, str, dict]:
    """Build a platform. Give its name, its genesis identity and each platform component by capability.
    Two builds may share a store. So each takes the store's platform lock, and the platform's seeds, lanes,
    proposal, components and genesis seal build one at a time. Each build writes the same bytes."""
    import fcntl
    (into / "snapshots").mkdir(parents=True, exist_ok=True)
    with open(into / "snapshots" / ".platform.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return platform_locked(folder, workspace, into)


def platform_locked(folder: Path, workspace: Path, into: Path) -> tuple[str, str, dict]:
    """The platform build, under the store's platform lock."""
    name = folder.name.upper()
    dossier = folder / "dossier"
    led, dec = listed(dossier, lambda d: manifest.ledger_of(d, 0)), listed(dossier, manifest.decisions_of)
    files(led, dec)
    seeds = dossier / "seeds"
    construct = workspace / "pgc-ri2-construction" / "target" / "release" / "construct"
    py = [sys.executable, "-I"]

    print(f"platform {folder.name}")
    stage(1, "declare", py + [TOOLS / "ledger" / "check_ledger.py", "complete", template_of(led), led, dec], folder, "ledger")
    stage(1, "seeds", py + [TOOLS / "ledger" / "ledger_to_seeds.py", template_of(led), led, dec, seeds], folder, "ledger")
    done(1)
    stage(2, "lanes", py + [TOOLS / "lanes" / "seeds_to_platform_lanes.py", seeds / f"SEED_POLICY_{name}.yaml",
                            seeds / f"SEED_BEHAVIOR_{name}.yaml", seeds / f"SEED_BINDING_{name}.yaml", LANE_MAP, folder / "registry",
                            folder.parent.parent / "registry"], folder, "ledger")
    done(2)
    proposal = f"construction_proposals/GENESIS_{name}.yaml"
    # builds run side by side over one platform folder, so each drafts under a name of its own
    draft = f"construction_proposals/.{os.getpid()}_GENESIS_{name}.yaml"
    try:
        stage(3, "genesis proposal", py + [TOOLS / "proposal" / "registry_to_proposal.py", "registry", f"GENESIS_{name}",
                                           f"platform::PPNP_{name}", roles.proposer(folder / "registry", "platform"), draft, "--shared", "../../registry",
                                           "--name", f"{folder.name}.0"],
              folder, "generator")
        # The capability map works out the read operations and capabilities, and nobody chooses them. The
        # draft lists every one the registry holds, so the build leaves out each one no answer implies.
        implied = [sys.executable, "-I", TOOLS / "ledger" / "check_capabilities.py", led, CAPABILITY_MAP]
        r = call(3, "the capability map, drafted", [*implied, draft], folder)
        extra = re.findall(r"^  EXTRA   (\S+)  ", r.stdout, re.M)
        text = (folder / draft).read_text()
    finally:
        (folder / draft).unlink(missing_ok=True)
    # a capability left out takes its realization binding with it (D41)
    for ident in extra + [i.replace("::PBCS_", "::PERB_", 1) for i in extra if "::PBCS_" in i]:
        text = re.sub(rf"^\s*- \{{identity: {re.escape(ident)}, .*\n", "", text, flags=re.M)
    if extra:
        print(f"3. left out, as no answer implies them: {', '.join(extra)}")
    ledger.put(folder / proposal, text)
    stage(3, "the capability map", [*implied, proposal], folder, "ledger")
    done(3)
    capabilities = re.findall(r"\{identity: \w+::PBCS_(\w+),", (folder / proposal).read_text())
    def binding(c: str) -> str:
        path = folder / "registry" / "platform-binding" / "PLATFORM_REALIZATION_BINDING" / f"PERB_{c}.md"
        return path.read_text() if path.is_file() else ""
    # the runtime provides a door whose binding names a machine, such as the condition evaluator, so
    # that door has no component to build
    cache = {c: build_component(4, folder / "implementation" / c.lower(), workspace / "component_cache")
             for c in capabilities if not re.search(r"^    machine: \w+$", binding(c), re.M)}
    for c, (_, d) in cache.items():
        bound = re.search(r"^    digest: ([0-9a-f]{64})$", binding(c), re.M)
        if not bound or bound.group(1) != d:
            raise Refused(f"refused at stage 4: platform::PERB_{c} binds {bound.group(1) if bound else 'no component'}, and its crate builds {d}")
    done(4)
    operator(folder, into, construct)
    out = stage(5, "genesis seal", [construct, proposal, "--seal", into / "snapshots", "--evidence", into / "evidence", "--components", workspace / "component_cache"],
                folder, "construction")
    genesis = sealed(out, 5, "genesis seal")
    print(f"genesis {genesis}")
    for c, (_, d) in cache.items():
        print(f"component {d} platform::PBCS_{c}")
    done(5)
    return name, genesis, cache


def where(store_dir: Path, identity: str) -> Path:
    """The folder of the snapshot an identity names, through the store's names index (D42)."""
    try:
        return snapshot_store.where(store_dir, identity)
    except FileNotFoundError as e:
        raise Refused(f"refused: {e}") from None


def changed_from(snapshot: Path, folder: Path, listed: list[str]) -> list[str]:
    """The files whose block differs from the leaf of the same identity in `snapshot`, or that it
    lacks. The leaf sits with the nearest release down the snapshot's chain that keeps it."""
    by_name = {leaf["name"]: leaf for leaf in leaves_of(json.loads((snapshot / "root.json").read_bytes())) if leaf["type"] == "artifact"}
    out = []
    for f in listed:
        b = check_lanes.read_block(check_lanes.blocks_in(folder / f)[0])
        leaf = by_name.get(b["envelope"]["identity"])
        held = leaf_file(snapshot, leaf) if leaf else None
        if held is None or json.loads(held.read_text()) != b:
            out.append(f)
    return out


leaf_file = snapshot_store.leaf_file


def federation(folder: Path, workspace: Path, into: Path) -> str:
    """Build a federation on members already sealed in the store, and give its head manifest's identity.
    Each change of the federation's dossier seals one manifest version, in order: `CR_<n>` seals
    `<federation>.<n>@<platform>.0:manifest`. Each change builds in three stages:

    1. declare: for a change after the first, its diff applied to the full ledger before it; then the
       federation ledger checks clean;
    2. derive: the profile and the manifest, from the ledger and the store's names index;
    3. seal: the manifest's proposal, then acceptance. Version 0 seals on the genesis of the platform
       F-1 names. Version `n` seals on version `n-1`'s manifest, which its diff names (F5), and lists
       only what changed.

    It builds no platform and no domain. Each member is a release the store already holds. A member
    joins when a version lists it, and leaves when a later version no longer does. Each earlier version
    stays in the store, accepted."""
    name = folder.name.upper()
    dossier = folder / "dossier"
    entries = listed(dossier, manifest.read)["changes"]
    dec = listed(dossier, manifest.decisions_of)
    first = dossier / entries[0]["ledger"]
    files(first, dec)
    answers = {q: (ledger.read_yaml(v["raw"]) if v["raw"] is not None else None) for q, v in ledger.questions(first).items()}
    profile = (answers.get("F-1") or {}).get("platform", "")
    if not profile.startswith("platform::PPNP_"):
        raise Refused(f"refused at stage 1: F-1 names no platform profile, so the federation has no genesis to seal against")
    pname = profile.split("PPNP_", 1)[1].lower()
    proposer = roles.proposer(workspace / "pgc-ri2-platforms" / "platforms" / pname / "registry", "federation")
    snaps, evidence = into / "snapshots", into / "evidence"
    names = {e["name"]: e["identity"] for e in snapshot_store.index(snaps)} if (snaps / snapshot_store.INDEX).is_file() else {}
    genesis = names.get(f"{pname}.0:binding")
    if genesis is None:
        raise Refused(f"refused at stage 1: the store {snaps} holds no genesis {pname}.0:binding. Build the platform and the members first")
    inspect = workspace / "pgc-ri2-snapshot" / "target" / "release" / "inspect"
    construct = workspace / "pgc-ri2-construction" / "target" / "release" / "construct"
    py = [sys.executable, "-I"]
    sealed_id = genesis
    for entry in entries:
        n, led = entry["cr"], dossier / entry["ledger"]
        print(f"federation {folder.name}, change {n}")
        baseline = genesis
        if n > 0:
            change, before = dossier / entry["diff"], dossier / entries[n - 1]["ledger"]
            files(change, before)
            stage(1, "the change", py + [TOOLS / "ledger" / "diff_to_ledger.py", before, change, led], folder, "ledger")
            baseline = ledger.diff_of(change)["baseline"]
            if baseline != sealed_id:
                raise Refused(f"refused at stage 1: {change.name} builds on {baseline}, and version {n - 1} of {folder.name} is {sealed_id}. "
                              f"Point it at that version: check_ledger.py rebase {change.name} {before.name} {sealed_id}")
        stage(1, "declare", py + [TOOLS / "ledger" / "check_ledger.py", "complete", template_of(led), led, dec], folder, "ledger")
        done(1)
        out = stage(2, "the profile and the manifest", py + [TOOLS / "lanes" / "ledger_to_federation.py", template_of(led), led, dec,
                                                             folder / "registry", inspect, where(snaps, genesis), snaps], folder, "generator")
        made = wrote(out, folder)
        if n > 0:
            made = changed_from(where(snaps, baseline), folder, made)
            if not made:
                raise Refused(f"refused at stage 2: change {n} of {folder.name} changes neither the profile nor the manifest")
        done(2)
        proposal = f"construction_proposals/{name}.yaml"
        release = f"{folder.name}.{n}@{pname}.0"
        stage(3, "the proposal", py + [TOOLS / "proposal" / "registry_to_proposal.py", "registry", name, profile, proposer, proposal,
                                       "--name", release, "--baseline", baseline, *made], folder, "generator")
        out = stage(3, "the seal", [construct, proposal, "--snapshots", snaps, "--seal", snaps, "--evidence", evidence,
                                    "--components", workspace / "component_cache"], folder, "construction")
        sealed_id = sealed(out, 3, "the seal")
        stage(3, "acceptance", [construct, "--accept", where(snaps, sealed_id)], folder, "construction")
        # construction counts the members' authorities: one makes a composition, two or more a federation
        for line in out.splitlines():
            if " composes its members under " in line:
                print(line.strip())
        print(f"manifest {sealed_id}")
        print(f"named {release}:manifest")
        done(3)
    return sealed_id


def main(argv: list[str]) -> int:
    a = list(argv[1:])
    flags = {}
    for flag in ("--workspace", "--into", "--through", "--log"):
        if flag in a:
            i = a.index(flag)
            if i + 1 >= len(a):
                print(__doc__)
                return 2
            flags[flag] = a[i + 1]
            del a[i:i + 2]
    if len(a) != 2 or a[0] not in ("platform", "federation") or "--workspace" not in flags or not flags.get("--through", "0").isdigit():
        print(__doc__)
        return 2
    workspace = Path(flags["--workspace"]).resolve()
    global THROUGH, LOG
    THROUGH = int(flags["--through"]) if "--through" in flags else None
    LOG = Path(flags["--log"]).resolve() if "--log" in flags else None
    into = Path(flags.get("--into", workspace)).resolve()
    try:
        machines(workspace)
        reader(workspace, into)
        {"platform": platform, "federation": federation}[a[0]](Path(a[1]).resolve(), workspace, into)
        return 0
    except Stopped as s:
        print(f"\nstopped after stage {s.args[0]}")
        return 0
    except Refused as r:
        print(r)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
