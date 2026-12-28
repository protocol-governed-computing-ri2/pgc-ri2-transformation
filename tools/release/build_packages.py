"""Build RI-2's seven PyPI packages from the workspace, after a passing regression.

    python3 -I tools/release/build_packages.py <new folder> [--instance <N>]

`--instance <N>` is for a release: every repository must then be clean and equal its tag `instance-<N>`, and every package
must carry the version `<N>.0.0`. Without it the build takes the files as they stand, for a trial.

The build stages each repository in `<new folder>/stage/`, with the files Git would commit and nothing Git ignores. It never
copies `signer/`, `data/` or `evidence/`. Then it adds what Git leaves out:

1. the Rust programs, compiled again without this machine's folder names, and the licences of the crates inside them;
2. each built component the registries name, from `component_cache/`;
3. release 0 of `web_contacts` and version 0 of `web`, in `earlier/`, generated from their dossiers as the regression does.

`python -m build` writes the packages into `<new folder>/dist/`. The three Rust packages are wheels only, because two of them
build from the source of a third. The environment that runs this script needs `build`. The script uploads nothing.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

W = Path(__file__).resolve().parents[3]
T = W / "pgc-ri2-transformation" / "tools"
RAW = "https://github.com/protocol-governed-computing-ri2"
DATA = ("transformation", "platforms", "conformance")
RUST = {
    "construction": ["construct"],
    "snapshot": ["inspect"],
    "execution": ["serve", "run", "ready", "activate", "roles", "stand-in", "run-federation-scenario"],
}
PLATFORM = "signed_federated"
PROFILE = "platform::PPNP_SIGNED_FEDERATED"
NEWEST_MACOS = (11, 0)


def fail(why: str) -> None:
    sys.exit(f"build_packages.py: {why}")


def call(argv: list, cwd: Path = W, env: dict | None = None) -> str:
    r = subprocess.run([str(a) for a in argv], cwd=cwd, capture_output=True, text=True, env={**os.environ, **(env or {})})
    if r.returncode != 0:
        fail(f"{' '.join(map(str, argv[:4]))} failed in {cwd}:\n{(r.stdout + r.stderr)[-3000:]}")
    return r.stdout


def git(part: str, *args: str) -> str:
    return call(["git", "-C", W / f"pgc-ri2-{part}", *args])


def check_instance(n: int) -> None:
    for part in (*DATA, *RUST):
        if git(part, "status", "--porcelain").strip():
            fail(f"pgc-ri2-{part} holds uncommitted changes")
        if git(part, "rev-parse", "HEAD^{tree}") != git(part, "rev-parse", f"instance-{n}^{{tree}}"):
            fail(f"pgc-ri2-{part} differs from its tag instance-{n}")


def check_versions(projects: dict[str, Path], n: int | None) -> str:
    """One version covers all seven packages, and `pgc-ri2` pins each of the six to it."""
    found = {name: re.search(r'^version = "(.+)"$', (d / "pyproject.toml").read_text(), re.M)[1] for name, d in projects.items()}
    if len(set(found.values())) != 1:
        fail(f"the packages carry different versions: {found}")
    version = found["pgc-ri2"]
    if n is not None and version != f"{n}.0.0":
        fail(f"the packages carry version {version}, and instance {n} publishes {n}.0.0")
    pins = re.findall(r'^  "(pgc-ri2-\w+)==(.+)",$', (projects["pgc-ri2"] / "pyproject.toml").read_text(), re.M)
    if sorted(pins) != sorted((name, version) for name in projects if name != "pgc-ri2"):
        fail(f"pgc-ri2 pins {pins}, not each package at {version}")
    return version


def stage(part: str, into: Path) -> Path:
    """Copy the files Git holds or would commit."""
    repo, d = W / f"pgc-ri2-{part}", into / f"pgc-ri2-{part}"
    for name in git(part, "ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0"):
        if name and (repo / name).is_file():
            (d / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(repo / name, d / name)
    return d


def absolute_links(readme: Path, repo: str) -> None:
    """PyPI shows the README alone, so a link to a file points at the repository."""
    text = re.sub(r"\]\((?!https?:|#|mailto:|\.\.)([^)]+)\)", rf"]({RAW}/{repo}/blob/main/\1)", readme.read_text())
    readme.write_text(text)


def programs(part: str, project: Path, target: Path) -> None:
    """Compile this repository's programs, name the machine they fit, and gather the licences of their crates."""
    home = str(Path.home())
    repo = W / f"pgc-ri2-{part}"
    env = {"RUSTFLAGS": f"--remap-path-prefix={W}=/ri2 --remap-path-prefix={home}=/build",
           "CARGO_PROFILE_RELEASE_STRIP": "symbols", "MACOSX_DEPLOYMENT_TARGET": ".".join(map(str, NEWEST_MACOS))}
    argv = ["cargo", "build", "--release", "--locked", "--target-dir", target / part]
    for name in RUST[part]:
        argv += ["--bin", name]
    call(argv, repo, env)
    into = project / "python" / f"pgc_ri2_{part}" / "bin"
    into.mkdir()
    for name in RUST[part]:
        built = into / name
        shutil.copy2(target / part / "release" / name, built)
        if home.encode() in built.read_bytes():
            fail(f"{name} holds this machine's folder names")
        if call(["lipo", "-archs", built]).split() != ["arm64"]:
            fail(f"{name} is not built for Apple silicon alone")
        least = re.search(r"minos (\d+)\.(\d+)", call(["vtool", "-show-build", built]))
        if tuple(map(int, least.groups())) > NEWEST_MACOS:
            fail(f"{name} needs macOS {least[1]}.{least[2]}")
    third_party(repo, project / "THIRD_PARTY.txt")


