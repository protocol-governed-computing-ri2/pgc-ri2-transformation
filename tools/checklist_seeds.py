"""Generate the two platform seeds from a platform checklist.

A person owns the checklist. This tool reads it and writes one seed per platform lane: the policy
seed holds every item that seeds a `PP` kind, and the behavior seed every item that seeds a `PB`
kind. Configuration items seed no kind. They go to a separate deployment file, which stays out of
the snapshot. Every output is generated, never edited.

The tool refuses, and writes nothing, when:
  - an item heading is malformed or an item id repeats;
  - an item's fact line names an unknown answer type;
  - a `one` item has more than one `[x]`, or mixes `[x]` with `[?]`;
  - an item seeds kinds of two lanes, or a non-configuration item seeds no kind;
  - a configuration item names a kind;
  - an item `requires` an item that does not exist.

Usage: checklist_seeds.py <checklist.md> <output-dir>
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

TYPES = ("one", "any", "value", "open")
LANES = {"PP": "platform_policy", "PB": "platform_behavior", "DEPLOY": "deployment"}
SEED_PREFIX = {"PP": "SEED_POLICY_", "PB": "SEED_BEHAVIOR_", "DEPLOY": "DEPLOYMENT_"}

ITEM_HEADING = re.compile(r"^#{3,4} ([A-Z]\d*-\d+) · (.+)$")
BOX = re.compile(r"^(\s*)- \[([ x?])\] (.+)$")
GROUP = re.compile(r"^- ([a-z_]+):$")
VALUE = re.compile(r"^- ([a-z_]+): (.+)$")


class Refusal(Exception):
    pass


def strip_ticks(text: str) -> str:
    return text.replace("`", "").strip()


def read_items(text: str) -> tuple[str, list[dict]]:
    identity = None
    items: list[dict] = []
    seen: set[str] = set()
    current: dict | None = None
    in_fence = False

    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if identity is None and line.startswith("identity: "):
            identity = strip_ticks(line[len("identity: "):])
            continue
        if line.startswith("#"):
            current = None
            match = ITEM_HEADING.match(line)
            if match:
                item_id, question = match.groups()
                if item_id in seen:
                    raise Refusal(f"item {item_id} appears twice")
                seen.add(item_id)
                current = {"id": item_id, "question": question, "facts": None, "lines": []}
                items.append(current)
            continue
        if current is None or not line.strip() or line.startswith(">"):
            continue
        if current["facts"] is None:
            current["facts"] = line
        else:
            current["lines"].append(line)

    if identity is None:
        raise Refusal("the checklist declares no identity")
    return identity, items


def parse_facts(item: dict) -> dict:
    if item["facts"] is None:
        raise Refusal(f"item {item['id']} has no fact line")
    parts = [p.strip() for p in item["facts"].split(" · ")]
    kind = strip_ticks(parts[0])
    if kind not in TYPES:
        raise Refusal(f"item {item['id']} has unknown answer type {parts[0]!r}")
    facts = {"type": kind, "seeds": [], "class": "semantic", "requires": [], "traces": ""}
    for part in parts[1:]:
        if part.startswith("seeds "):
            facts["seeds"] = [strip_ticks(s) for s in part[len("seeds "):].split(",")]
        elif part == "configuration":
            facts["class"] = "configuration"
        elif part.startswith("requires "):
            facts["requires"] = [r.strip() for r in part[len("requires "):].split(",")]
        elif part.startswith("traces "):
            facts["traces"] = part[len("traces "):]
        else:
            raise Refusal(f"item {item['id']} has an unknown fact {part!r}")
    if facts["class"] == "configuration":
        if facts["seeds"]:
            raise Refusal(f"item {item['id']} is configuration and names {facts['seeds']}; configuration seeds no kind")
        facts["lane"] = "DEPLOY"
        return facts
    lanes = {code[:2] for code in facts["seeds"]}
    if len(lanes) != 1 or not lanes <= LANES.keys() - {"DEPLOY"}:
        raise Refusal(f"item {item['id']} seeds {facts['seeds']}, which is not exactly one platform lane")
    facts["lane"] = lanes.pop()
    return facts


MARK = {"x": True, " ": False, "?": None}


def parse_answers(item: dict, kind: str) -> tuple[dict | list, bool]:
    """Return the answers and whether the item is decided."""
    lines = item["lines"]
    if kind == "open":
        needs = [strip_ticks(l[2:]) for l in lines if l.startswith("- ")]
        return ([] if needs == ["none"] else needs), True
    if kind == "value":
        values = {}
        for line in lines:
            match = VALUE.match(line)
            if not match:
                raise Refusal(f"item {item['id']} has a malformed value line {line!r}")
            key, value = match.groups()
            values[key] = int(value) if value.isdigit() else strip_ticks(value)
        return values, True

    options: dict = {}
    group: dict | None = None
    for line in lines:
        match = GROUP.match(line)
        if match:
            group = {}
            options[match.group(1)] = group
            continue
        match = BOX.match(line)
        if not match:
            raise Refusal(f"item {item['id']} has a malformed answer line {line!r}")
        indent, mark, label = match.groups()
        target = group if (indent and group is not None) else options
        target[strip_ticks(label)] = MARK[mark]

    flat = [v for v in _leaves(options)]
    decided = None not in flat
    if kind == "one":
        chosen = flat.count(True)
        if chosen > 1:
            raise Refusal(f"item {item['id']} is `one` and has {chosen} answers chosen")
        if chosen == 1 and not decided:
            raise Refusal(f"item {item['id']} is `one` and mixes a chosen answer with undecided ones")
        decided = chosen == 1
    return options, decided


def _leaves(options: dict):
    for value in options.values():
        if isinstance(value, dict):
            yield from _leaves(value)
        else:
            yield value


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


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    source = Path(argv[1])
    out_dir = Path(argv[2])
    data = source.read_bytes()
    try:
        identity, items = read_items(data.decode("utf-8"))
        known = {item["id"] for item in items}
        seeds: dict[str, dict] = {lane: {} for lane in LANES}
        for item in items:
            facts = parse_facts(item)
            for required in facts["requires"]:
                if required not in known:
                    raise Refusal(f"item {item['id']} requires {required}, which does not exist")
            answers, decided = parse_answers(item, facts["type"])
            entry = {
                "question": item["question"],
                "type": facts["type"],
                "class": facts["class"],
                "seeds": facts["seeds"],
                "decided": decided,
                "requires": facts["requires"],
                "answers": answers,
            }
            seeds[facts["lane"]][item["id"]] = entry
    except Refusal as refusal:
        print(f"refused: {refusal}", file=sys.stderr)
        return 1

    namespace, name = identity.split("::", 1)
    stem = name.removeprefix("CHECKLIST_")
    digest = hashlib.sha256(data).hexdigest()
    out_dir.mkdir(parents=True, exist_ok=True)
    for lane, entries in seeds.items():
        seed_name = SEED_PREFIX[lane] + stem
        document = {
            "identity": f"{namespace}::{seed_name}",
            "lane": LANES[lane],
            "generated_from": identity,
            "checklist_sha256": digest,
            "items": entries,
        }
        top = "deployment" if lane == "DEPLOY" else "seed"
        lines = ["# Generated from the checklist. Do not edit.", f"{top}:"] + emit(document, 1)
        (out_dir / f"{seed_name}.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")
        undecided = sorted(i for i, e in entries.items() if not e["decided"])
        print(f"{seed_name}: {len(entries)} items, undecided: {', '.join(undecided) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
