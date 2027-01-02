"""Run the cases that need a baseline through the Rust construction.

Usage: python3 -I tools/tests/baseline_cases.py <construct> <registry> <genesis-proposal> <cases.json> --components <dir>

The tool copies the registry to a scratch folder, keeps what the genesis proposal lists, seals the
genesis there, and then judges each change in the platform's case file against that snapshot. A
case lists its candidates, each one step:

| `do` | Fields | Gives the candidate |
|---|---|---|
| `successor` | `file`, `name`, `edits` | A successor of `file` named `name`, which `supersedes` the old, then each `{old, new}` edit |
| `listed` | `file` | The baseline's own file, listed again |
| `edit` | `file`, `old`, `new` | The baseline's own file, changed in place |
| `fixture` | `folder` | Every artifact under `folder`, beside the case file, copied into the registry |

A case may spoil the proposal or the store (`spoil`), and names what construction must do:
`admitted`, or a text the refusal holds. An admitted change is sealed, and its successor must pass
acceptance. The Python checker reads genesis only, so these cases have one reader. It exits 1 when
any case ends otherwise.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import operator_key  # noqa: E402
import plant  # noqa: E402
import roles  # noqa: E402
import store as snapshot_store  # noqa: E402

REPO = Path(__file__).resolve().parent.parent.parent
WORKERS = 6  # each case has a store of its own, so several run at once


def successor(reg: Path, src: str, new_name: str, edits: list[tuple[str, str]], supersede: bool = True) -> Path:
    """Write a successor of `src` beside it: a new identity that `supersedes` the old."""
    s = reg / src
    ns, old = re.search(r"^  identity: (\w+)::(\S+)$", s.read_text(), re.M).groups()
    t = s.read_text().replace(old, new_name)
    if supersede:
        t = re.sub(r"^(    accepted_by: .*\n)", rf"\1    supersedes: {ns}::{old}\n", t, count=1, flags=re.M)
    for a, b in edits:
        assert a in t, a
        t = t.replace(a, b)
    out = s.parent / f"{new_name}{s.suffix}"
    out.write_text(t)
    return out


def edit(path: Path, a: str, b: str) -> Path:
    t = path.read_text()
    assert a in t, a
    path.write_text(t.replace(a, b))
    return path


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def candidates(reg: Path, here: Path, steps: list[dict]) -> list[Path]:
    out = []
    for c in steps:
        if c["do"] == "successor":
            out.append(successor(reg, c["file"], c["name"], [(e["old"], e["new"]) for e in c["edits"]]))
        elif c["do"] == "listed":
            out.append(reg / c["file"])
        elif c["do"] == "edit":
            out.append(edit(reg / c["file"], c["old"], c["new"]))
        elif c["do"] == "fixture":
            lane = Path(c["folder"]).name
            for src in sorted((here / c["folder"]).glob("*/*.md")):
                dst = reg / lane / src.parent.name / src.name
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, dst)
                out.append(dst)
        else:
            raise SystemExit(f"unknown candidate step {c['do']!r}")
    return list(dict.fromkeys(out))  # several steps may change one file


def release_of(proposal: str) -> str:
    """The release a genesis proposal builds: `GENESIS_LOCAL_UNSIGNED` builds `local_unsigned.0` (D42)."""
    return proposal.removeprefix("GENESIS_").lower() + ".0"


def where(store: Path, identity: str) -> Path:
    """The folder of the snapshot an identity names, through the store's names index (D42), or the
    identity under the store when the index lists none."""
    try:
        return snapshot_store.where(store, identity)
    except FileNotFoundError:
        return store / identity


def judge(case: dict, binary: str, source: Path, genesis: Path, here: Path, cache: Path, name: str, profile: str, profile_file: str) -> tuple[bool, list[str]]:
    """Seal the genesis in a store of its own, and judge one change against it."""
    draft = REPO / "tools/proposal/registry_to_proposal.py"
    expected, spoil, said = case["expect"], case["spoil"], []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        plant.copy_registry(source, t / "registry")
        (t / "construction_proposals").mkdir()
        (t / "snapshots").mkdir()
        reg = t / "registry"
        plant.genesis_only(reg, genesis, source)
        gen = f"construction_proposals/{name}.yaml"
        operator_key.make(binary, t, profile)
        run([sys.executable, "-I", str(draft), "registry", name, profile, roles.proposer(plant.roots(source)[0], "platform"), gen, "--name", release_of(name)], t)
        sealed = run([binary, gen, "--seal", "snapshots", "--evidence", "evidence", "--components", str(cache)], t)
        base = re.search(r"sealed snapshot (\w+)", sealed.stdout).group(1)
        files = candidates(reg, here, case["candidates"])
        prop = "construction_proposals/CHANGE.yaml"
        # The profile gives the platform architect standing for platform changes, and a domain
        # designer standing for domain changes (A-25, SM-13).
        domain = any(not re.search(r"^\s*identity: platform::", Path(f).read_text(), re.M) for f in files)
        proposer = roles.proposer(plant.roots(source)[0], "domain" if domain else "platform")
        run([sys.executable, "-I", str(draft), "registry", "CHANGE", profile, proposer, prop, "--name", "change.0",
             "--baseline", "0" * 64 if spoil == "baseline" else base] + [str(f) for f in files], t)
        if spoil == "tamper":
            leaf = sorted((where(t / "snapshots", base).parents[2] / "artifacts").glob("*/*/*/*.json"))[0]
            leaf.write_bytes(leaf.read_bytes() + b" ")
        if spoil == "policy":
            edit(t / prop, "  policy:\n", f"  policy:\n    - {{identity: {profile}, file: {profile_file}, sha256: {'0' * 64}}}\n")
        if spoil == "profile":
            edit(t / prop, f"claimed_profile: {profile}", "claimed_profile: platform::PPNP_OTHER")
        args = [binary, prop, "--evidence", "evidence"] + ([] if spoil == "no_snapshots" else ["--snapshots", "snapshots", "--seal", "snapshots", "--components", str(cache)])
        out = run(args, t)
        ok = out.returncode == 0 if expected == "admitted" else (out.returncode == 1 and expected in out.stdout)
        note = ""
        if ok and expected == "admitted":
            new = re.search(r"sealed snapshot (\w+)", out.stdout).group(1)
            acc = run([binary, "--accept", str(where(t / "snapshots", new))], t)
            root = (where(t / "snapshots", new) / "root.json").read_text()
            held = (where(t / "snapshots", new) / "projections/identity_index.json").read_text()
            ok = acc.returncode == 0
            for c in case["candidates"]:
                if c["do"] == "successor":
                    ns, old = re.search(r"^  identity: (\w+)::(\S+)$", (reg / c["file"]).read_text(), re.M).groups()
                    ok = ok and f'"superseded_by":"{ns}::{c["name"]}"' in root and f'"{ns}::{old}"' not in held
                else:
                    ok = ok and all(f.stem in held for f in files)
            note = f"  successor {new[:8]}…, baseline {base[:8]}…"
        said.append(f"{'ok  ' if ok else 'FAIL'} {case['name']}{note}")
        if not ok:
            ok = False
            said.append(f"     expected: {expected}")
            said.append("     " + "\n     ".join(out.stdout.strip().splitlines()[-6:]))
    return ok, said


def main(binary: str, source: Path, genesis: Path, cases_file: Path, cache: Path) -> int:
    binary = str(Path(binary).resolve())
    cases = json.loads(cases_file.read_text())
    name, profile = plant.proposal_and_profile(genesis)
    profile_file = f"../registry/platform-policy/PLATFORM_PROFILE/{profile.split('::')[1]}.yaml"
    with ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(lambda c: judge(c, binary, source, genesis, cases_file.parent, cache, name, profile, profile_file), cases))
    print("\n".join(line for _, said in done for line in said))
    failed = sum(not ok for ok, _ in done)
    print(f"\n{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 7 or sys.argv[5] != "--components":
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), Path(sys.argv[6]).resolve()))
