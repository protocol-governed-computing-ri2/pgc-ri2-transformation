"""Generate a platform's own lane artifacts from its seeds (TR-11).

    python3 -I tools/lanes/seeds_to_platform_lanes.py <policy seed> <behavior seed> <lane map> <registry>

The seeds hold every platform answer as data (`tools/ledger/ledger_to_seeds.py`). The lane map,
`catalogs/PLATFORM_LANE_MAP.md`, holds the rules that turn answers into declaration fields. The
tool applies the rules and writes each artifact the map names into `<registry>/<lane>/<KIND>/`,
under the platform's name. It holds no content: every value comes from a seed or from the map.

It refuses, and writes nothing, when a rule reads an item the platform has not decided, a `one`
finds no choice or several, or `values` does not list the chosen option. It names every refusal at
once, each with the artifact, the field and the item. An artifact with `only_when` is written only
when the platform chose that option, and its file is removed otherwise. Every artifact it writes
says it was generated, and nobody edits it. The same seeds and map always give the same bytes. Uses
only the Python standard library.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import check_ledger as ledger  # noqa: E402

TOOL = "tools/lanes/seeds_to_platform_lanes.py"
LINE = re.compile(r'^( *)(?:("(?:[^"\\]|\\.)*"):(?: (.*))?|- (.*))$')


class Refused(Exception):
    pass


def read_seed(text: str) -> dict:
    """A seed file, as `ledger_to_seeds.py` writes it: quoted keys, JSON scalars, two-space indents."""
    lines = [ln for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    root = lines[0].rstrip(":")

    def parse(i: int, indent: int):
        out: dict | list | None = None
        while i < len(lines):
            m = LINE.match(lines[i])
            if not m or len(m.group(1)) != indent:
                break
            if m.group(4) is not None:
                out = out if isinstance(out, list) else []
                out.append(json.loads(m.group(4)))
                i += 1
                continue
            out = out if isinstance(out, dict) else {}
            key = json.loads(m.group(2))
            if m.group(3) is not None:
                out[key] = json.loads(m.group(3))
                i += 1
            else:
                out[key], i = parse(i + 1, indent + 2)
        return out, i

    return {root: parse(1, 2)[0]}


def word(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


RULES = ("one", "chosen", "key", "has", "value", "each", "when")


def is_rule(x) -> bool:
    return isinstance(x, dict) and len([k for k in x if k in RULES]) == 1


def evaluate(rule, items: dict, platform: str, where: str):
    """Work out one field from the seed items."""
    if not is_rule(rule):
        worked = {k: evaluate(v, items, platform, f"{where}.{k}") for k, v in rule.items()}
        return {k: v for k, v in worked.items() if v is not None}

    def answers(qid: str):
        item = items.get(qid)
        if item is None:
            raise Refused(f"{where}: the seeds hold no item {qid}")
        if not item.get("decided"):
            raise Refused(f"{where}: {qid} is not decided yet ({item.get('question')})")
        a = item["answers"]
        return a[rule["at"]] if "at" in rule and isinstance(a, dict) else a

    def named(option: str, qid: str):
        if "values" in rule:
            values = {k: v for k, v in rule["values"]}
            if option not in values:
                raise Refused(f"{where}: {qid} chose {option!r}, which the map gives no value")
            return values[option]
        return option if rule.get("keep") else word(option)

    def sub(v):
        if isinstance(v, str):
            return v.replace("{P}", platform)
        if isinstance(v, list):
            return [sub(x) for x in v]
        if isinstance(v, dict):
            return {k: sub(x) for k, x in v.items()}
        return v

    if "when" in rule:
        qid, option = rule["when"]
        a = answers(qid)
        if option not in a:
            raise Refused(f"{where}: {qid} has no option {option!r}")
        return evaluate(rule["then"] if a[option] is True else rule["otherwise"], items, platform, where)
    if "value" in rule:
        return sub(rule["value"])
    if "one" in rule:
        picked = [o for o, on in answers(rule["one"]).items() if on is True]
        if len(picked) != 1:
            raise Refused(f"{where}: {rule['one']} chose {len(picked)} options, and the field needs one")
        return named(picked[0], rule["one"])
    if "chosen" in rule:
        a = answers(rule["chosen"])
        if isinstance(a, list):
            return [named(o, rule["chosen"]) for o in a]
        return [named(o, rule["chosen"]) for o, on in a.items() if on is True]
    if "key" in rule:
        return answers(rule["key"])
    if "has" in rule:
        qid, option = rule["has"]
        a = answers(qid)
        if option not in a:
            raise Refused(f"{where}: {qid} has no option {option!r}")
        return a[option] is True
    out = []
    for e in rule["each"]:
        qid, option = e["when"]
        a = answers(qid)
        if option not in a:
            raise Refused(f"{where}: {qid} has no option {option!r}")
        if a[option] is True:
            out.append(sub(e["item"]))
    return out


def scalar(v) -> str:
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, int):
        return str(v)
    s = str(v)
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_:.\-]*", s) and s not in ("true", "false", "null", "yes", "no", "none") or s == "none":
        return s
    return json.dumps(s)


def flat(v) -> bool:
    return not isinstance(v, (dict, list))


def emit(key: str, v, pad: str) -> list[str]:
    if isinstance(v, dict):
        if not v:
            return [f"{pad}{key}: {{}}"]
        if pad.strip() == "" and len(pad) >= 4 and all(flat(x) and not isinstance(x, list) for x in v.values()):
            return [f"{pad}{key}: {{{', '.join(f'{k}: {scalar(x)}' for k, x in v.items())}}}"]
        return [f"{pad}{key}:"] + [ln for k, x in v.items() for ln in emit(k, x, pad + "  ")]
    if isinstance(v, list):
        if all(flat(x) for x in v):
            return [f"{pad}{key}: [{', '.join(scalar(x) for x in v)}]"]
        rows = []
        for x in v:
            if isinstance(x, dict) and all(flat(y) for y in x.values()):
                rows.append(f"{pad}  - {{{', '.join(f'{k}: {scalar(y)}' for k, y in x.items())}}}")
            else:
                raise Refused(f"{key}: a list item the tool cannot write")
        return [f"{pad}{key}:"] + rows
    return [f"{pad}{key}: {scalar(v)}"]


def artifact(spec: dict, items: dict, platform: str, seeds: dict, authorities: dict) -> tuple[Path, str | None]:
    """The artifact's path and text. The text is None when its `only_when` option is not chosen."""
    name = spec["name"].replace("{P}", platform)
    identity = f"platform::{name}"
    path = Path(spec["lane"]) / spec["kind"].upper() / f"{name}.yaml"
    if "only_when" in spec and not evaluate({"has": spec["only_when"]}, items, platform, f"{name}.only_when"):
        return path, None
    declaration, refusals = {}, []
    for k, r in spec["fields"].items():
        try:
            declaration[k] = evaluate(r, items, platform, f"{name}.{k}")
        except Refused as e:
            refusals.append(str(e))
    if refusals:
        raise Refused("\n".join(refusals))
    seed = seeds[spec["seed"]]
    gov = spec["governed_by"]
    governed = gov if isinstance(gov, str) else [g.replace("{P}", platform) for g in gov]
    lines = ["envelope:", f"  identity: {identity}", f"  kind: {spec['kind']}", "  governance:",
             f"    authority: {authorities[spec.get('authority', 'platform')]}"]
    lines += emit("governed_by", governed, "    ") if isinstance(governed, str) else ["    governed_by:"] + [f"      - {g}" for g in governed]
    lines += ["    proposed_by: platform_architect", f"    accepted_by: [{', '.join(spec.get('accepted_by', ['platform_architect']))}]"]
    if spec.get("externality"):
        lines.append(f"    externality: {spec['externality']}")
    lines.append("declaration:")
    for k, v in declaration.items():
        lines += emit(k, v, "  ")
    lines += ["  provenance:", f"    seed: {seed}", f"    items: [{', '.join(spec['items'])}]"]
    text = f"# {identity}: generated by {TOOL} from {seed}, by catalogs/PLATFORM_LANE_MAP.md. Nobody edits this file.\n" + "\n".join(lines) + "\n"
    return path, text


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__)
        return 2
    policy, behavior = read_seed(Path(argv[1]).read_text())["seed"], read_seed(Path(argv[2]).read_text())["seed"]
    m = re.fullmatch(r"platform::SEED_POLICY_(\w+)", policy["identity"])
    if not m or behavior["identity"] != f"platform::SEED_BEHAVIOR_{m.group(1)}":
        print(f"refused: {policy['identity']} and {behavior['identity']} are not one platform's policy and behavior seeds")
        return 1
    platform = m.group(1)
    text = Path(argv[3]).read_text()
    block = re.search(r"^```yaml\n(.*?)^```", text, re.S | re.M)
    lane_map = ledger.read_yaml(block.group(1))
    items = {**policy["items"], **behavior["items"]}
    seeds = {"policy": policy["identity"], "behavior": behavior["identity"]}
    authorities = {"platform": lane_map["platform_authority"], "owner": lane_map["owner_authority"]}
    written, refusals = [], []
    for spec in lane_map["artifacts"]:
        try:
            written.append(artifact(spec, items, platform, seeds, authorities))
        except Refused as r:
            refusals += str(r).splitlines()
    if refusals:
        print("\n".join(f"refused: {r}" for r in refusals))
        return 1
    registry = Path(argv[4])
    for rel, body in written:
        if body is None:
            if (registry / rel).exists():
                (registry / rel).unlink()
                print(f"removed {registry / rel}: the platform no longer chooses it")
            continue
        (registry / rel).parent.mkdir(parents=True, exist_ok=True)
        (registry / rel).write_text(body)
        print(f"wrote {registry / rel}")
    print(f"wrote {sum(b is not None for _, b in written)} artifacts for {platform} into {registry}")
    return 0


if __name__ == "__main__":
    sys.exit(ledger.guarded("tools/lanes/seeds_to_platform_lanes.py", main, sys.argv))
