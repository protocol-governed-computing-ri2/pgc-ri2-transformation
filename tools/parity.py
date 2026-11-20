"""Show that two readers of the rule set agree (TR-24): the Python checker and the Rust construction.

Usage: python3 -I tools/parity.py <path-to-construct-binary>

For the local genesis and each planted defect below, the tool copies `registry/` to a scratch folder,
plants the defect, drafts the proposal, runs both readers, and compares their reports byte for byte.
Construction writes one determination record per case. The tool compares the reports without the
line that names that record, and checks the record itself: the
record fits the shape `PPCN_EVIDENCE_V0` defines, and a planted defect's record marks the expected
row violated. It exits 1 when any report differs, when a record misses, or when a planted defect is
not refused on its file under the row EXPECT names for it (Architecture §6: genesis refuses every
planted defect and names the right rule for each).
"""
from __future__ import annotations

import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PP, PB = "platform-policy/", "platform-behavior/"

# (name, steps). A step is ("replace", file, old, new), ("delete", file),
# ("copy", source, target, old, new), or ("after_draft", file, old, new). A file is written
# <lane>/<file name>; the tool finds it in its kind folder. A copy lands in the target lane, in the
# source's kind folder.
CASES = [
    ("clean genesis", []),
    ("requester supplies a rule", [("replace", PP + "PPAD_V0.md", "{role: rule, sources: [policy]}", "{role: rule, sources: [policy, requester]}")]),
    ("role listed twice", [("replace", PP + "PPAD_V0.md", "{role: proposal_content, sources: [requester]}", "{role: rule, sources: [policy]}")]),
    ("record field listed twice", [("replace", PP + "PPEC_V0.md", "    - {field: consequence, class: determinative, in: every_record}", "    - {field: record_type, class: determinative, in: every_record}")]),
    ("record type not listed", [("replace", PP + "PPEC_V0.md", "record_types: [transformation, construction, acceptance, execution, derivation]", "record_types: [construction]")]),
    ("determinative field made observational", [("replace", PP + "PPEC_V0.md", "{field: consequence, class: determinative", "{field: consequence, class: observational")]),
    ("trace field not defined", [("replace", PP + "PPKC_PLACEMENT_V0.md", "  trace_fields: [provenance]", "  trace_fields: [provenance, origin]")]),
    ("refusal row without observation", [("replace", PP + "PPCN_KIND_VOCABULARY_V0.md", "refuses_when: version_raised_without_semantic_change, evidence: observational", "refuses_when: version_raised_without_semantic_change, evidence: structural")]),
    ("property with observation only", [("replace", PP + "PPCN_EXECUTION_V0.md", "checked: execution, evidence: structural, gap: pending, reason: \"waits for execution\"}", "checked: execution, evidence: observational, gap: pending, reason: \"waits for execution\"}")]),
    ("property names a condition", [("replace", PP + "PPCN_EXECUTION_V0.md", "checked: execution, evidence: structural, gap: pending, reason: \"waits for execution\"}", "checked: execution, refuses_when: run_started_by_event, evidence: structural, gap: pending, reason: \"waits for execution\"}")]),
    ("obligation without assertion", [("replace", PP + "PPCN_EXECUTION_V0.md", "checked: execution, evidence: structural, gap: pending, reason: \"waits for execution\"}", "checked: execution, evidence: structural, reason: \"waits for execution\"}")]),
    ("read surface reach unstated", [("replace", PP + "PPNP_LOCAL_UNSIGNED_V0.md", "reach: local_read_tool_on_same_host", "reach: not_applicable"),
                                     ("replace", PP + "PPNP_LOCAL_UNSIGNED_V0.md", "facilities: [interaction_boundary, inspection_read_surface, transformation]", "facilities: [inspection_read_surface, transformation]")]),
    ("projection contract misnamed", [("replace", PP + "PPPJ_KIND_INDEX_V0.md", "projection: kind_index", "projection: identity_index")]),
    ("vocabulary names a missing contract", [("replace", PP + "PPKV_V0.md", "{kind: placement, contract: platform::PPKC_PLACEMENT_V0}", "{kind: placement, contract: platform::PPKC_NOPE_V0}")]),
    ("authority constitutes itself", [("replace", PP + "PPAU_PLATFORM_V0.md", "  constituted_by: platform::PPAU_OWNER_V0", "  constituted_by: platform::PPAU_PLATFORM_V0")]),
    ("superseded identity still named", [("replace", PP + "PPCN_EXECUTION_V0.md", "    accepted_by: [platform_architect]", "    accepted_by: [platform_architect]\n    supersedes: platform::PPCN_CLOSURE_AUTHORITY_V0")]),
    ("placement adds a coordinator", [("replace", PB + "PBPL_LOCAL_UNSIGNED_V0.md", "  roles: [worker, evidence_store]", "  roles: [coordinator, worker, evidence_store]")]),
    ("governance read removed", [("delete", PB + "PBRO_GOVERNANCE_OF_V0.md")]),
    ("no read about a named artifact", [("replace", PB + "PBRO_ARTIFACT_BY_IDENTITY_V0.md", "    identity: {required: true, holds: identity}", "    kind: {required: true, holds: kind}")]),
    ("restart rule without attempts", [("replace", PB + "PBRC_LOCAL_UNSIGNED_V0.md", "  attempts: not_recorded", "  attempts: resume")]),
    ("an effect that does nothing", [("replace", PB + "PBEF_LOCAL_UNSIGNED_V0.md", "  effects: none", "  effects:\n    observing: false")]),
    ("an ungoverned outside change", [("replace", PB + "PBEF_LOCAL_UNSIGNED_V0.md", "  effects: none", "  effects:\n    observing: true\n    mutating: allowed")]),
    ("behavior claims genesis", [("replace", PB + "PBST_LOCAL_UNSIGNED_V0.md", "    governed_by: [platform::PPNP_LOCAL_UNSIGNED_V0]", "    governed_by: genesis")]),
    ("unknown kind", [("replace", PB + "PBST_LOCAL_UNSIGNED_V0.md", "  kind: state_and_storage", "  kind: storage")]),
    ("unresolved reference", [("replace", PB + "PBRO_ARTIFACTS_BY_KIND_V0.md", "reads: [platform::PPPJ_KIND_INDEX_V0]", "reads: [platform::PPPJ_MISSING_V0]")]),
    ("read of a behavior artifact", [("replace", PB + "PBRO_ARTIFACTS_BY_KIND_V0.md", "reads: [platform::PPPJ_KIND_INDEX_V0]", "reads: [platform::PBST_LOCAL_UNSIGNED_V0]")]),
    ("undeclared declaration field", [("replace", PB + "PBBG_LOCAL_UNSIGNED_V0.md", "  budgets: none", "  budgets: none\n  limit: 5")]),
    ("bytes differ from the proposal", [("after_draft", PB + "PBUP_LOCAL_UNSIGNED_V0.md", "  switch: stop_and_switch", "  switch: each_node_accepts_and_switches")]),
    ("two files declare one identity", [("copy", PB + "PBUP_LOCAL_UNSIGNED_V0.md", PB + "PBUP_COPY.md", "# PBUP", "# PBUP copy,")]),
    ("policy artifact among candidates", [("copy", PP + "PPPJ_KIND_INDEX_V0.md", PB + "PPPJ_EXTRA_V0.md", "PPPJ_KIND_INDEX_V0", "PPPJ_EXTRA_V0")]),
    ("authority without jurisdiction", [("replace", PP + "PPAU_PLATFORM_V0.md", "      - placement\n", "")]),
    ("governed by an operational artifact", [("replace", PB + "PBPL_LOCAL_UNSIGNED_V0.md", "      - platform::PPEP_LOCAL_UNSIGNED_V0", "      - platform::PBST_LOCAL_UNSIGNED_V0")]),
    ("selected projection without a contract", [("delete", PP + "PPPJ_STORE_INDEX_V0.md")]),
    ("two authorities claim one decision", [("replace", PP + "PPAU_OWNER_V0.md", "decisions: [accept_profile_change, constitute_authority]", "decisions: [accept_profile_change, constitute_authority, accept_platform_policy_change]")]),
    ("profile authority governs a candidate", [("replace", PB + "PBPL_LOCAL_UNSIGNED_V0.md", "    authority: platform::PPAU_PLATFORM_V0", "    authority: platform::PPAU_OWNER_V0")]),
    ("vocabulary lists a kind twice", [("replace", PP + "PPKV_V0.md", "    - {kind: budget, code: PBBG, lane: platform_behavior, governance_assertion: required, category: normative, provenance_values: [authored]}", "    - {kind: budget, code: PBBG, lane: platform_behavior, governance_assertion: required, category: normative, provenance_values: [authored]}\n    - {kind: budget, code: PBBG, lane: platform_behavior, governance_assertion: required, category: normative, provenance_values: [authored]}")]),
    ("row names a condition nothing evaluates", [("replace", PP + "PPCN_KIND_VOCABULARY_V0.md", "refuses_when: version_raised_without_semantic_change, evidence: observational", "refuses_when: version_raised_quietly, evidence: observational")]),
    ("constitution redefines a built-in condition", [("replace", PP + "PPCN_KIND_VOCABULARY_V0.md", "    - condition: vocabulary_and_registry_disagree\n      over: closure", "    - condition: kind_absent_or_unregistered\n      over: closure")]),
]


