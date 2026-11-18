"""Apply the capability map to one checklist, and compare the result with a proposal.

Usage: python3 -I tools/implied_set.py <checklist.md> <map.md> <proposal.yaml>

The tool works out every read operation and capability the checklist's answers imply. It refuses
when an applying row's need fails. It then lists each implied artifact the proposal leaves out, and
each read operation or capability the proposal lists that no answer implies. It reads only the three
files it is given. Exit 0 means the proposal matches the map.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


seeds = load("checklist_seeds")
lanes = load("check_lanes")
ROW = re.compile(r"^\| ([A-Z]\d*-\d+) · (.+?) \| `([a-z_]+::[A-Z0-9_]+)` \| (.+?) \|$")
MAPPED = ("PBRO_", "PBCT_", "PBCS_")


def answers(checklist: Path) -> dict:
    """Each item's chosen answers: a set of labels, or the values of a value item."""
    _, items = seeds.read_items(checklist.read_text(encoding="utf-8"))
    out = {}
    for item in items:
        facts = seeds.parse_facts(item)
        given, _ = seeds.parse_answers(item, facts["type"])
        if facts["type"] == "value":
            out[item["id"]] = given
        elif isinstance(given, dict):
            out[item["id"]] = {k for k, v in flat(given) if v is True}
        else:
            out[item["id"]] = set(given)
    return out


def flat(options: dict):
    for k, v in options.items():
        if isinstance(v, dict):
            yield from flat(v)
        else:
            yield k, v


def holds(given: dict, item: str, answer: str) -> bool:
    if item not in given:
        raise ValueError(f"the map names {item}, which the checklist lacks")
    value = given[item]
    if isinstance(value, dict):
        key, _, want = answer.partition(": ")
        if want == "a number":
            return isinstance(value.get(key), int)
        return str(value.get(key)) == want
    return any(a.strip() in value for a in answer.split(" or "))


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__, file=sys.stderr)
        return 2
    checklist, map_file, proposal = (Path(a) for a in argv[1:])
    try:
        given = answers(checklist)
        implied: dict[str, list[str]] = {}
        unmet = []
        rows = [ROW.match(l) for l in map_file.read_text(encoding="utf-8").splitlines()]
        rows = [r for r in rows if r]
        if not rows:
            raise ValueError("the map holds no rows")
        for r in rows:
            item, answer, ident, needs = r.groups()
            if not holds(given, item, answer):
                continue
            implied.setdefault(ident, []).append(item)
            for need in ([] if needs == "—" else needs.split("; ")):
                n_item, _, n_answer = need.partition(" · ")
                if not holds(given, n_item, n_answer):
                    unmet.append(f"{ident} needs {need}")
        if unmet:
            raise ValueError("the answers contradict each other: " + "; ".join(unmet))
        listed = {e["identity"] for e in lanes.read_proposal(proposal)["candidates"]}
    except (ValueError, seeds.Refusal) as e:
        print(f"refused: {e}")
        return 1
    mapped = {i for i in listed if i.split("::", 1)[1].startswith(MAPPED)}
    print(f"{checklist.name} implies {len(implied)} artifacts:")
    for ident, items in sorted(implied.items()):
        print(f"  {'listed ' if ident in listed else 'MISSING'} {ident}  ({', '.join(sorted(set(items)))})")
    extra = sorted(mapped - implied.keys())
    for ident in extra:
        print(f"  EXTRA   {ident}  (no answer implies it)")
    missing = [i for i in implied if i not in listed]
    return 1 if missing or extra else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