def third_party(repo: Path, out: Path) -> None:
    host = re.search(r"^host: (.+)$", call(["rustc", "-vV"], repo), re.M)[1]
    meta = json.loads(call(["cargo", "metadata", "--format-version", "1", "--locked", "--filter-platform", host], repo))
    # the crates linked into the programs: what the workspace reaches through its normal dependencies
    nodes = {n["id"]: [d["pkg"] for d in n["deps"] if any(k["kind"] is None for k in d["dep_kinds"])] for n in meta["resolve"]["nodes"]}
    reached, todo = set(), list(meta["workspace_members"])
    while todo:
        i = todo.pop()
        if i not in reached:
            reached.add(i)
            todo += nodes[i]
    parts = ["The programs in this package contain these Rust crates, and the Rust standard library (MIT OR Apache-2.0,\n"
             "https://github.com/rust-lang/rust). Each entry gives a crate's licence and the notices it ships.\n"]
    bare = []
    for p in sorted((p for p in meta["packages"] if p["id"] in reached and p["source"]), key=lambda p: (p["name"], p["version"])):
        folder = Path(p["manifest_path"]).parent
        texts = [f for f in sorted(folder.iterdir()) if f.is_file() and re.match(r"(LICEN[SC]E|COPYING|NOTICE|UNLICENSE)", f.name, re.I)]
        if not texts:
            bare.append(p["name"])
        parts.append(f"{'=' * 80}\n{p['name']} {p['version']}: {p['license'] or 'see below'}\n{p['repository'] or ''}\n")
        parts += [f"--- {f.name}\n{f.read_text(errors='replace').strip()}\n" for f in texts]
    out.write_text("\n".join(parts))
    if bare:
        print(f"  {repo.name}: these crates ship no licence file, so THIRD_PARTY.txt names their licence only: {', '.join(bare)}")


def components(projects: dict[str, Path]) -> None:
    """Give each repository the built components its own registries name."""
    named = {}
    for part, folders in (("platforms", [f"platforms/{PLATFORM}/registry"]),
                          ("conformance", ["web_mail_client/registry", "web_fun/registry", "web_contacts/registry", "web_shop/registry", "web_wallet/registry"])):
        d = projects[f"pgc-ri2-{part}"]
        text = "".join(f.read_text() for folder in folders for f in (d / folder).rglob("*_REALIZATION_BINDING/*") if f.is_file())
        named[part] = set(re.findall(r"\b[0-9a-f]{64}\b", text))
        (d / "components").mkdir()
        for wasm in sorted((W / "component_cache").glob("*.wasm")):
            if wasm.stem in named[part]:
                if hashlib.sha256(wasm.read_bytes()).hexdigest() != wasm.stem:
                    fail(f"{wasm} is not the component its name says")
                shutil.copy2(wasm, d / "components" / wasm.name)
        print(f"  pgc-ri2-{part}: {len(list((d / 'components').iterdir()))} components")


