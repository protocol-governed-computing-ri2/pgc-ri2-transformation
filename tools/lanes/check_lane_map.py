"""Check that every artifact the platform lane map can write fits its kind definition (D58).

    python3 -I tools/lanes/check_lane_map.py <template> <lane map> <policy seed> <behavior seed> <binding seed> <registry file>...

The lane map turns a platform's answers into artifacts, and the kind definitions judge those
artifacts. The two are written apart, so they can drift. This check finds the drift before a
platform meets it.

It starts from one platform's seeds. It then changes one closed answer at a time: each option of a
`one` question, and each single option and every option of a `many` question. It skips a change
the template's own rules refuse, since no ledger can hold it. It first tries such a change again
with one more change to a question that requires it, and then with every such question moved to the
first option its rule allows. For each change it runs the
generator's own rules (`seeds_to_platform_lanes.py`) and judges each artifact with construction's
field check (`check_lanes.py`). Free answers keep the platform's own values.

It reports two kinds of finding:
  - the map refuses an answer the template allows;
  - the map writes an artifact its kind definition refuses.

The registry files supply the kind definitions and the artifacts that generated ones refer to. The
tool reads only the files it is given. It exits with status 1 on any finding. Uses only the Python
standard library.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("lanes", "lib")]
import check_lanes  # noqa: E402
import condition_language as cl  # noqa: E402
import ledger  # noqa: E402
from seeds_to_platform_lanes import Refused, artifact, proposer_of, read_seed  # noqa: E402
import writer  # noqa: E402


def given(items: dict) -> dict:
    """The answers in ledger form, as the template's rules read them."""
    out = {}
    for qid, item in items.items():
        a, t = item.get("answers"), item.get("type")
        if t == "one" and isinstance(a, dict):
            picked = [o for o, on in a.items() if on is True]
            out[qid] = picked[0] if len(picked) == 1 else None
        elif t == "many" and isinstance(a, dict):
            out[qid] = [o for o, on in a.items() if on is True]
        else:
            out[qid] = a
    return out


def allowed(items: dict, rules: dict, only: str | None = None) -> bool:
    """Whether the answers keep every template rule, or only the rule of question `only`."""
    answers = given(items)
    for qid, rule in rules.items():
        if answers.get(qid) is None or only not in (None, qid):
            continue
        cl._steps[0] = 0
        try:
            if not cl.truth(cl.evaluate(cl.parse(rule), {"answer": answers}, cl.helpers({}))):
                return False
        except Exception:
            return False
    return True


def picks(options: dict, many: bool):
    """Each choice to try among one set of options: every single option, and all of them for `many`."""
    out = [[o] for o in options] + ([list(options)] if many and len(options) > 1 else [])
    return [{o: o in chosen for o in options} for chosen in out]


def changes(items: dict):
    """Each one-answer change: (label, items). A question with option groups changes one group at a time."""
    yield "the platform's own answers", items
    for qid, item in items.items():
        a, t = item.get("answers"), item.get("type")
        if t not in ("one", "many") or not isinstance(a, dict):
            continue
        groups = {g: v for g, v in a.items() if isinstance(v, dict)} or {None: a}
        for g, options in groups.items():
            for new in picks(options, t == "many"):
                if new == options:
                    continue
                chosen = " + ".join(o for o, on in new.items() if on)
                answers = new if g is None else {**a, g: new}
                yield f"{qid} = {chosen}" if g is None else f"{qid} {g} = {chosen}", {**items, qid: {**item, "answers": answers}}


def tried(base: dict, rules: dict, dependents: dict):
    """Each change the template allows, as (label, items), and (label, None) for one it refuses. A
    change the template refuses is tried again with each change to a question that requires it, and
    failing that, with every such question moved to the first option its rule allows."""
    for label, items in changes(base):
        if allowed(items, rules):
            yield label, items
            continue
        qid = label.split()[0]
        repaired = False
        for d in dependents.get(qid, []):
            for more, both in changes({**items, d: base[d]}):
                if more.split()[0] == d and allowed(both, rules):
                    repaired = True
                    yield f"{label} and {more}", both
        if repaired:
            continue
        # Several questions may depend on the change together. Move each one whose rule now fails
        # to the first option its rule allows.
        fixed, moved = items, []
        for d in dependents.get(qid, []):
            if d in rules and not allowed(fixed, rules, d):
                for more, both in changes({**fixed, d: base[d]}):
                    if more.split()[0] == d and allowed(both, rules, d):
                        fixed, moved = both, moved + [more]
                        break
        yield (f"{label} and {', '.join(moved)}", fixed) if moved and allowed(fixed, rules) else (label, None)


