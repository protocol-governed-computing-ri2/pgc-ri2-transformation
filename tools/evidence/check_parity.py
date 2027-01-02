"""Show that two readers of the rule set agree (TR-24): the Python checker and the Rust construction.

Usage: python3 -I tools/evidence/check_parity.py <construct> <registry> <genesis-proposal> <cases.json>

For the genesis and each planted defect in the platform's case file, the tool copies the registry
to a scratch folder, keeps only what the genesis proposal lists, plants the defect, drafts the
proposal, runs both readers, and compares their reports byte for byte.
Construction writes one determination record per case. The tool compares the reports without the
line that names that record, and checks the record itself: the
record fits the shape its registry defines, and a planted defect's record marks the expected
row violated. It exits 1 when any report differs, when a record misses, or when a planted defect is
not refused on its file under the row its case expects (Architecture §6: genesis refuses every
planted defect and names the right rule for each).

A constitution cites one case by its name, or a whole part of this run by one of these:

| Part | Shows |
|---|---|
| every case | The two readers write the same report |
| every refusal case | Each planted defect is refused, on its file and under its rule, whatever else the proposal holds |
| every closure case | A defect in the policy stops the proposal before any candidate is judged |
| every lookalike case | A change near a defect that stays within the requirement is admitted |
| record checks | Each run leaves one record, which fits its shape and names what was judged, the closure, the authority and each verdict |
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import plant  # noqa: E402
import roles  # noqa: E402

REPO = Path(__file__).resolve().parent.parent.parent
WORKERS = 8  # each case has a scratch folder of its own, so several run at once

def row(requirement: str) -> re.Pattern:
    """A row address that ends in this requirement: `<constitution>#EN-1`, never `#EN-11`."""
    return re.compile(rf"::\w+#{re.escape(requirement)}(?![\w-])")


def names(report: str, file: str, requirement: str) -> bool:
    """Whether the report refuses `file` under the row for `requirement`: in the file's own section,
    or in a closure-failure line that names the file."""
    ident = row(requirement)
    lines = report.splitlines()
    for i, line in enumerate(lines):
        if line.strip() == f"refused {file}":
            j = i + 1
            while j < len(lines) and lines[j].startswith("            "):
                if ident.search(lines[j]):
                    return True
                j += 1
        elif Path(file).stem in line and ident.search(line):
            return True
    return False


def locate(registry: Path, short: str) -> Path:
    lane, name = short.split("/", 1)
    found = list((registry / lane).glob(f"*/{name}"))
    if len(found) != 1:
        raise SystemExit(f"{short} matches {len(found)} files in the registry")
    return found[0]


def refile(registry: Path) -> None:
    """Move each file into the folder of the kind it declares, as a person filing it would."""
    for f in [*registry.glob("*/*/*.md"), *registry.glob("*/*/*.yaml")]:
        kinds = re.findall(r"^  kind: (\S+)$", f.read_text(), re.M)
        if kinds and kinds[0].upper() != f.parent.name:
            target = f.parent.parent / kinds[0].upper() / f.name
            target.parent.mkdir(parents=True, exist_ok=True)
            f.rename(target)


def checker():
    spec = importlib.util.spec_from_file_location("check_lanes", REPO / "tools/lanes/check_lanes.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def record_shape(registry: Path, lanes) -> dict:
    """The determination record's shape, from the one constitution in the registry that defines it."""
    found = []
    for f in sorted(registry.glob("*/*/*.md")):
        blocks = lanes.blocks_in(f)
        if blocks and "determination_record:" in blocks[0]:
            defines = lanes.read_block(blocks[0]).get("declaration", {}).get("defines") or {}
            if "determination_record" in defines:
                found.append(defines["determination_record"])
    if len(found) != 1:
        raise SystemExit(f"{len(found)} constitutions define the determination record; expected one")
    return found[0]


def record_misses(evidence: Path, expect: dict | None, lanes, shape: dict) -> list[str]:
    """What is wrong with the one record construction wrote for this case: its shape against the
    determination record its registry defines, its consequence, and, for a planted defect,
    the expected row marked violated (Architecture §6)."""
    records = sorted(evidence.glob("*.json"))
    if len(records) != 1:
        return [f"{len(records)} records, expected one"]
    record = json.loads(records[0].read_bytes())
    found: list = []
    lanes.fits(record, shape, "record", lanes.Run({}, set(), set()), found)
    misses = [f"misfit {c} {path}: {d}" for c, path, d in found]
    d = record.get("determinative", {})
    if not expect:
        return misses + ([] if d.get("consequence") == "admitted" else [f"consequence {d.get('consequence')}"])
    if not str(d.get("consequence", "")).startswith("refused"):
        misses.append(f"consequence {d.get('consequence')}")
    ident = row(expect["requirement"])
    if not any(ident.search(str(r.get("rule"))) and r.get("result") == "violated" for r in d.get("results", [])):
        misses.append(f"no result marks the row for {expect['requirement']} violated")
    return misses