def earlier(projects: dict[str, Path], scratch: Path) -> None:
    """Generate release 0 of web_contacts and version 0 of web, whose artifacts the later ones replaced."""
    out = projects["pgc-ri2-conformance"] / "earlier"
    source = projects["pgc-ri2-conformance"]
    copy, into = scratch / "web_contacts", scratch / "into"
    shutil.copytree(source / "web_contacts", copy)
    changes = copy / "dossier" / "change_requests"
    for d in [d for d in changes.iterdir() if d.name != "cr_0"]:
        shutil.rmtree(d) if d.is_dir() else d.unlink()
    for f in copy.glob("dossier/CR_[1-9]*"):
        f.unlink()
    for name in ("registry", "construction_proposals"):
        shutil.rmtree(copy / name)
        (copy / name).mkdir()
    m = copy / "dossier" / "MANIFEST_WEB_CONTACTS.yaml"
    m.write_text(re.split(r"^  - cr: 1$", m.read_text(), flags=re.M)[0])
    py, built = [sys.executable, "-I"], {"PGC_MACHINES_BUILT": "1"}
    call([*py, T / "change_request/package_to_ledger.py", changes / "cr_0/CR_0_PARENT_WEB_CONTACTS.md", W / "pgc-ri2-transformation"])
    platform = scratch / "pgc-ri2-platforms"
    shutil.copytree(projects["pgc-ri2-platforms"], platform)
    call([*py, T / "build.py", "domain", copy, "--platform", platform / "platforms" / PLATFORM, "--workspace", W, "--into", into], env=built)
    for name in ("registry", "construction_proposals"):
        shutil.copytree(copy / name, out / "web_contacts" / name)

    web, store = out / "web", W / "snapshots"
    shutil.copytree(source / "web" / "dossier", web / "dossier")
    names = {e["name"]: e["identity"] for e in json.loads((store / "names.json").read_text())}
    genesis = names[f"{PLATFORM}.0:binding"]
    reads = {"RI2_READER_TOKEN": str(into / "data/platform/operator.token"), "RI2_READER_EVIDENCE": str(into / "evidence")}
    said = call([*py, T / "lanes/ledger_to_federation.py", W / "pgc-ri2-transformation/catalogs/FEDERATION_LEDGER_TEMPLATE.md",
                 "dossier/CR_0_FULL_FEDERATION_LEDGER_WEB.md", "dossier/FEDERATION_DECISIONS_WEB.md", "registry",
                 W / "pgc-ri2-snapshot/target/release/inspect", store / f"{PLATFORM}.0/genesis/releases/0/binding", store], web, reads)
    made = re.findall(r"^wrote (\S+?):?(?: |$)", said, re.M)
    (web / "construction_proposals").mkdir()
    call([*py, T / "proposal/registry_to_proposal.py", "registry", "WEB", PROFILE, "federation_steward", "construction_proposals/WEB.yaml",
          "--name", f"web.0@{PLATFORM}.0", "--baseline", genesis, *made], web)
    shutil.rmtree(web / "dossier")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("into", type=Path)
    p.add_argument("--instance", type=int)
    a = p.parse_args()
    out = a.into.resolve()
    if out.exists():
        fail(f"{out} exists. Name a new folder")
    if a.instance is not None:
        check_instance(a.instance)
    (out / "dist").mkdir(parents=True)
    print("staging the repositories")
    projects = {f"pgc-ri2-{part}": stage(part, out / "stage") for part in (*DATA, *RUST)}
    install = out / "stage" / "pgc-ri2"
    shutil.move(projects["pgc-ri2-transformation"] / "install", install)
    for name in ("LICENSE", "NOTICE"):
        shutil.copy2(W / "pgc-ri2-transformation" / name, install)
    version = check_versions({**projects, "pgc-ri2": install}, a.instance)
    for name, d in projects.items():
        absolute_links(d / "README.md", name)
    print("compiling the programs")
    for part in RUST:
        programs(part, projects[f"pgc-ri2-{part}"], out / "target")
    print("adding the components and the earlier releases")
    components(projects)
    earlier(projects, out / "scratch")
    print(f"building the packages at version {version}")
    for name, d in {**projects, "pgc-ri2": install}.items():
        only = ["--wheel"] if name.removeprefix("pgc-ri2-") in RUST else []
        call([sys.executable, "-m", "build", *only, "--outdir", out / "dist", d])
    for f in sorted((out / "dist").iterdir()):
        print(f"  {f.stat().st_size / 1e6:6.2f} MB  {f.name}")


if __name__ == "__main__":
    main()
