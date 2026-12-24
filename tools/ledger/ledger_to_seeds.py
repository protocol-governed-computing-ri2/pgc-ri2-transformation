"""Generate a platform's seeds from its platform ledger (`design/4a_design_dossier_process.md`).

    python3 -I tools/ledger/ledger_to_seeds.py <template> <ledger> <decisions> <output-dir>

The tool checks the ledger first (`tools/ledger/check_ledger.py`), then writes one seed per platform lane: the
policy seed holds every question that seeds a `PP` kind, the behavior seed every question that
seeds a `PB` kind, and the binding seed every question that seeds a `PE` kind. A `configuration` question seeds no kind, and goes to the deployment file, which
stays out of the snapshot. A question that seeds nothing, such as the platform's purpose, goes to no
seed. Every output is generated, never edited.

Each seed entry keeps every option of its question: `true` when chosen, `false` when not, and
`null` while undecided, either because the answer is `~` or because X-1 lists the option as
`undecided`. An entry is decided when it holds no `null`. Seeds are drafts of the lanes, so the tool
writes them for an incomplete ledger. It refuses, and writes nothing, when the ledger misses its
template, an answer misses its shape, or an answer has no entry in the decision log. It prints any
other finding, such as an unmet `requires`, and still writes. Uses only the Python standard library.
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import ledger  # noqa: E402

LANES = {"PP": "platform_policy", "PB": "platform_behavior", "PE": "platform_binding", "DEPLOY": "deployment"}
SEED_PREFIX = {"PP": "SEED_POLICY_", "PB": "SEED_BEHAVIOR_", "PE": "SEED_BINDING_", "DEPLOY": "DEPLOYMENT_"}
BLOCKING = ("template", "shape", "decisions")


def emit(value, indent: int) -> list[str]:
    pad = "  " * indent
    if isinstance(value, dict):
        if not value:
            return [pad + "{}"]
        out = []
        for key, sub in value.items():
            if isinstance(sub, (dict, list)) and sub:
                out.append(f"{pad}{json.dumps(str(key))}:")
                out.extend(emit(sub, indent + 1))
            else:
                out.append(f"{pad}{json.dumps(str(key))}: {scalar(sub)}")
        return out
    if isinstance(value, list):
        if not value:
            return [pad + "[]"]
        return [f"{pad}- {scalar(v)}" for v in value]
    return [pad + scalar(value)]


def scalar(value) -> str:
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, (dict, list)) and not value:
        return "{}" if isinstance(value, dict) else "[]"
    if isinstance(value, int):
        return str(value)
    return json.dumps(value)


def marks(options: list[str], answer, undecided: set[str]) -> dict:
    """Each option, marked true, false, or null while undecided."""
    if answer is None:
        return {o: None for o in options}
    picked = [answer] if isinstance(answer, str) else answer
    return {o: (None if o in undecided else o in picked) for o in options}


def entry(q: dict, undecided: set[str]) -> dict:
    a = q["answer"]
    opts = q["options"]
    if isinstance(opts, dict):
        answers = {g: marks(o, None if a is None else (a.get(g) or []), undecided) for g, o in opts.items()}
        flat = [v for g in answers.values() for v in g.values()]
    elif opts is not None:
        answers = marks(opts, a, undecided)
        flat = list(answers.values())
    elif q["mark"] == "value":
        answers = {k: (None if a is None else a.get(k)) for k in q["fields"]}
        flat = list(answers.values())
    else:
        answers = a if a is not None else []
        flat = [] if a is not None else [None]
    decided = None not in flat
    if q["mark"] == "one" and opts is not None:
        decided = decided and list(answers.values()).count(True) == 1
    return {
        "question": q["asks"],
        "type": q["mark"],
        "class": "configuration" if q["facts"]["configuration"] else "semantic",
        "seeds": q["facts"]["seeds"],
        "decided": decided,
        "requires": q["facts"]["requires"],
        "answers": answers,
    }


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__, file=sys.stderr)
        return 2
    template, led, dec, out_dir = Path(argv[1]), Path(argv[2]), Path(argv[3]), Path(argv[4])
    with contextlib.redirect_stdout(io.StringIO()) as report:
        ledger.check(template, led, dec)
    found = re.findall(r"^(\w+): (\d+) finding", report.getvalue(), re.M)
    blocking = [k for k, n in found if k in BLOCKING and int(n)]
    if blocking:
        print(report.getvalue())
        print(f"refused: the ledger has {', '.join(blocking)} findings, so no seed is written")
        return 1
    for k, n in found:
        if int(n):
            print(f"note: the ledger has {n} {k} finding{'s' if int(n) > 1 else ''}; run check_ledger.py check to read it")

    identity = ledger.header(led)["identity"]
    qs = ledger.questions(led)
    for q in qs.values():
        q["answer"] = ledger.read_yaml(q["raw"]) if q["raw"] is not None else None
    undecided: dict[str, set[str]] = {}
    for item in qs.get("X-1", {}).get("answer") or []:
        for qid in item.get("blocks") or []:
            undecided.setdefault(qid, set()).update(item.get("undecided") or [])

    seeds: dict[str, dict] = {lane: {} for lane in LANES}
    for qid, q in qs.items():
        if qid.startswith("X-"):
            continue
        if q["facts"]["configuration"]:
            lane = "DEPLOY"
        elif q["facts"]["seeds"]:
            lane = q["facts"]["seeds"][0][:2]
        else:
            continue
        seeds[lane][qid] = entry(q, undecided.get(qid, set()))

    namespace, name = identity.split("::", 1)
    stem = name.removeprefix("PLATFORM_LEDGER_")
    digest = hashlib.sha256(led.read_bytes()).hexdigest()
    out_dir.mkdir(parents=True, exist_ok=True)
    for lane, entries in seeds.items():
        seed_name = f"{SEED_PREFIX[lane]}{stem}"
        document = {
            "identity": f"{namespace}::{seed_name}",
            "lane": LANES[lane],
            "generated_from": identity,
            "ledger_sha256": digest,
            "items": entries,
        }
        top = "deployment" if lane == "DEPLOY" else "seed"
        lines = ["# Generated from the platform ledger. Do not edit.", f"{top}:"] + emit(document, 1)
        (out_dir / f"{seed_name}.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"wrote {out_dir / f'{seed_name}.yaml'}")
        open_ = sorted(i for i, e in entries.items() if not e["decided"])
        print(f"{seed_name}: {len(entries)} items, undecided: {', '.join(open_) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(ledger.guarded("tools/ledger/ledger_to_seeds.py", main, sys.argv))
