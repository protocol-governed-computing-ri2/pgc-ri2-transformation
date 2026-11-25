"""Apply the capability map to one platform ledger, and compare the result with a proposal.

Usage: python3 -I tools/ledger/implied_set.py <platform ledger.md> <map.md> <proposal.yaml>

The tool works out every read operation and capability the ledger's answers imply. It refuses
when an applying row's need fails. It then lists each implied artifact the proposal leaves out, and
each read operation or capability the proposal lists that no answer implies.

It also checks the kinds the platform admits (A-2). The kind vocabulary the proposal lists must name
exactly the codes A-2 admits. The proposal must list the kind contract of each kind the vocabulary
names, and no other. It reads only the three files it is given, and the vocabulary the proposal
lists. Exit 0 means the proposal matches the map and A-2.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(role: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / role / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ledger = load("ledger", "ledger")
lanes = load("checker", "check_lanes")
ROW = re.compile(r"^\| ([A-Z]\d*-\d+) · (.+?) \| `([a-z_]+::[A-Z0-9_]+)` \| (.+?) \|$")
MAPPED = ("PBRO_", "PBCT_", "PBCS_")


def answers(path: Path) -> dict:
    """Each question's chosen answers: a set of options, or the values of a value question."""
    out = {}
    for qid, q in ledger.questions(path).items():
        q["answer"] = ledger.read_yaml(q["raw"]) if q["raw"] is not None else None
        if q["mark"] == "value":
            out[qid] = q["answer"] or {}
        else:
            out[qid] = set(ledger.chosen(q))
    return out


def holds(given: dict, item: str, answer: str) -> bool:
    if item not in given:
        raise ValueError(f"the map names {item}, which the ledger lacks")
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
    led, map_file, proposal = (Path(a) for a in argv[1:])
    try:
        given = answers(led)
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
    except ValueError as e:
        print(f"refused: {e}")
        return 1
    mapped = {i for i in listed if i.split("::", 1)[1].startswith(MAPPED)}
    print(f"{led.name} implies {len(implied)} artifacts:")
    for ident, items in sorted(implied.items()):
        print(f"  {'listed ' if ident in listed else 'MISSING'} {ident}  ({', '.join(sorted(set(items)))})")
    extra = sorted(mapped - implied.keys())
    for ident in extra:
        print(f"  EXTRA   {ident}  (no answer implies it)")
    missing = [i for i in implied if i not in listed]
    return 1 if missing or extra or not admitted_kinds(led, proposal) else 0


def admitted_kinds(led: Path, proposal: Path) -> bool:
    """True when the proposal's kind vocabulary and kind contracts match the kinds A-2 admits."""
    q = ledger.questions(led)["A-2"]
    q["answer"] = ledger.read_yaml(q["raw"]) if q["raw"] is not None else None
    codes = {o.split()[0] for o in ledger.chosen(q)}
    prop = lanes.read_proposal(proposal)
    entries = prop["closure"]["policy"] + prop["candidates"]
    vocabularies = [e for e in entries if e["identity"].split("::", 1)[1].startswith("PPKV_")]
    if len(vocabularies) != 1:
        print(f"  the proposal lists {len(vocabularies)} kind vocabularies, and must list one")
        return False
    text = (proposal.parent / vocabularies[0]["file"]).read_text(encoding="utf-8")
    block = re.search(r"^```yaml\n(.*?)^```", text, re.S | re.M).group(1)
    vocabulary = ledger.read_yaml(block)["declaration"]["vocabulary"]
    named = {v["code"] for v in vocabulary}
    contracts = {f"platform::PPKC_{v['kind'].upper()}_V0" for v in vocabulary}
    listed = {e["identity"] for e in entries if e["identity"].split("::", 1)[1].startswith("PPKC_")}
    wrong = [f"A-2 admits {c}, and the vocabulary leaves it out" for c in sorted(codes - named)]
    wrong += [f"the vocabulary names {c}, which A-2 does not admit" for c in sorted(named - codes)]
    wrong += [f"the proposal leaves out {c}" for c in sorted(contracts - listed)]
    wrong += [f"the proposal lists {c}, a contract for no admitted kind" for c in sorted(listed - contracts)]
    for w in wrong:
        print(f"  KIND    {w}")
    if not wrong:
        print(f"A-2 admits {len(codes)} kinds, and the proposal lists the vocabulary and the contract of each")
    return not wrong


if __name__ == "__main__":
    sys.exit(main(sys.argv))