# The row each planted defect must name, by its requirement, on the file it plants (Architecture §6).
# A defect a field definition already rules out is refused under EN-2, among the rows that share its
# condition.
EXPECT = {
    "requester supplies a rule": ("PPAD_V0.md", "EN-2"),
    "role listed twice": ("PPAD_V0.md", "EN-2"),
    "record field listed twice": ("PPEC_V0.md", "EN-2"),
    "record type not listed": ("PPEC_V0.md", "EN-2"),
    "determinative field made observational": ("PPEC_V0.md", "EV-5"),
    "trace field not defined": ("PPKC_PLACEMENT_V0.md", "EN-2"),
    "refusal row without observation": ("PPCN_KIND_VOCABULARY_V0.md", "EN-5"),
    "property with observation only": ("PPCN_EXECUTION_V0.md", "EN-5"),
    "property names a condition": ("PPCN_EXECUTION_V0.md", "EN-5"),
    "obligation without assertion": ("PPCN_EXECUTION_V0.md", "EN-1"),
    "read surface reach unstated": ("PPNP_LOCAL_UNSIGNED_V0.md", "IN-15"),
    "projection contract misnamed": ("PPPJ_KIND_INDEX_V0.md", "PJ-3"),
    "vocabulary names a missing contract": ("PPKV_V0.md", "ID-14"),
    "authority constitutes itself": ("PPAU_PLATFORM_V0.md", "CA-2"),
    "superseded identity still named": ("PPKC_AUTHORITY_V0.md", "SU-1"),
    "placement adds a coordinator": ("PBPL_LOCAL_UNSIGNED_V0.md", "NP-6"),
    "governance read removed": ("PBRO_ARTIFACTS_BY_KIND_V0.md", "IN-6"),
    "no read about a named artifact": ("PBRO_ARTIFACT_BY_IDENTITY_V0.md", "IN-6"),
    "restart rule without attempts": ("PBRC_LOCAL_UNSIGNED_V0.md", "EN-2"),
    "an effect that does nothing": ("PBEF_LOCAL_UNSIGNED_V0.md", "EN-2"),
    "an ungoverned outside change": ("PBEF_LOCAL_UNSIGNED_V0.md", "EN-2"),
    "behavior claims genesis": ("PBST_LOCAL_UNSIGNED_V0.md", "KV-10"),
    "unknown kind": ("PBST_LOCAL_UNSIGNED_V0.md", "KV-2"),
    "unresolved reference": ("PBRO_ARTIFACTS_BY_KIND_V0.md", "ID-14"),
    "read of a behavior artifact": ("PBRO_ARTIFACTS_BY_KIND_V0.md", "GO-5"),
    "undeclared declaration field": ("PBBG_LOCAL_UNSIGNED_V0.md", "MB-11"),
    "bytes differ from the proposal": ("PBUP_LOCAL_UNSIGNED_V0.md", "GC-4"),
    "two files declare one identity": ("PBUP_COPY.md", "ID-4"),
    "policy artifact among candidates": ("PPPJ_EXTRA_V0.md", "SN-7"),
    "authority without jurisdiction": ("PBPL_LOCAL_UNSIGNED_V0.md", "CA-11"),
    "governed by an operational artifact": ("PBPL_LOCAL_UNSIGNED_V0.md", "GO-6"),
    "selected projection without a contract": ("PPNP_LOCAL_UNSIGNED_V0.md", "PJ-1"),
    "two authorities claim one decision": ("PPAU_OWNER_V0.md", "CA-3"),
    "profile authority governs a candidate": ("PPNP_LOCAL_UNSIGNED_V0.md", "CA-4"),
    "vocabulary lists a kind twice": ("PPKV_V0.md", "KV-3"),
    "row names a condition nothing evaluates": ("PPCN_KIND_VOCABULARY_V0.md", "EN-11"),
    "constitution redefines a built-in condition": ("PPCN_KIND_VOCABULARY_V0.md", "EN-11"),
}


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
        elif file.removesuffix(".md") in line and ident.search(line):
            return True
    return False


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) < 1:
        raise SystemExit(f"anchor not found in {path.name}: {old!r}")
    path.write_text(text.replace(old, new) if old.startswith("PPPJ_") else text.replace(old, new, 1))