def judge(case: dict, binary: str, source: Path, genesis: Path, lanes) -> tuple[int, list[str]]:
    """Plant one case, run both readers on it, and compare them. Give what failed and what to print."""
    steps, expect = case["steps"], case["expect"]
    failed, said = 0, []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        plant.copy_registry(source, t / "registry")
        reg = t / "registry"
        plant.genesis_only(reg, genesis, source)
        (t / "construction_proposals").mkdir()
        for s in steps:
            if s["do"] != "after_draft":
                plant.apply(s, lambda f: locate(reg, f),
                            lambda to, src: reg / to.split("/")[0] / (src.parent.name if src else "PLANTED") / to.split("/", 1)[1])
        refile(reg)
        name, profile = plant.proposal_and_profile(genesis)
        prop = f"construction_proposals/{name}.yaml"
        drafted = subprocess.run([sys.executable, "-I", str(REPO / "tools/proposal/registry_to_proposal.py"), "registry", name,
                                  profile, roles.proposer(plant.roots(source)[0], "platform"), prop, "--name", name.removeprefix("GENESIS_").lower() + ".0"],
                                 cwd=t, capture_output=True, text=True)
        if drafted.returncode != 0:
            failed += 1
            said.append(f"UNDRAFTED {case['name']}: the draft tool refused the planted registry")
            said.append("          " + (drafted.stdout + drafted.stderr).strip().splitlines()[-1])
            return failed, said
        # a step after the draft changes a file the proposal already lists; with `rehash`, the
        # proposal then lists the new bytes, so construction reads the file and not the mismatch
        for s in steps:
            if s["do"] == "after_draft":
                plant.apply({**s, "do": "replace"}, lambda f: locate(reg, f))
                if s.get("rehash"):
                    f = locate(reg, s["file"])
                    text = (t / prop).read_text()
                    entry = re.search(rf"^(\s*- \{{identity: \S+, file: \S*/{re.escape(f.name)}, sha256: )(\w+)(\}})$", text, re.M)
                    (t / prop).write_text(text[:entry.start(2)] + hashlib.sha256(f.read_bytes()).hexdigest() + text[entry.end(2):])
        py = subprocess.run([sys.executable, "-I", str(REPO / "tools/lanes/check_lanes.py"), prop], cwd=t, capture_output=True, text=True)
        rs = subprocess.run([binary, prop, "--evidence", "evidence"], cwd=t, capture_output=True, text=True)
        # Construction ends its report with the record it wrote. The checker writes none.
        report = "".join(line for line in rs.stdout.splitlines(keepends=True) if not line.startswith("recorded "))
        same = py.stdout == report and py.returncode == rs.returncode
        misses = record_misses(t / "evidence", expect, lanes, record_shape(reg, lanes))
        # a case that expects nothing is a lookalike: construction must admit it (EN-3)
        caught = py.returncode == 1 and names(py.stdout, expect["file"], expect["requirement"]) if expect else py.returncode == 0
        verdict = "same" if same else "DIFFERENT"
        named = f"  → {expect['requirement']}" if expect else ""
        said.append(f"{verdict:9} {'refused ' if py.returncode else 'admitted'} {case['name']}{named}")
        if not same:
            failed += 1
            (Path(tempfile.gettempdir()) / "parity_py.txt").write_text(py.stdout + py.stderr)
            (Path(tempfile.gettempdir()) / "parity_rs.txt").write_text(rs.stdout + rs.stderr)
        if not caught:
            failed += 1
            said.append(f"          expected {expect['file']} refused under {expect['requirement']}" if expect
                        else f"          expected the lookalike near {case.get('near')} admitted")
        if misses:
            failed += 1
            said.append("          record: " + "; ".join(misses))
    return failed, said


def main(binary: str, source: Path, genesis: Path, cases_file: Path) -> int:
    binary = str(Path(binary).resolve())
    cases = json.loads(cases_file.read_text())
    lanes = checker()
    with ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(lambda c: judge(c, binary, source, genesis, lanes), cases))
    print("\n".join(line for _, said in done for line in said))
    failed = sum(n for n, _ in done)
    print(f"\n{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])))
