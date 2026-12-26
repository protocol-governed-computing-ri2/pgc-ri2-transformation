"""Build a platform, or a domain on its platform, with one command (M8).

    python3 -I tools/build.py platform <platform folder> --workspace <dir> [--into <dir>] [--through <stage>] [--log <file>]
    python3 -I tools/build.py domain <domain folder> --platform <platform folder> --workspace <dir> [--into <dir>] [--fuel <units>] [--package <dir>]
        [--change <CR_n_DIFF file> --predecessor <release folder> [--scratch <dir>]] [--through <stage>] [--log <file>]
    python3 -I tools/build.py federation <federation folder> --workspace <dir> [--into <dir>] [--log <file>]

The workspace is the RI-2 root. It holds the machine repositories and the component cache `component_cache/`.
The build first builds the three machine repositories, unless `PGC_MACHINES_BUILT=1` says its caller
built and tested them already, as `conform.sh` does once before its streams run side by side.
The build seals snapshots into `<into>/snapshots` and writes records into `<into>/evidence`. `<into>`
is the workspace unless given. `--fuel` bounds each component run in the checks and the run cases,
and is 1000000000 unless given. `--through <stage>` stops the build once that stage completes: a platform
stage for a platform, a domain stage for a domain, whose platform still builds in full. `--log <file>`
appends one JSON line for each command the build runs: the time, the stage, the command, its exit
code, how long it ran, and the files it wrote, the snapshot it sealed and the record it made.

The build runs the existing tools in a fixed order and decides nothing of its own. Each tool still
decides what it decides. Every folder and file the build reads follows from a system's name:
`dossier/CR_0_FULL_<TYPE>_LEDGER_<NAME>.md`, `implementation/<capability>/`,
`verification/RUN_CASES_<NAME>.json` and so on. The build never scans a folder for candidates.
Each generator prints one `wrote <path>` line per file, and a proposal lists exactly those files.

A platform builds in five stages:

1. the seeds, from the platform ledger;
2. the platform's own lanes, from the seeds;
3. the genesis proposal, over the platform's registry and the shared one. The build leaves out
   each read operation and capability that the capability map says no answer implies, and the
   rest must match the map;
4. the platform's components: each `PBCS` the proposal lists names its crate, `implementation/<name>/`,
   and its `PERB` must bind the component the crate builds;
5. the genesis seal.

A domain builds its platform first, and gets its secret when the platform offers the keyed-hash
door (C14). Then it builds in seven stages:

1. declare: the ledger checks clean under the declared ledger laws and the kind definitions the
   genesis admits;
2. derive: the semantic model, the policy, the generated components, the behavior without
   bindings and the run cases;
3. the policy proposal and its seal, on the genesis;
4. the behavior proposal and its seal, on the policy;
5. realize: each M-1 capability names its crate, `implementation/<capability>/`. The build compiles
   it, puts the component in `component_cache/` under its digest, and checks it against the sealed behavior. A
   transform is checked against the run cases. A planted defect of the run cases that names the
   transform's outcome needs its planted component, `PLANTED_<OUTCOME>.json`, built with its feature.
   A side effect is checked against its `INPUT_SETS.json`, with the platform component each of its
   `imports` names;
6. bind: the grant sets (`DEGS`), and the realization bindings (`DERB`) from the
   passing check records, then their proposal and seal, on the behavior. Every domain seals a
   binding, since every workflow starts only through a grant;
7. run: the run cases against the executable snapshot, then the derivation record;
8. with `--package <dir>`, the release package (`tools/release/snapshot_to_package.py`): the chain of seals,
   the dossier, the run cases, the derivation record, and the record of each
   seal, check and run, into `<dir>/<release identity>/`.

**A change request builds on the release before it** (P5, `design/4a_design_dossier_process.md` §6). With
`--change dossier/CR_<n>_DIFF_<NAME>.md` and `--predecessor <release folder>`, the build applies the
change to `dossier/CR_<n-1>_FULL_…` with `diff_to_ledger.py`, and writes `dossier/CR_<n>_FULL_…`,
which nobody edits. It works from that ledger. The change names its baseline, and the predecessor
release must release the same domain with that snapshot as its head. The policy then seals on that
head, and each of the three proposals lists only the artifacts whose canonical form differs from
the snapshot it builds on. A change to the policy may refuse the predecessor's behavior, so a policy
proposal that changes anything also removes every behavior and binding artifact of the domain, and
the behavior proposal lists them all again. An artifact of the domain that the ledger no longer gives
goes in the policy proposal's `removes` when it is policy, and in the behavior proposal's otherwise.
A lane with nothing to change or remove seals nothing. The package names the predecessor release.

**Every change equals a build from scratch** (D57). Before it packages a change, the build seals
the change's full ledger from scratch, in a temporary store of its own, and compares the two
executable snapshots. Their roots may differ only in `name` and `provenance`, which hold the chain.
Any other difference refuses the change, naming each leaf that differs. `--scratch <dir>` builds
into that new folder and keeps it, for checks that need a full build of the change's ledger, such
as a domain's behavior defects. A domain specified by a
signed CR has its `CR_<n>_FULL_…` projected from the CR, and the build refuses a diff that applies
to anything else.

A stage that refuses stops the build. The build names the stage and the cause:

- the designer's ledger, when a ledger check or a generator refuses the answers;
- a generator, when a generator crashes, whatever its stage;
- the baseline, when construction refuses the snapshot a proposal builds on;
- construction or a check, when construction refuses a proposal, or a component fails its checks.

It prints each identity it seals, each check record, the run record and the derivation's verdict.
Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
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
LEDGER_LAWS = CATALOGS / "DOMAIN_LEDGER_LAWS.md"
FUEL = "1000000000"
CAUSES = {
    "ledger": "the designer's ledger",
    "generator": "a generator",
    "baseline": "the baseline",
    "construction": "construction or a check",
}
sys.path[:0] = [str(TOOLS / "ledger"), str(TOOLS / "lanes"), str(TOOLS / "lib")]
import check_lanes  # noqa: E402
import ledger  # noqa: E402
import store as snapshot_store  # noqa: E402
import manifest  # noqa: E402


def requests_of(verification: Path, name: str) -> Path:
    """The case requests a domain's CR restates its run cases as (D-47)."""
    return verification / f"CASE_REQUESTS_{name}.md"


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


