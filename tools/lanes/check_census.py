"""Check that every requirement of the standard belongs to exactly one place.

Run: python3 -I tools/lanes/check_census.py <standard-spec-dir> <proposal.yaml>

The standard's document map (`0z` §2) lists each document's file code and its requirement range.
The tool reads each listed document, and checks that the requirements it finds match the range:
every number from 1 to the last, plus any lettered extra such as TR-15a, and nothing else.

It then reads the constitutions and the claimed profile from the proposal's closure, never from a
folder. Each document with requirements must sit in exactly one place: one constitution restates
it, or the profile's `standard_coverage.not_restated` names it with a reason. Each constitution's
rows must decide exactly its document's requirements. So no two constitutions overlap, and every
requirement is accounted for exactly once.

**One constitution may restate the model instead of a document.** Its rules are none of the standard's
requirements, so the census counts them apart, with how many of them a proposed change would add.

Each constitution takes its document's name: the file name without its code, in capitals, after
`PPCN_`. So `4c_identity_and_addressing.md` gives `PPCN_IDENTITY_AND_ADDRESSING`.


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
    lanes, rows = load("check_lanes"), load("check_rows")
    wrong: list[str] = []
    docs = document_map(spec_dir)
    reqs: dict[str, list[str]] = {}
    for code, (title, prefix, last) in docs.items():
        files = sorted(spec_dir.glob(f"{code}_*.md"))
        if len(files) != 1:
            wrong.append(f"{code}: the map lists it, and {len(files)} files carry its code")
            continue
        found = list(rows.requirements_of(files[0]))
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
    model = [r for i in restated.pop("model", []) for r in blocks[i]["declaration"]["enforcement"]]
    for r in model:
        if r["requirement"] in {q for found in reqs.values() for q in found}:
            wrong.append(f"{r['requirement']}: a rule of the model takes the name of a requirement of the standard")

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
            files = sorted(spec_dir.glob(f"{code}_*.md"))
            if len(files) == 1:
                named = "PPCN_" + files[0].stem.split("_", 1)[1].upper()
                if ident.split("::", 1)[1] != named:
                    wrong.append(f"{ident}: it restates {files[0].name}, so its name is {named}")
            rows = [r["requirement"] for r in blocks[ident]["declaration"].get("enforcement", [])]
            if code in reqs and sorted(rows) != sorted(reqs[code]):
                wrong.append(f"{ident}: its rows differ from {code}'s requirements")

    print(f"standard at revision {coverage.get('revision', 'unnamed')}: {len(owner)} requirements in {len(docs)} documents")
    tally: dict[str, int] = {}
    for place in owner.values():
        key = "restated by a constitution" if place.startswith("restated") else place
        tally[key] = tally.get(key, 0) + 1
    for place, n in sorted(tally.items()):
        print(f"  {n:4} {place}")
    print(f"  {len(restated)} constitutions, {len(left_out)} documents left out")
    if model:
        print(f"  {len(model)} rules of the model beside them, {sum('ahead' in r for r in model)} ahead of the standard")
    if wrong:
        print("refused:\n  " + "\n  ".join(wrong))
        return 1
    print("every requirement belongs to exactly one place")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2])))
