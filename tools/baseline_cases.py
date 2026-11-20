"""Run the cases that need a baseline through the Rust construction.

Usage: python3 -I tools/baseline_cases.py <path-to-construct-binary>

The tool copies `registry/` to a scratch folder, seals the genesis there, and then judges each
change below against that snapshot. Each case names what construction must do: admit, or refuse
under a named row or with a named reason. An admitted change is sealed, and its successor
must pass acceptance. The Python checker reads genesis only, so these cases have one reader.
It exits 1 when any case ends otherwise.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PROFILE = "platform::PPNP_LOCAL_UNSIGNED_V0"
PBEV = "platform-behavior/PLATFORM_EVIDENCE/PBEV_LOCAL_UNSIGNED_V0.md"


def genesis_only(registry: Path) -> None:
    """Keep only the files the frozen genesis proposal lists, so the cases start from genesis even
    after later changes add new versions to the registry."""
    listed = set(re.findall(r"file: \.\./registry/(\S+),", (REPO / "proposals/GENESIS_LOCAL_UNSIGNED_V0.yaml").read_text()))
    for f in list(registry.glob("*/*/*.md")):
        if str(f.relative_to(registry)) not in listed:
            f.unlink()


def successor(reg: Path, src: str, new_name: str, edits: list[tuple[str, str]], supersede: bool = True) -> Path:
    """Write a new version of `src` beside it: a new identity, version 1, `supersedes` the old."""
    s = reg / src
    old = re.search(r"^  identity: platform::(\S+)$", s.read_text(), re.M).group(1)
    t = s.read_text().replace(old, new_name).replace("  version: 0\n", "  version: 1\n")
    if supersede:
        t = t.replace("    accepted_by: [platform_architect]\n", f"    accepted_by: [platform_architect]\n    supersedes: platform::{old}\n", 1)
    for a, b in edits:
        assert a in t, a
        t = t.replace(a, b)
    out = s.parent / f"{new_name}.md"
    out.write_text(t)
    return out


def edit(path: Path, a: str, b: str) -> Path:
    t = path.read_text()
    assert a in t, a
    path.write_text(t.replace(a, b))
    return path


def domain_policy(reg: Path) -> list[Path]:
    """Copy the generated Collatz policy lane into the scratch registry."""
    out = []
    for src in sorted((REPO / "registry/domain-policy").glob("*/*.md")):
        dst = reg / src.relative_to(REPO / "registry")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, dst)
        out.append(dst)
    return out


def with_domain_behavior(reg: Path) -> list[Path]:
    """The Collatz policy lane, and one domain behavior artifact it would judge."""
    actor = reg / "domain-behavior/ACTOR/DBAC_COLLATZ_USER_V0.md"
    actor.parent.mkdir(parents=True, exist_ok=True)
    actor.write_text("""# DBAC_COLLATZ_USER_V0