def behind(out: str, proposal: Path) -> list[str]:
    """For each candidate construction refuses, the ledger questions its provenance names."""
    refused = set(re.findall(r"^\s+refused (\S+)$", out, re.M))
    lines = []
    for c in check_lanes.read_block(check_lanes.blocks_in(proposal)[0])["candidates"]:
        f = proposal.parent / c["file"]
        if f.name not in refused:
            continue
        block = check_lanes.read_block(check_lanes.blocks_in(f)[0])
        answers = (block.get("declaration", {}).get("provenance") or {}).get("answers") or []
        questions = list(dict.fromkeys(a["question"] for a in answers))
        if questions:
            lines.append(f"{c['identity']} comes from the ledger answers to {', '.join(questions)}")
    return lines


def stage(n: int, name: str, cmd: list, cwd: Path, cause: str, env: dict | None = None,
          proposal: Path | None = None) -> str:
    """Run one command of a stage. Give its output, or refuse with the stage and its cause. A refused
    seal also names the ledger questions behind each refused candidate."""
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
        origin = "".join(f"\n{line}" for line in behind(out, proposal)) if proposal and cause == "construction" else ""
        raise Refused(f"refused at stage {n}, {name}: the cause is {CAUSES[cause]}{origin}\n{tail}")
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


def record(out: str) -> str:
    m = re.findall(r"^record (\w+)", out, re.M)
    if not m:
        raise Refused(f"refused: the tool reports no record\n{out}")
    return m[-1]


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