def genesis_only(registry: Path) -> None:
    """Keep only the files the frozen genesis proposal lists, so the cases start from genesis even
    after later changes add new versions to the registry."""
    listed = set(re.findall(r"file: \.\./registry/(\S+),", (REPO / "proposals/GENESIS_LOCAL_UNSIGNED_V0.yaml").read_text()))
    for f in list(registry.glob("*/*/*.md")):
        if str(f.relative_to(registry)) not in listed:
            f.unlink()


def locate(registry: Path, short: str) -> Path:
    lane, name = short.split("/", 1)
    found = list((registry / lane).glob(f"*/{name}"))
    if len(found) != 1:
        raise SystemExit(f"{short} matches {len(found)} files in the registry")
    return found[0]


def refile(registry: Path) -> None:
    """Move each file into the folder of the kind it declares, as a person filing it would."""
    for f in list(registry.glob("*/*/*.md")):
        kinds = re.findall(r"^  kind: (\S+)$", f.read_text(), re.M)
        if kinds and kinds[0].upper() != f.parent.name:
            target = f.parent.parent / kinds[0].upper() / f.name
            target.parent.mkdir(parents=True, exist_ok=True)
            f.rename(target)


def checker():
    spec = importlib.util.spec_from_file_location("check_lanes", REPO / "tools/check_lanes.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def record_misses(evidence: Path, name: str, lanes) -> list[str]:
    """What is wrong with the one record construction wrote for this case: its shape against the
    determination record `PPCN_EVIDENCE_V0` defines, its consequence, and, for a planted defect,
    the expected row marked violated (Architecture §6)."""
    records = sorted(evidence.glob("*.json"))
    if len(records) != 1:
        return [f"{len(records)} records, expected one"]
    record = json.loads(records[0].read_bytes())
    floor = lanes.read_block(lanes.blocks_in(REPO / "registry/platform-policy/PLATFORM_CONSTITUTION/PPCN_EVIDENCE_V0.md")[0])
    found: list = []
    lanes.fits(record, floor["declaration"]["defines"]["determination_record"], "record", lanes.Run({}, set(), set()), found)
    misses = [f"misfit {c} {path}: {d}" for c, path, d in found]
    d = record.get("determinative", {})
    if not EXPECT.get(name):
        return misses + ([] if d.get("consequence") == "admitted" else [f"consequence {d.get('consequence')}"])
    if not str(d.get("consequence", "")).startswith("refused"):
        misses.append(f"consequence {d.get('consequence')}")
    ident = row(EXPECT[name][1])
    if not any(ident.search(str(r.get("rule"))) and r.get("result") == "violated" for r in d.get("results", [])):
        misses.append(f"no result marks the row for {EXPECT[name][1]} violated")
    return misses


def main(binary: str) -> int:
    binary = str(Path(binary).resolve())
    failed = 0
    lanes = checker()
    for name, steps in CASES:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            shutil.copytree(REPO / "registry", t / "registry")
            reg = t / "registry"
            genesis_only(reg)
            (t / "proposals").mkdir()
            for s in steps:
                if s[0] == "replace":
                    edit(locate(reg, s[1]), s[2], s[3])
                elif s[0] == "delete":
                    locate(reg, s[1]).unlink()
                elif s[0] == "copy":
                    source = locate(reg, s[1])
                    target = reg / s[2].split("/")[0] / source.parent.name / s[2].split("/", 1)[1]
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy(source, target)
                    edit(target, s[3], s[4])
            refile(reg)
            prop = "proposals/GENESIS_LOCAL_UNSIGNED_V0.yaml"
            subprocess.run([sys.executable, "-I", str(REPO / "tools/draft_proposal.py"), "registry", "GENESIS_LOCAL_UNSIGNED_V0",
                            "platform::PPNP_LOCAL_UNSIGNED_V0", "platform_architect", prop], cwd=t, capture_output=True, check=True)
            for s in steps:
                if s[0] == "after_draft":
                    edit(locate(reg, s[1]), s[2], s[3])
            py = subprocess.run([sys.executable, "-I", str(REPO / "tools/check_lanes.py"), prop], cwd=t, capture_output=True, text=True)
            rs = subprocess.run([binary, prop, "--evidence", "evidence"], cwd=t, capture_output=True, text=True)
            # Construction ends its report with the record it wrote. The checker writes none.
            report = "".join(line for line in rs.stdout.splitlines(keepends=True) if not line.startswith("recorded "))
            same = py.stdout == report and py.returncode == rs.returncode
            misses = record_misses(t / "evidence", name, lanes)
            caught = py.returncode == 1 or not steps
            if steps:
                file, requirement = EXPECT[name]
                caught = caught and names(py.stdout, file, requirement)
            verdict = "same" if same else "DIFFERENT"
            named = f"  → {EXPECT[name][1]}" if steps else ""
            print(f"{verdict:9} {'refused ' if py.returncode else 'admitted'} {name}{named}")
            if not same:
                failed += 1
                (Path(tempfile.gettempdir()) / "parity_py.txt").write_text(py.stdout + py.stderr)
                (Path(tempfile.gettempdir()) / "parity_rs.txt").write_text(rs.stdout + rs.stderr)
            if not caught:
                failed += 1
                print(f"          expected {EXPECT[name][0]} refused under {EXPECT[name][1]}")
            if misses:
                failed += 1
                print("          record: " + "; ".join(misses))
    print(f"\n{len(CASES)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