```yaml
envelope:
  identity: collatz_conjecture::DBAC_COLLATZ_USER_V0
  version: 0
  kind: actor
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  actor: collatz_user
  identified_by: declared_name
  declared_as: "collatz user"
  provenance:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    answers:
      - {question: B-4, digest: 5bdabe0cad0a88c1f1e487f42e86884266eb388900eede46e252be022450b270}
```
""")
    return domain_policy(reg) + [actor]


# (name, setup(reg) -> candidate files, expected). expected is "admitted" or a text the report holds.
CASES = [
    ("a new version that changes something", lambda reg: [successor(reg, PBEV, "PBEV_LOCAL_UNSIGNED_V1", [("  protection: none", "  protection: hash_chain")])], "admitted"),
    ("a baseline artifact listed again", lambda reg: [reg / PBEV], "platform::PPCN_IDENTITY_V0#ID-4"),
    ("a baseline artifact changed in place", lambda reg: [edit(reg / PBEV, "  protection: none", "  protection: hash_chain")], "platform::PPCN_IDENTITY_V0#ID-5"),
    ("a new version that changes nothing", lambda reg: [successor(reg, PBEV, "PBEV_LOCAL_UNSIGNED_V1", [])], "platform::PPCN_KIND_VOCABULARY_V0#KV-8"),
    ("a candidate that still names the superseded artifact", lambda reg: [
        successor(reg, PBEV, "PBEV_LOCAL_UNSIGNED_V1", [("  protection: none", "  protection: hash_chain")]),
        successor(reg, "platform-behavior/BUDGET/PBBG_LOCAL_UNSIGNED_V0.md", "PBBG_LOCAL_UNSIGNED_V1", [("**No capability carries a budget.**", "**No capability carries a budget**, as `platform::PBEV_LOCAL_UNSIGNED_V0` also records."), ("  budgets: none", "  budgets: deterministic_with_routable_exhaustion")]),
    ], "platform::PPCN_SUPERSESSION_V0#SU-1"),
    ("a supersession of an identity the baseline lacks", lambda reg: [edit(successor(reg, PBEV, "PBEV_LOCAL_UNSIGNED_V1", [("  protection: none", "  protection: hash_chain")]), "supersedes: platform::PBEV_LOCAL_UNSIGNED_V0", "supersedes: platform::PBEV_NOPE_V0")], "platform::PPCN_IDENTITY_V0#ID-14"),
    ("a domain's policy alone, after genesis", domain_policy, "admitted"),
    ("a domain's policy with the behavior it judges", with_domain_behavior, "which judges the domain behavior this proposal also carries"),
    ("a policy artifact after genesis", lambda reg: [successor(reg, "platform-policy/PLATFORM_CONSTITUTION/PPCN_EXECUTION_V0.md", "PPCN_EXECUTION_V1", [('reason: "waits for execution"}', 'reason: "waits for the execution slice"}')])], "platform::PPCN_SNAPSHOT_V0#SN-7"),
]

# Cases about the proposal itself: (name, how the proposal or the snapshot store is spoiled, reason).
SPOILED = [
    ("a baseline nobody sealed", "baseline", "refused: baseline"),
    ("a tampered baseline", "tamper", "refused: baseline"),
    ("a proposal that also lists policy", "policy", "lists no policy"),
    ("a proposal that claims another profile", "profile", "and its baseline claims"),
    ("a proposal with no snapshot folder", "no_snapshots", "give --snapshots"),
]


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def main(binary: str) -> int:
    binary = str(Path(binary).resolve())
    failed = 0
    draft = REPO / "tools/draft_proposal.py"
    for name, setup, expected in CASES + [(n, None, e) for n, _, e in SPOILED]:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            shutil.copytree(REPO / "registry", t / "registry")
            (t / "proposals").mkdir()
            (t / "snapshots").mkdir()
            reg = t / "registry"
            genesis_only(reg)
            gen = "proposals/GENESIS.yaml"
            run([sys.executable, "-I", str(draft), "registry", "GENESIS", PROFILE, "platform_architect", gen], t)
            sealed = run([binary, gen, "--seal", "snapshots", "--evidence", "evidence"], t)
            base = re.search(r"sealed snapshot (\w+)", sealed.stdout).group(1)
            spoil = dict((n, s) for n, s, _ in SPOILED).get(name)
            files = setup(reg) if setup else [successor(reg, PBEV, "PBEV_LOCAL_UNSIGNED_V1", [("  protection: none", "  protection: hash_chain")])]
            prop = "proposals/CHANGE.yaml"
            run([sys.executable, "-I", str(draft), "registry", "CHANGE", PROFILE, "platform_architect", prop,
                 "--baseline", "0" * 64 if spoil == "baseline" else base] + [str(f) for f in files], t)
            if spoil == "tamper":
                leaf = next((t / "snapshots" / base / "artifacts/platform/PLACEMENT").glob("*.json"))
                leaf.write_bytes(leaf.read_bytes() + b" ")
            if spoil == "policy":
                edit(t / prop, "  policy:\n", f"  policy:\n    - {{identity: {PROFILE}, file: ../registry/platform-policy/PLATFORM_PROFILE/PPNP_LOCAL_UNSIGNED_V0.md, sha256: {'0' * 64}}}\n")
            if spoil == "profile":
                edit(t / prop, f"claimed_profile: {PROFILE}", "claimed_profile: platform::PPNP_OTHER_V0")
            args = [binary, prop, "--evidence", "evidence"] + ([] if spoil == "no_snapshots" else ["--snapshots", "snapshots", "--seal", "snapshots"])
            out = run(args, t)
            ok = out.returncode == 0 if expected == "admitted" else (out.returncode == 1 and expected in out.stdout)
            note = ""
            if ok and expected == "admitted":
                new = re.search(r"sealed snapshot (\w+)", out.stdout).group(1)
                acc = run([binary, "--accept", f"snapshots/{new}"], t)
                root = (t / "snapshots" / new / "root.json").read_text()
                if any("PBEV_LOCAL_UNSIGNED_V1" in str(f) for f in files):
                    ok = acc.returncode == 0 and '"superseded_by":"platform::PBEV_LOCAL_UNSIGNED_V1"' in root \
                        and "PBEV_LOCAL_UNSIGNED_V0" not in (t / "snapshots" / new / "projections/identity_index.json").read_text()
                else:
                    held = (t / "snapshots" / new / "projections/identity_index.json").read_text()
                    ok = acc.returncode == 0 and all(f"{f.stem}" in held for f in files)
                note = f"  successor {new[:8]}…, baseline {base[:8]}…"
            print(f"{'ok  ' if ok else 'FAIL'} {name}{note}")
            if not ok:
                failed += 1
                print("     expected:", expected)
                print("     " + "\n     ".join(out.stdout.strip().splitlines()[-6:]))
    print(f"\n{len(CASES) + len(SPOILED)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