def word(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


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


def build_component(n: int, crate: Path, cache: Path | None, feature: str | None = None) -> tuple[Path, str]:
    """Compile one component crate. Put its component in the component store under its digest, unless it is
    a planted component. Give the component's path and digest."""
    files(crate / "Cargo.toml")
    m = re.search(r'^name = "([^"]+)"', (crate / "Cargo.toml").read_text(), re.M)
    if not m:
        raise Refused(f"refused: {crate / 'Cargo.toml'} names no crate")
    cmd = ["cargo", "build", "-q", "--target", "wasm32-unknown-unknown", "--release"]
    target = crate / "target"
    if feature:
        cmd += ["--features", feature, "--target-dir", f"target/{feature}"]
        target = target / feature
    # cargo links its output again on every build, so two builds of one crate at once take turns: each
    # holds the crate's lock until it has read its component
    target.mkdir(parents=True, exist_ok=True)
    with open(target / ".pgc-build.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        stage(n, f"build {crate.name}" + (f", planted {feature}" if feature else ""), cmd, crate, "construction", wasm_env(crate))
        wasm = target / "wasm32-unknown-unknown" / "release" / f"{m.group(1).replace('-', '_')}.wasm"
        data = wasm.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if cache is not None:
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


def operator(folder: Path, into: Path, construct: Path) -> tuple[list, list]:
    """The operator key of a platform whose profile asks for signed snapshots (A-7, A-15): give the
    arguments that sign each seal and those that verify each snapshot a node opens. The key lives in
    the store's `data/keys/`, outside every repository, snapshot and record. The build makes it the
    first time, and a platform whose profile asks for no signature gets no key."""
    name = folder.name.upper()
    profile = folder / "registry" / "platform-policy" / "PLATFORM_PROFILE" / f"PPNP_{name}.yaml"
    if "signed_manifest_verified_by_every_node" not in profile.read_text():
        return [], []
    base = into / "data" / "keys" / folder.name
    if not base.with_suffix(".key").exists():
        out = stage(5, "the operator key", [construct, "--keygen", base], folder, "construction")
        print(out.strip().splitlines()[-1])
    return ["--sign", base.with_suffix(".key")], ["--trust", base.with_suffix(".pub")]


def secret(folder: Path, into: Path, platform_modules: dict) -> None:
    """The domain's secret, on a platform that offers the keyed-hash door (C14-1, C14-2). It lives in
    the store's `data/platform/secrets/<domain>.secret`, outside every repository, snapshot, ledger, request,
    record and evidence, and only its owner can read it. The build makes it the first time, as it
    makes the operator token: 32 random bytes as 64 lowercase hex characters. The runtime hands it to
    the host, never to a component."""
    if "KEYED_HASH" not in platform_modules:
        return
    path = into / "data" / "platform" / "secrets" / f"{folder.name}.secret"
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(secrets.token_hex(32))
    print(f"wrote the domain's secret, {path}")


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


def platform(folder: Path, workspace: Path, into: Path) -> tuple[str, str, dict, list, list]:
    """Build a platform. Give its name, its genesis identity, each platform component by capability,
    and the arguments that sign and verify its snapshots. Builds may run at once, as conform.sh's
    streams do, and each domain build builds its platform first. So each takes the store's platform
    lock, and the platform's seeds, lanes, proposal, components and genesis seal build one at a time.
    Each build writes the same bytes."""
    import fcntl
    (into / "snapshots").mkdir(parents=True, exist_ok=True)
    with open(into / "snapshots" / ".platform.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return platform_locked(folder, workspace, into)


def platform_locked(folder: Path, workspace: Path, into: Path) -> tuple[str, str, dict, list, list]:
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
                                           f"platform::PPNP_{name}", "platform_architect", draft, "--shared", "../../registry",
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
    sign, trust = operator(folder, into, construct)
    out = stage(5, "genesis seal", [construct, proposal, "--seal", into / "snapshots", "--evidence", into / "evidence", "--components", workspace / "component_cache", *sign],
                folder, "construction")
    genesis = sealed(out, 5, "genesis seal")
    print(f"genesis {genesis}")
    for c, (_, d) in cache.items():
        print(f"component {d} platform::PBCS_{c}")
    done(5)
    return name, genesis, cache, sign, trust


def where(store_dir: Path, identity: str) -> Path:
    """The folder of the snapshot an identity names, through the store's names index (D42)."""
    try:
        return snapshot_store.where(store_dir, identity)
    except FileNotFoundError as e:
        raise Refused(f"refused: {e}") from None


def block(path: Path) -> dict:
    """The machine block of a generated `.yaml` file: everything after its comment line."""
    return ledger.read_yaml("\n".join(line for line in path.read_text().splitlines() if not line.startswith("#")))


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


def domain(folder: Path, platform_folder: Path, workspace: Path, into: Path, fuel: str, package: Path | None = None,
           change: Path | None = None, predecessor: Path | None = None, full: Path | None = None,
           scratch: Path | None = None) -> str:
    """Build a domain, and give its executable snapshot. `full` names the full ledger to build from
    instead of `CR_0`'s; the from-scratch build of a change gives it (D57)."""
    global THROUGH
    through, THROUGH = THROUGH, None
    pname, genesis, platform_modules, sign, trust = platform(platform_folder, workspace, into)
    THROUGH = through
    secret(folder, into, platform_modules)
    name = folder.name.upper()
    dossier, verification = folder / "dossier", folder / "verification"
    led, dec = full or listed(dossier, lambda d: manifest.ledger_of(d, 0)), listed(dossier, manifest.decisions_of)
    files(led, dec)
    start = genesis
    # the release this build seals (D42): its change request's number, 0 for the full ledger and n for
    # CR_n, whether or not it packages. The platform stays at release 0 until a platform has releases.
    number = 0
    if change is not None:
        # the change request applies to the full ledger before it, and builds on the predecessor's head;
        # the dossier's manifest says which change request the diff is, and which ledgers it joins (D62)
        entries = listed(dossier, manifest.read)["changes"]
        entry = next((c for c in entries if c.get("diff") and (dossier / c["diff"]).resolve() == change.resolve()), None)
        if entry is None:
            raise Refused(f"refused: {change} is no change request the manifest of {dossier} lists")
        n = entry["cr"]
        before, led = dossier / entries[n - 1]["ledger"], dossier / entry["ledger"]
        files(before, change, predecessor / "release.json")
        print(f"\ndomain {folder.name}, change request {n}")
        # a domain specified by a signed CR has its full ledger projected from the CR (D57)
        signed = bool(entry.get("request"))
        if signed:
            files(led)
        projected = led.read_bytes() if signed else None
        stage(1, "the change request", [sys.executable, "-I", TOOLS / "ledger" / "diff_to_ledger.py", before, change, led], folder, "ledger")
        if signed and led.read_bytes() != projected:
            raise Refused(f"refused at stage 1: {change.name} applies to a full ledger that differs from {led.name}, "
                          f"which the signed CR_{n} projects. Project CR_{n} again with package_to_ledger.py")
        prev = json.loads((predecessor / "release.json").read_text())
        number = n
        if int(prev["name"].split("@")[0].rsplit(".", 1)[1]) != n - 1:
            raise Refused(f"refused: {change.name} is change request {n}, and its predecessor {predecessor.name} is release {prev['name']}, not {n - 1}")
        start = ledger.diff_of(change)["baseline"]
        if prev.get("system") != folder.name or prev.get("head") != start:
            raise Refused(f"refused: {change.name} builds on {start}, and the release {predecessor.name} releases {prev.get('system')} with head {prev.get('head')}. "
                          f"After a platform change, point it at the release: check_ledger.py rebase {change.name} {before.name} <release>")
    release = f"{folder.name}.{number}@{platform_folder.name}.0"
    template = template_of(led)
    answers = {q: (ledger.read_yaml(v["raw"]) if v["raw"] is not None else None) for q, v in ledger.questions(led).items()}
    run_cases = verification / f"RUN_CASES_{name}.json"
    requests = verification / f"CASE_REQUESTS_{name}.md"
    keeps_records = bool(answers.get("C-1"))
    # a domain that keeps records restates its cases, and so does one whose cases name a role
    restated = keeps_records or requests.is_file()
    profile = f"platform::PPNP_{pname}"
    snaps, evidence, cache = into / "snapshots", into / "evidence", workspace / "component_cache"
    inspect = workspace / "pgc-ri2-snapshot" / "target" / "release" / "inspect"
    construct = workspace / "pgc-ri2-construction" / "target" / "release" / "construct"
    x = workspace / "pgc-ri2-execution" / "target" / "release"
    gen = lambda tool: [sys.executable, "-I", TOOLS / "lanes" / tool]  # noqa: E731
    lt = [template, led, dec]
    base = [inspect, where(snaps, genesis)]

    if change is None:
        print(f"\ndomain {folder.name}")
    # 1. the signed change request: the full ledger, the decision log and the case requests must be
    # what the CR projects now, so a build never trusts a stale projection (H13)
    if change is None and full is None:
        signed_cr = next((c for c in listed(dossier, manifest.read)["changes"] if c.get("cr") == 0 and c.get("request")), None)
        if signed_cr is not None:
            with tempfile.TemporaryDirectory() as tmp:
                stage(1, "the signed change request", [sys.executable, "-I", TOOLS / "change_request" / "package_to_ledger.py",
                                                         dossier / signed_cr["request"], TOOLS.parent, tmp], folder, "ledger")
                for f in (led, dec, requests_of(verification, name)):
                    made = Path(tmp) / f.name
                    if f.is_file() != made.is_file() or (f.is_file() and made.read_bytes() != f.read_bytes()):
                        raise Refused(f"refused at stage 1, the signed change request: {f.name} differs from what {signed_cr['request']} projects. "
                                      "Project the CR again with package_to_ledger.py")
    # 1. the owner's approval: each signed change request up to this release carries the approval of
    # the ledger's owner, of the package its request composes to now
    if full is None:
        owner = word(str((answers.get("B-1") or {}).get("owner", "")).removeprefix("the "))
        for c in listed(dossier, manifest.read)["changes"][:number + 1]:
            if not c.get("request"):
                continue
            a = c.get("approval")
            if not a:
                raise Refused(f"refused at stage 1, the owner's approval: change request {c['cr']} carries no approval. "
                              f"The owner approves it: package_to_ledger.py {c['request']} <transformation> --approve <owner>")
            if word(str(a["by"]).removeprefix("the ")) != owner:
                raise Refused(f"refused at stage 1, the owner's approval: change request {c['cr']} is approved by {a['by']}, "
                              f"and the ledger's owner is {owner}")
            said = call(1, "the owner's approval", [sys.executable, "-I", TOOLS / "change_request" / "package_to_ledger.py",
                                                     dossier / c["request"], TOOLS.parent, "--digest"], folder, environment()).stdout
            now = re.search(r"^package ([0-9a-f]{64})$", said, re.M)
            if not now or now.group(1) != a["package"]:
                raise Refused(f"refused at stage 1, the owner's approval: the owner approved package {a['package'][:12]}… of change request "
                              f"{c['cr']}, and {c['request']} now composes to {now.group(1)[:12] if now else 'nothing'}…")
    # 1. declare: the ledger, under the kind definitions and the model rules the genesis admits
    proposals = platform_folder / "construction_proposals"
    genesis_proposal = (proposals / f"GENESIS_{pname}.yaml").read_text()
    contracts = [(proposals / f).resolve() for f in re.findall(r"file: (\S+/(?:KIND_DEFINITION/PPKD_\w+|PLATFORM_CONSTITUTION/PPCN_MODEL_RULES)\.md)", genesis_proposal)]
    stage(1, "declare", [sys.executable, "-I", TOOLS / "ledger" / "check_ledger.py", "check", *lt, "--laws", *contracts, LEDGER_LAWS],
          folder, "ledger")
    done(1)

    # 2. derive
    written = []
    written += wrote(stage(2, "the semantic model", gen("ledger_to_models.py") + lt + ["registry"] + base, folder, "ledger"), folder)
    written += wrote(stage(2, "the policy", gen("ledger_to_policy.py") + lt + ["registry"] + base, folder, "ledger"), folder)
    if keeps_records or answers.get("C-6"):
        stage(2, "the side-effect components", gen("ledger_to_components.py") + lt + ["implementation"] + base, folder, "ledger")
    written += wrote(stage(2, "the behavior, without bindings", gen("ledger_to_behavior.py") + lt + ["registry"] + base
                           + ["--before-checks"], folder, "ledger"), folder)
    stage(2, "the run cases", gen("ledger_to_run_cases.py") + lt + ["registry", run_cases.relative_to(folder)]
          + (["--requests", requests.relative_to(folder)] if restated else []), folder, "ledger")
    policy = sorted({f for f in written if f.startswith("registry/domain-policy/")})
    behavior = sorted({f for f in written if f.startswith("registry/domain-behavior/")})
    done(2)

    seal_records: list[str] = []

    def seal(n: int, kind: str, baseline: str, listed: list[str], removes: list[str] = ()) -> str:
        # a change lists only what differs from the snapshot it builds on, and seals nothing when
        # nothing differs and nothing goes
        if change is not None:
            listed = changed_from(where(snaps, baseline), folder, listed)
            print(f"{n}. the {kind} changes {len(listed)} artifacts" + (f" and removes {len(removes)}" if removes else ""))
            if not listed and not removes:
                return baseline
        proposal = f"construction_proposals/{name}_{kind.upper()}.yaml"
        stage(n, f"the {kind} proposal", [sys.executable, "-I", TOOLS / "proposal" / "registry_to_proposal.py"] + ["registry", f"{name}_{kind.upper()}", profile,
              ledger.DOMAIN_PROPOSER, proposal, "--name", release, "--baseline", baseline, *listed, *(["--removes", *removes] if removes else [])],
              folder, "generator")
        out = stage(n, f"the {kind} seal", [construct, proposal, "--snapshots", snaps, "--seal", snaps, "--evidence", evidence, "--components", cache, *sign],
                    folder, "construction", proposal=folder / proposal)
        identity = sealed(out, n, f"the {kind} seal")
        recorded = re.findall(r"^recorded (\w+)", out, re.M)
        if not recorded:
            raise Refused(f"refused at stage {n}, the {kind} seal: construction reports no record")
        seal_records.append(recorded[-1])
        print(f"{kind} {identity}")
        return identity

    # what a change removes: each artifact of the domain its baseline holds that the ledger no longer
    # gives, counting the binding M-1 still asks for. Each goes in its own lane's proposal, or in an
    # earlier one: a seal takes its name from the first part it changes, so a behavior proposal that
    # removed policy would take the policy seal's name (SU-8, D42)
    gone: list[str] = []
    if change is not None:
        made = {check_lanes.read_block(check_lanes.blocks_in(folder / f)[0])["envelope"]["identity"] for f in written}
        made |= {f"{folder.name}::DERB_{word(item['capability']).upper()}" for item in answers.get("M-1") or []}
        held = leaves_of(json.loads((where(snaps, start) / "root.json").read_text()))
        gone = sorted(l["name"] for l in held if l["type"] == "artifact" and l["name"].startswith(f"{folder.name}::") and l["name"] not in made)

    # a change to the policy may refuse the predecessor's behavior, which the head still holds. So the
    # policy proposal removes every behavior and binding artifact of the domain, and the behavior
    # proposal lists them all again. Policy never names behavior (GO-5), so nothing refers to what goes
    reset: list[str] = []
    gone_policy = [g for g in gone if g.split("::", 1)[1].startswith("DP")]
    if change is not None and (gone_policy or changed_from(where(snaps, start), folder, policy)):
        reset = sorted(l["name"] for l in held if l["type"] == "artifact" and l["name"].startswith(f"{folder.name}::")
                       and not l["name"].split("::", 1)[1].startswith("DP"))

    # 3 and 4: policy on the genesis, or on the predecessor's head, then behavior on the policy
    p = seal(3, "policy", start, policy, sorted(reset + gone_policy))
    done(3)
    s = seal(4, "behavior", p, behavior, [g for g in gone if g not in reset and g not in gone_policy])
    # once sealed, a removed artifact's generated file goes too: nothing generates it any more
    kinds = {l["name"]: l["kind"] for l in leaves_of(json.loads((where(snaps, start) / "root.json").read_text())) if l["type"] == "artifact"} if gone else {}
    for ident in gone:
        nm = ident.split("::")[1]
        f = folder / "registry" / {"DP": "domain-policy", "DB": "domain-behavior", "DE": "domain-binding"}[nm[:2]] / kinds[ident].upper() / f"{nm}.yaml"
        # a registry generated after the removal never held the file, which is the state this wants
        if f.is_file():
            f.unlink()
            print(f"4. removed {f.relative_to(folder)}")
    done(4)

    # 5. realize: build and check each component the machine binds
    cases = json.loads(run_cases.read_text())
    checks = []
    for item in answers.get("M-1") or []:
        cap = word(item["capability"])
        crate = folder / "implementation" / cap
        transform = folder / f"registry/domain-behavior/TRANSFORM/DBCT_{cap.upper()}.yaml"
        effect = folder / f"registry/domain-behavior/SIDE_EFFECT/DBCS_{cap.upper()}.yaml"
        is_transform = transform.is_file()
        artifact = transform if is_transform else effect
        files(artifact)
        decl = block(artifact)
        component = decl["envelope"]["identity"]
        realizes = decl["declaration"]["realizes"]
        workflows = [f for f in behavior if "/ATOMIC_WORKFLOW/" in f and re.search(rf"\bcontract: {re.escape(realizes)}\b", (folder / f).read_text())]
        if len(workflows) != 1:
            raise Refused(f"refused at stage 5: {len(workflows)} workflows run {realizes}, and the check needs one")
        workflow = block(folder / workflows[0])["envelope"]["identity"]
        wasm, _ = build_component(5, crate, cache)
        extra = []
        if is_transform:
            planted = [d for d in cases.get("planted_defects", []) if d.get("kind") == "capability_outcome" and d.get("in") == component]
            if len(planted) > 1:
                raise Refused(f"refused at stage 5: {component} has {len(planted)} planted outcomes, and a check takes one")
            for d in planted:
                pfile = crate / f"PLANTED_{d['outcome'].upper()}.json"
                files(pfile)
                pwasm, _ = build_component(5, crate, None, json.loads(pfile.read_text())["feature"])
                extra = ["--planted", pfile, pwasm]
        else:
            # the component check runs the side effect beside the component of the one door it uses
            uses = decl["declaration"]["uses"]
            door = uses[0].split("::PBCS_")[-1] if len(uses) == 1 else ""
            if door not in platform_modules:
                raise Refused(f"refused at stage 5: {component} uses {uses}, and the platform builds the doors {sorted(platform_modules)}")
            pwasm = platform_modules[door][0]
            files(crate / "INPUT_SETS.json")
            extra = ["--platform", uses[0], pwasm, "--inputs", crate / "INPUT_SETS.json"]
        out = stage(5, f"check {component}", [x / "check-component", where(snaps, s), workflow, component, wasm, run_cases,
                                               "--fuel", fuel, "--evidence", evidence, *extra, *trust], folder, "construction")
        checks.append(evidence / f"{record(out)}.json")
        print(f"check {checks[-1].stem} {component}")

    done(5)

    # 6. bind
    bindings = wrote(stage(6, "the bindings", gen("ledger_to_behavior.py") + lt + ["registry"] + base + ["--checks", *checks],
                           folder, "ledger"), folder)
    bound = sorted(f for f in bindings if f.startswith("registry/domain-binding/"))
    # every workflow has a grant set, so every domain seals its binding part, and the binding
    # seal is the snapshot that runs
    if not any("/GRANT_SET/" in f for f in bound):
        raise Refused("refused at stage 6: the generator wrote no grant set, and no workflow starts without one")
    b = seal(6, "binding", s, bound)
    done(6)

    # 7. run, and derive
    planted = []
    for d in cases.get("planted_defects", []):
        if d.get("kind") == "capability_outcome":
            crate = folder / "implementation" / word(d["in"].split("::")[1][5:])
            pfile = crate / f"PLANTED_{d['outcome'].upper()}.json"
            feature = json.loads(pfile.read_text())["feature"]
            planted = ["--planted", pfile, crate / "target" / feature / "wasm32-unknown-unknown" / "release"
                       / f"{re.search(r'^name = \"([^\"]+)\"', (crate / 'Cargo.toml').read_text(), re.M).group(1).replace('-', '_')}.wasm"]
    out = stage(7, "the run cases", [x / "run-cases", where(snaps, b), run_cases, "--evidence", evidence,
                                     "--fuel", fuel, *planted, *trust], folder, "construction")
    run = evidence / f"{record(out)}.json"
    passed = re.findall(r"^\d+ of \d+ cases pass their run.*$", out, re.M)
    print(passed[-1] if passed else "the run cases report no count")
    print(f"run {run.stem}")
    out = stage(7, "the derivation record", [sys.executable, "-I", TOOLS / "evidence" / "registry_to_derivation.py", *lt, "registry", *base,
                                             verification / f"DERIVATION_{name}.json", "--cases", run_cases,
                                             *(["--requests", requests] if restated else []),
                                             *(["--checks", *checks] if checks else []), "--runs", run], folder, "ledger")
    verdict = [line for line in out.splitlines() if line.endswith(("is complete", "is not complete"))]
    print(verdict[-1] if verdict else "derivation gives no verdict")
    if change is not None:
        from_scratch(folder, platform_folder, workspace, into, fuel, led, where(snaps, b), scratch)
    done(7)
    if package:
        out = stage(8, "the release package", [sys.executable, "-I", TOOLS / "release" / "snapshot_to_package.py", folder, "--head", b,
                                               "--snapshots", snaps, "--evidence", evidence,
                                               "--records", *seal_records, *[c.stem for c in checks], run.stem,
                                               "--template", template, "--predecessor", predecessor or "none", "--runtime", x / "run-cases",
                                               "--out", package, *planted],
                    folder, "generator")
        print(next(line for line in out.splitlines() if line.startswith("release ")))
    print(f"\nexecutable snapshot {b}")
    return b


def from_scratch(folder: Path, platform_folder: Path, workspace: Path, into: Path, fuel: str, led: Path, head: Path,
                 keep: Path | None = None) -> None:
    """Build the change's full ledger from scratch, in a store of its own, and compare the two
    executable snapshots (D57). Their roots may differ only in `name` and `provenance`, which hold the
    chain. Any other difference refuses the change, naming each leaf that differs."""
    global THROUGH
    if keep is not None and keep.exists():
        raise Refused(f"refused at stage 7: {keep} exists, and the from-scratch build starts in a new folder")
    tmp = keep or Path(tempfile.mkdtemp(prefix=f"{folder.name}_from_scratch_"))
    copy = tmp / "domains" / folder.name
    # a domain with no component of its own has no implementation folder
    for part in ("dossier", "implementation", "verification"):
        if part != "implementation" or (folder / part).is_dir():
            shutil.copytree(folder / part, copy / part, ignore=shutil.ignore_patterns("target"))
    for part in ("registry", "construction_proposals"):
        (copy / part).mkdir()
    store = tmp / "store"
    print(f"\n7. {folder.name} from scratch, from {led.name}, into {tmp}")
    through, THROUGH = THROUGH, None
    try:
        reader(workspace, store)
        theirs = where(store / "snapshots", domain(copy, platform_folder, workspace, store, fuel, full=copy / "dossier" / led.name))
    finally:
        THROUGH = through
        reader(workspace, into)
    found = chain_only(head, theirs)
    if found:
        raise Refused(f"refused at stage 7: the change's executable snapshot differs from the one its full ledger builds "
                      f"from scratch: {'; '.join(found)}. The scratch build is in {tmp}")
    if keep is None:
        shutil.rmtree(tmp)
    print("7. from scratch: the same executable snapshot, apart from the chain")


def chain_only(ours: Path, theirs: Path) -> list[str]:
    """How two executable snapshots of one full ledger differ beyond their chain (D57). The roots may
    differ in `name` and `provenance`. Each realization binding (`DERB`) names the check record of its
    component, and that record names the snapshot the check ran on, so a binding may differ in
    `basis.check` alone. Every other leaf must be byte for byte the same, and each projection the
    same once each binding's digest is matched to its counterpart."""
    roots = [json.loads((f / "root.json").read_bytes()) for f in (ours, theirs)]
    found = [f"the root's `{k}`" for k in sorted(set(roots[0]) | set(roots[1]))
             if k not in ("name", "provenance", "members", "projections") and roots[0].get(k) != roots[1].get(k)]
    a, b = ({(l["type"], l["name"]): l for l in leaves_of(r)} for r in roots)
    same = {}
    for key in sorted(set(a) | set(b)):
        if key not in a or key not in b:
            found.append(f"{key[0]} {key[1]} is in only one")
        elif a[key]["digest"] != b[key]["digest"] and key[0] == "artifact" and "::DERB_" in key[1]:
            x, y = (json.loads(leaf_file(seal, l[key]).read_bytes()) for seal, l in ((ours, a), (theirs, b)))
            for v in (x, y):
                v["declaration"]["basis"].pop("check", None)
            if x != y:
                found.append(f"{key[1]} differs beyond the check record it names")
            same[b[key]["digest"]] = a[key]["digest"]
        elif a[key]["digest"] != b[key]["digest"] and key[0] != "projection":
            found.append(f"{key[0]} {key[1]}")

    def matched(v):
        if isinstance(v, str):
            return same.get(v, v)
        if isinstance(v, dict):
            return {k: matched(w) for k, w in v.items()}
        if isinstance(v, list):
            return sorted((matched(w) for w in v), key=lambda w: json.dumps(w, sort_keys=True))
        return v

    # a projection may index another, so each one that matches lends its digest to the rest
    left = [k for k in sorted(a) if k[0] == "projection" and k in b and a[k]["digest"] != b[k]["digest"]]
    while left:
        now = []
        for key in left:
            x, y = (json.loads(leaf_file(seal, l[key]).read_bytes()) for seal, l in ((ours, a), (theirs, b)))
            if matched(x) == matched(y):
                same[b[key]["digest"]] = a[key]["digest"]
            else:
                now.append(key)
        if len(now) == len(left):
            found += [f"projection {k[1]}" for k in now]
            break
        left = now
    return found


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
        stage(3, "the proposal", py + [TOOLS / "proposal" / "registry_to_proposal.py", "registry", name, profile, "federation_steward", proposal,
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
    for flag in ("--workspace", "--into", "--platform", "--fuel", "--package", "--change", "--predecessor", "--scratch", "--through", "--log"):
        if flag in a:
            i = a.index(flag)
            if i + 1 >= len(a):
                print(__doc__)
                return 2
            flags[flag] = a[i + 1]
            del a[i:i + 2]
    if (len(a) != 2 or a[0] not in ("platform", "domain", "federation") or "--workspace" not in flags or (a[0] == "domain") != ("--platform" in flags)
            or ("--change" in flags) != ("--predecessor" in flags) or ("--scratch" in flags and "--change" not in flags)):
        print(__doc__)
        return 2
    workspace = Path(flags["--workspace"]).resolve()
    global THROUGH, LOG
    if "--through" in flags:
        if not flags["--through"].isdigit():
            print(__doc__)
            return 2
        THROUGH = int(flags["--through"])
    LOG = Path(flags["--log"]).resolve() if "--log" in flags else None
    into = Path(flags.get("--into", workspace)).resolve()
    try:
        machines(workspace)
        reader(workspace, into)
        if a[0] == "platform":
            platform(Path(a[1]).resolve(), workspace, into)
            return 0
        if a[0] == "federation":
            federation(Path(a[1]).resolve(), workspace, into)
            return 0
        package = Path(flags["--package"]).resolve() if "--package" in flags else None
        change = Path(flags["--change"]).resolve() if "--change" in flags else None
        predecessor = Path(flags["--predecessor"]).resolve() if "--predecessor" in flags else None
        scratch = Path(flags["--scratch"]).resolve() if "--scratch" in flags else None
        domain(Path(a[1]).resolve(), Path(flags["--platform"]).resolve(), workspace, into, flags.get("--fuel", FUEL), package,
               change, predecessor, scratch=scratch)
        return 0
    except Stopped as s:
        print(f"\nstopped after stage {s.args[0]}")
        return 0
    except Refused as r:
        print(r)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
