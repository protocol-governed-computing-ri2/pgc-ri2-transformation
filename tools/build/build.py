"""Build a platform with one command (M8).

    python3 -I tools/build/build.py platform <platform folder> --workspace <dir> [--into <dir>]

The workspace is the RI-2 root, which holds the machine repositories. The build writes snapshots,
evidence and modules into `<into>/snapshots`, `<into>/evidence` and `<into>/modules`, and `<into>`
is the workspace unless given.

The build runs the existing tools in a fixed order and decides nothing of its own. Each tool still
decides what it decides. A platform builds in five stages:

1. the seeds, from the platform ledger (`ledger/platform_seeds.py`);
2. the platform's own lanes, from the seeds (`generator/platform_lanes.py`);
3. the genesis proposal, over the platform's registry and the shared one (`draft_proposal.py`);
4. the platform's modules: each `PBCS` the proposal lists names its crate,
   `implementation/<name>/`. The build compiles it and puts the module in `modules/`, named by its
   digest;
5. the genesis seal (`construct --seal`).

A stage that refuses stops the build. The build names the stage and the cause: the designer's
ledger, a generator, the baseline or construction. A generator that crashes is a generator defect,
whatever its stage. The build prints the genesis identity and each module digest. Uses only the
Python standard library.
"""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
CATALOGS = TOOLS.parent / "catalogs"
LANE_MAP = CATALOGS / "PLATFORM_LANE_MAP_V0.md"
CAUSES = {
    "ledger": "the designer's ledger",
    "generator": "a generator",
    "baseline": "the baseline",
    "construction": "construction",
}


class Refused(Exception):
    pass


def environment() -> dict:
    """The tools' environment: cargo on the path."""
    env = dict(os.environ)
    cargo = Path.home() / ".cargo" / "bin"
    if cargo.is_dir():
        env["PATH"] = f"{cargo}{os.pathsep}{env.get('PATH', '')}"
    return env


def stage(n: int, name: str, cmd: list, cwd: Path, cause: str, env: dict | None = None) -> str:
    """Run one stage's command. Give its output, or refuse with the stage and its cause."""
    print(f"{n}. {name}")
    r = subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True, env=env or environment())
    out = r.stdout + r.stderr
    if r.returncode != 0:
        if "Traceback (most recent call last)" in out:
            cause = "generator"
        tail = "\n".join(f"   {line}" for line in out.strip().splitlines()[-12:])
        raise Refused(f"refused at stage {n}, {name}: the cause is {CAUSES[cause]}\n{tail}")
    return out


def template_of(ledger: Path) -> Path:
    """The template a ledger names in its header."""
    m = re.search(r"template `[a-z_]+::([A-Z0-9_]+)`", ledger.read_text())
    if not m:
        raise Refused(f"refused: {ledger.name} names no template in its header")
    path = CATALOGS / f"{m.group(1)}.md"
    if not path.is_file():
        raise Refused(f"refused: {ledger.name} names the template {m.group(1)}, which {CATALOGS} lacks")
    return path


def wasm_env(crate: Path) -> dict:
    """Map the standard library's local paths back to /rustc/<commit>, as rustc does without rust-src,
    so every machine builds the same module digest."""
    env = environment()
    sysroot = subprocess.run(["rustc", "--print", "sysroot"], cwd=crate, capture_output=True, text=True, env=env).stdout.strip()
    version = subprocess.run(["rustc", "-vV"], cwd=crate, capture_output=True, text=True, env=env).stdout
    commit = re.search(r"^commit-hash: (\S+)", version, re.M)
    if not sysroot or not commit:
        raise Refused(f"refused: rustc in {crate} gives no sysroot or commit hash")
    env["CARGO_TARGET_WASM32_UNKNOWN_UNKNOWN_RUSTFLAGS"] = f"--remap-path-prefix={sysroot}/lib/rustlib/src/rust=/rustc/{commit.group(1)}"
    return env


def build_module(n: int, crate: Path, modules: Path) -> str:
    """Compile one component crate, and put its module in the module store under its digest."""
    m = re.search(r'^name = "([^"]+)"', (crate / "Cargo.toml").read_text(), re.M)
    if not m:
        raise Refused(f"refused: {crate / 'Cargo.toml'} names no crate")
    stage(n, f"build {crate.name}", ["cargo", "build", "-q", "--target", "wasm32-unknown-unknown", "--release"],
          crate, "construction", wasm_env(crate))
    wasm = crate / "target" / "wasm32-unknown-unknown" / "release" / f"{m.group(1).replace('-', '_')}.wasm"
    digest = hashlib.sha256(wasm.read_bytes()).hexdigest()
    modules.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(wasm, modules / f"{digest}.wasm")
    return digest


def platform(folder: Path, workspace: Path, into: Path) -> int:
    name = folder.name.upper()
    dossier = folder / "dossier"
    ledger_path = dossier / f"CR_0_FULL_PLATFORM_LEDGER_{name}.md"
    decisions = dossier / f"PLATFORM_DECISIONS_{name}.md"
    for f in (ledger_path, decisions):
        if not f.is_file():
            raise Refused(f"refused: {f} is missing")
    seeds = dossier / "seeds"
    construct = workspace / "pgc-ri2-construction" / "target" / "release" / "construct"
    py = [sys.executable, "-I"]

    stage(0, "build construction", ["cargo", "build", "--release", "-q"], workspace / "pgc-ri2-construction", "construction")
    stage(1, "seeds", py + [TOOLS / "ledger" / "platform_seeds.py", template_of(ledger_path), ledger_path, decisions, seeds],
          folder, "ledger")
    stage(2, "lanes", py + [TOOLS / "generator" / "platform_lanes.py", seeds / f"SEED_POLICY_{name}_V0.yaml",
                            seeds / f"SEED_BEHAVIOR_{name}_V0.yaml", LANE_MAP, folder / "registry"], folder, "ledger")
    proposal = f"construction_proposals/GENESIS_{name}_V0.yaml"
    stage(3, "genesis proposal", py + [TOOLS / "generator" / "draft_proposal.py", "registry", f"GENESIS_{name}_V0",
                                       f"platform::PPNP_{name}_V0", "platform_architect", proposal, "--shared", "../../registry"],
          folder, "generator")
    capabilities = re.findall(r"\{identity: \w+::PBCS_(\w+)_V\d+,", (folder / proposal).read_text())
    digests = {c: build_module(4, folder / "implementation" / c.lower(), into / "modules") for c in capabilities}
    out = stage(5, "genesis seal", [construct, proposal, "--seal", into / "snapshots", "--evidence", into / "evidence"],
                folder, "construction")
    sealed = re.search(r"^sealed snapshot (\w+)", out, re.M)
    if not sealed:
        raise Refused(f"refused at stage 5, genesis seal: construction reports no sealed snapshot\n{out}")
    print(f"\ngenesis {sealed.group(1)}")
    for c, d in digests.items():
        print(f"module {d} platform::PBCS_{c}_V0")
    return 0


def main(argv: list[str]) -> int:
    a = list(argv[1:])
    flags = {}
    for flag in ("--workspace", "--into"):
        if flag in a:
            i = a.index(flag)
            if i + 1 >= len(a):
                print(__doc__)
                return 2
            flags[flag] = Path(a[i + 1]).resolve()
            del a[i:i + 2]
    if len(a) != 2 or a[0] != "platform" or "--workspace" not in flags:
        print(__doc__)
        return 2
    workspace = flags["--workspace"]
    try:
        return platform(Path(a[1]).resolve(), workspace, flags.get("--into", workspace))
    except Refused as r:
        print(r)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
