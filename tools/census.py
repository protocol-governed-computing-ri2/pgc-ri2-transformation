"""Check that every requirement of the standard belongs to exactly one place.

Run: python3 -I tools/census.py <standard-spec-dir> <proposal.yaml>

The standard's document map (`0z` §2) lists each document's file code and its requirement range.
The tool reads each listed document, and checks that the requirements it finds match the range:
every number from 1 to the last, plus any lettered extra such as TR-15a, and nothing else.

It then reads the constitutions and the claimed profile from the proposal's closure, never from a
folder. Each document with requirements must sit in exactly one place: one constitution restates
it, or the profile's `standard_coverage.not_restated` names it with a reason. Each constitution's
obligations must equal its document's requirements. So no two constitutions overlap, and every
requirement is accounted for exactly once.

Last, it checks that every condition has a home. Each admitted invariant's `refuses_when` must name
a condition construction reports itself (BUILT_IN), or one exactly one constitution defines in its
`conditions`. A built-in condition must not be defined again. An invariant whose condition nothing
evaluates can never refuse, and the standard calls such an assertion vacuous (EN-5).

The tool prints the count for each place, and exits 1 on any disagreement. It uses only the Python
standard library.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROW = re.compile(r"^\| `(\w+)` \| [^|]+ \| ([^|]+) \| ([^|]+) \|$", re.M)
RANGE = re.compile(r"^([A-Z]{2,3})-1 … \1-(\d+)$")

# The conditions construction reports itself: the field language's, and those of construction's own
# steps. Every other condition must be defined by exactly one constitution.
BUILT_IN = {
    "reference_has_no_exact_match_in_index", "candidate_declares_no_identity", "kind_absent_or_unregistered",
    "envelope_field_missing_or_unlisted", "envelope_value_misfits_definition", "declaration_field_not_defined_by_kind",
    "declaration_value_misfits_contract", "block_part_missing_or_unlisted", "transform_reaches_an_effecting_capability",
    "proposal_carries_policy_artifact", "candidate_differs_from_proposal", "candidate_has_no_block_or_more_than_one",
    "two_candidates_declare_one_identity", "reference_to_superseded_identity", "vocabulary_not_named_by_profile",
    "version_raised_without_semantic_change", "identity_kept_while_canonical_form_changed",
}


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def document_map(spec_dir: Path) -> dict[str, tuple[str, str, int]]:
    """Each document with requirements: file code → (title, prefix, last number)."""
    found = {}
    text = (spec_dir / "0z_open_pgc_standard_document_set.md").read_text()
    for code, title, invariants in ROW.findall(text):
        m = RANGE.match(invariants.strip())
        if m:
            found[code] = (title.strip(), m.group(1), int(m.group(2)))
    return found


def main(spec_dir: Path, proposal: Path) -> int:
    lanes, derive = load("check_lanes"), load("derive_assertions")
    wrong: list[str] = []
    docs = document_map(spec_dir)
    reqs: dict[str, list[str]] = {}
    for code, (title, prefix, last) in docs.items():
        files = sorted(spec_dir.glob(f"{code}_*.md"))
        if len(files) != 1:
            wrong.append(f"{code}: the map lists it, and {len(files)} files carry its code")
            continue
        found = list(derive.requirements_of(files[0]))
        base = {int(re.match(rf"{prefix}-(\d+)", r).group(1)) for r in found if r.startswith(prefix + "-")}
        stray = [r for r in found if not re.fullmatch(rf"{prefix}-\d+[a-z]?", r)]
        if base != set(range(1, last + 1)) or stray:
            wrong.append(f"{code}: the map says {prefix}-1 … {prefix}-{last}, the document holds {', '.join(found)}")
        reqs[code] = found

    prop = lanes.read_proposal(proposal)
    blocks = {}
    for entry in prop["closure"]["policy"]:
        b = lanes.read_block(lanes.blocks_in(proposal.parent / entry["file"])[0])
        blocks[b["envelope"]["identity"]] = b
    profile = blocks.get(prop["closure"]["claimed_profile"])
    if profile is None:
        print(f"refused: the closure lacks the claimed profile {prop['closure']['claimed_profile']}")
        return 1
    coverage = profile["declaration"].get("standard_coverage", {})
    left_out = {e["part"]: e["reason"] for e in coverage.get("not_restated", [])}
    restated: dict[str, list[str]] = {}
    for ident, b in blocks.items():
        if b["envelope"]["kind"] == "platform_constitution":
            restated.setdefault(b["declaration"]["restates"], []).append(ident)

    owner: dict[str, str] = {}
    for code in docs:
        places = [f"restated by {c}" for c in restated.get(code, [])]
        places += [f"left out as {left_out[code]}"] if code in left_out else []
        if len(places) != 1:
            wrong.append(f"{code}: {len(places)} places ({'; '.join(places) or 'none'}), exactly one expected")
        for r in reqs.get(code, []):
            owner[r] = places[0] if places else "nowhere"
    for code in set(restated) | set(left_out):
        if code not in docs:
            wrong.append(f"{code}: named by the closure, but the document map lists no requirements for it")
    for code, idents in restated.items():
        for ident in idents:
            obligations = blocks[ident]["declaration"]["obligations"]
            if code in reqs and sorted(obligations) != sorted(reqs[code]):
                wrong.append(f"{ident}: its obligations differ from {code}'s requirements")

    print(f"standard at revision {coverage.get('revision', 'unnamed')}: {len(owner)} requirements in {len(docs)} documents")
    tally: dict[str, int] = {}
    for place in owner.values():
        key = "restated by a constitution" if place.startswith("restated") else place
        tally[key] = tally.get(key, 0) + 1
    for place, n in sorted(tally.items()):
        print(f"  {n:4} {place}")
    print(f"  {len(restated)} constitutions, {len(left_out)} documents left out")
    homes: dict[str, list[str]] = {}
    for ident, b in blocks.items():
        if b["envelope"]["kind"] == "platform_constitution":
            for c in dict.fromkeys(e["condition"] for e in b["declaration"].get("conditions", [])):
                homes.setdefault(c, []).append(ident)
    unevaluated = []
    for c, idents in sorted(homes.items()):
        if c in BUILT_IN:
            wrong.append(f"{c}: construction reports it itself, and {', '.join(idents)} defines it again")
        elif len(idents) > 1:
            wrong.append(f"{c}: defined by {len(idents)} constitutions, {', '.join(idents)}")
    named = 0
    for ident, b in blocks.items():
        d = b["declaration"]
        if b["envelope"]["kind"] == "platform_invariant" and "refuses_when" in d:
            named += 1
            c = d["refuses_when"]
            if c not in BUILT_IN and c not in homes:
                unevaluated.append(f"{ident} ({d['checked']}): nothing evaluates {c}")
    print(f"  {named} refusal invariants: {len(homes)} conditions defined by constitutions, {len(BUILT_IN)} built in")
    wrong += sorted(unevaluated)
    if wrong:
        print("refused:\n  " + "\n  ".join(wrong))
        return 1
    print("every requirement belongs to exactly one place, and every condition has a home")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2])))