def main(argv: list[str]) -> int:
    if len(argv) < 7:
        print(__doc__)
        return 2
    template, lane_map_file, policy_file, behavior_file, binding_file = (Path(a) for a in argv[1:6])
    rules = {qid: q["facts"]["when"] for qid, q in ledger.questions(template).items() if q["facts"]["when"]}
    lane_map = ledger.read_yaml(re.search(r"^```yaml\n(.*?)^```", lane_map_file.read_text(), re.S | re.M).group(1))
    policy, behavior, binding = (read_seed(p.read_text())["seed"] for p in (policy_file, behavior_file, binding_file))
    platform = re.fullmatch(r"platform::SEED_POLICY_(\w+)", policy["identity"]).group(1)
    seeds = {"policy": policy["identity"], "behavior": behavior["identity"], "binding": binding["identity"]}

    registry, defined = {}, set()
    for f in argv[6:]:
        for text in check_lanes.blocks_in(Path(f)):
            b = check_lanes.read_block(text)
            registry[b["envelope"]["identity"]] = b
            if b["envelope"]["kind"] == "kind_definition":
                defined |= {e["kind"] for e in b["declaration"]["defines"]}
    missing = sorted({s["kind"] for s in lane_map["artifacts"]} - defined)
    if missing:
        print(f"refused: the registry files hold no kind definition for {', '.join(missing)}")
        return 1

    try:
        kinds = writer.Kinds(lambda identity: registry[identity]["declaration"])
    except KeyError as e:
        print(f"refused: the registry files hold no {e.args[0]}, which the shared writer reads")
        return 1
    try:
        authorities = {k: (i, registry[i]["declaration"]["accepts_by"]) for k in ("platform", "owner") for i in [lane_map[f"{k}_authority"]]}
    except KeyError as e:
        print(f"refused: the registry files hold no {e.args[0]}, which says who accepts an artifact")
        return 1
    base = {**policy["items"], **behavior["items"], **binding["items"]}
    dependents: dict[str, list[str]] = {}
    for qid, item in base.items():
        for r in item.get("requires") or []:
            dependents.setdefault(r, []).append(qid)
    found: dict[str, list[str]] = {}
    counted = skipped = judged = 0
    for label, items in tried(base, rules, dependents):
        if items is None:
            skipped += 1
            continue
        counted += 1
        written = {}
        for spec in lane_map["artifacts"]:
            try:
                _, text = artifact(spec, items, platform, seeds, authorities, proposer_of(lane_map, items, platform), kinds)
            except Refused as r:
                for line in str(r).splitlines():
                    found.setdefault(f"the map refuses an answer the template allows: {line}", []).append(label)
                continue
            if text is not None:
                b = check_lanes.read_block(text)
                written[b["envelope"]["identity"]] = b
        run = check_lanes.Run({**registry, **written}, set(), defined)
        for identity, b in written.items():
            judged += 1
            run.root = b["declaration"]
            misfits: list = []
            check_lanes.fits_mapping(b["declaration"], kinds.of(b["envelope"]["kind"])["fields"], identity, run, misfits)
            for cond, path, detail in misfits:
                found.setdefault(f"the definition of {b['envelope']['kind']} refuses what the map writes: {cond} at {path}: {detail}", []).append(label)

    for what, labels in found.items():
        print(f"finding: {what}")
        print(f"  under {', '.join(labels[:4])}{f' and {len(labels) - 4} more' if len(labels) > 4 else ''}")
    print(f"{len(found)} findings · {counted} answer sets for {platform}, {skipped} that the template refuses · {judged} artifacts judged")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(ledger.guarded("tools/lanes/check_lane_map.py", main, sys.argv))
