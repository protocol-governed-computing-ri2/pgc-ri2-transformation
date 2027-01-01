"""Draw a platform's map: every artifact under its concern, and why it is there.

    python3 -I tools/lanes/draw_platform_map.py <concerns> <capability map> <genesis proposal> <map.md> [--check]

The genesis proposal says which artifacts the platform holds. `catalogs/PLATFORM_CONCERNS.md` gives each
platform kind and each constitution its home, and holds the gaps with their reasons. The reason for an
artifact comes from the artifact: the ledger answers in its `provenance`, or the shared registry it stands
in. The capability map gives each door that another answer would bring.

One kind may serve several concerns with a section for each. The catalog names it in `in_sections`, and gives
each section a home. The map lists the sections and counts the artifact once.

It refuses, and writes nothing, when a platform kind, a section or a constitution has no home or two, when a
home names one the platform lacks, or when a kind without artifacts has no reason. `--check` writes nothing: it compares
the map with what it would write. Uses only the Python standard library.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "lib")]
import check_lanes  # noqa: E402
import ledger  # noqa: E402

spec = importlib.util.spec_from_file_location("check_capabilities", HERE.parent / "ledger" / "check_capabilities.py")
capabilities = importlib.util.module_from_spec(spec)
spec.loader.exec_module(capabilities)
LANES = ("policy", "behavior", "binding")
LIBRARIES = ("kind_definition", "platform_constitution")


def inventory(proposal: Path) -> dict[str, tuple[dict, Path]]:
    """Each artifact the genesis lists: its identity, its block and its file."""
    listed = check_lanes.read_proposal(proposal)
    out = {}
    for e in listed["closure"]["policy"] + listed["candidates"]:
        file = (proposal.parent / e["file"]).resolve()
        out[e["identity"]] = (check_lanes.read_block(check_lanes.blocks_in(file)[0]), file)
    return out


def homes(places: list[dict], field: str, known: set[str]) -> tuple[dict[str, str], list[str]]:
    at, wrong = {}, []
    for p in places:
        for name in p.get(field) or []:
            if name in at:
                wrong.append(f"{name} has two homes, {at[name]} and {p['name']}")
            at[name] = p["name"]
    wrong += [f"{n} has no home among the {field}" for n in sorted(known - at.keys())]
    wrong += [f"{at[n]} names {n}, which the platform lacks" for n in sorted(at.keys() - known)]
    return at, wrong


def short(items: list[str]) -> str:
    """C15-1, C15-2, C15-3 as C15-1 to C15-3."""
    runs: list[list[str]] = []
    for i in items:
        head, _, n = i.rpartition("-")
        last = runs[-1][-1].rpartition("-") if runs else None
        if last and last[0] == head and int(last[2]) + 1 == int(n):
            runs[-1].append(i)
        else:
            runs.append([i])
    return ", ".join(r[0] if len(r) == 1 else f"{r[0]} to {r[-1]}" if len(r) > 2 else ", ".join(r) for r in runs)


def draw(concerns: Path, capability_map: Path, proposal: Path) -> tuple[str, list[str]]:
    catalog = ledger.read_yaml(check_lanes.blocks_in(concerns)[0])
    places = catalog["concerns"] + catalog["frame"]
    held = inventory(proposal)
    platform = next(b for b, _ in held.values() if b["envelope"]["kind"] == "platform_profile")["envelope"]["identity"].split("PPNP_")[1]
    vocabulary = next(b for b, _ in held.values() if b["envelope"]["kind"] == "kind_vocabulary")["declaration"]["vocabulary"]
    kinds = {v["kind"]: v for v in vocabulary if v["road"] == "platform" and v.get("track")}
    name = lambda i: i.split("::")[1]  # noqa: E731
    of: dict[str, list[str]] = {k: [] for k in kinds}
    for i, (b, _) in sorted(held.items()):
        of[b["envelope"]["kind"]].append(i)
    laws = {name(i).removeprefix("PPCN_"): held[i] for i in of["platform_constitution"]}
    split = catalog["in_sections"]
    parts = {k: v for k, v in held[of[split][0]][0]["declaration"].items() if k != "provenance"}
    sources = held[of[split][0]][0]["declaration"]["provenance"]["items"]
    _, wrong = homes(places, "kinds", set(kinds) - {split})
    _, cut = homes(places, "sections", set(parts))
    wrong += cut
    _, more = homes(places, "constitutions", set(laws))
    reasons = {e["kind"]: e["because"] for e in catalog["empty_kinds"]}
    wrong += more + [f"{k} has no artifact, and no reason says why" for k in kinds if not of[k] and k not in reasons]
    wrong += [f"{k} has a reason to be empty, and it holds {len(of[k])} artifacts" for k in reasons if of.get(k)]
    names = {p["name"] for p in catalog["concerns"]}
    wrong += [f"a gap names the concern {g['concern']}, which the catalog lacks" for g in catalog["gaps"] if g["concern"] not in names]
    if wrong:
        return "", wrong

    vocabulary_file = next(f for b, f in held.values() if b["envelope"]["kind"] == "kind_vocabulary")
    covers = dict(re.findall(r"^\| `(\w+)` \| `\w{4}` \| [^|]+ \| [^|]+ \| (.+?) \|$", vocabulary_file.read_text(), re.M))

    registry = {r["kind"]: r["definition"] for r in next(b for b, _ in held.values() if b["envelope"]["kind"] == "kind_vocabulary")["declaration"]["registry"]}
    about = dict(re.findall(r"^\| `(\w+)` \| ([^|]+) \| The platform profile[^|]*\|$", held[registry[split]][1].read_text(), re.M))

    def words(i: str) -> str:
        return name(i).split("_", 1)[1].replace("_", " ").lower()

    def title(i: str) -> str:
        """What one artifact is: its heading, or what its kind covers when the platform holds one."""
        b, f = held[i]
        m = re.match(r"# \S+ — (?:[A-Z][\w ]*: )?(.+)", f.read_text()) if f.suffix == ".md" else None
        d, kind = b["declaration"], b["envelope"]["kind"]
        text = {"read_operation": lambda: f"{words(i)}. It answers *{str(d['answers']).replace('_', ' ')}*", "reader": lambda: f"the {d['actor'].replace('_', ' ')}",
                "outside_system": lambda: d["system"], "state_operation": lambda: words(i),
                "platform_identification": lambda: f"how the platform knows `{name(d['identifies'])}`"}.get(kind)
        return (text() if text else m[1] if m else covers[kind]).rstrip(".")

    def why(i: str) -> str:
        b, f = held[i]
        items = (b["declaration"].get("provenance") or {}).get("items")
        if isinstance(items, dict):
            items = [x for part in items.values() for x in part]
        return f"Ledger {short(items)}" if items and f"/{platform.lower()}/" in str(f) else "Every platform shares it"

    bound = {b["declaration"].get("capability") or b["declaration"].get("realizes"): i for i, (b, _) in held.items() if b["envelope"]["kind"] == "platform_realization_binding"}
    out = ["# Platform map", "",
           f"Every artifact of `{platform.lower()}`, under the question it answers. `tools/lanes/draw_platform_map.py` in",
           "`pgc-ri2-transformation` draws this page from the genesis proposal and `catalogs/PLATFORM_CONCERNS.md`. Nobody edits it.", ""]

    def table(part: list[dict]) -> int:
        out.extend(["| | The question it answers | Policy | Behavior | Binding |", "|---|---|---|---|---|"])
        total = 0
        for p in part:
            cells = []
            for lane in LANES:
                here = [k for k in p["kinds"] if kinds[k]["track"] == lane]
                inside = (p.get("sections") or []) if kinds[split]["track"] == lane else []
                total += sum(len(of[k]) for k in here)
                cells.append("<br>".join([f"`{kinds[k]['code']}` {k.replace('platform_', '').replace('_', ' ')}: {len(of[k])}" for k in here]
                                         + [f"`{kinds[split]['code']}` · {x.replace('_', ' ')}" for x in inside]) or "—")
            out.append(f"| **{p['name']}** | {p['asks']} | {' | '.join(cells)} |")
        out.append("")
        return total

    out += ["## Seven concerns", ""]
    n = table(catalog["concerns"])
    out += ["## The frame that serves all seven", ""]
    m = table(catalog["frame"])
    one = len(of[split])
    if n + m + one != len(held):
        return "", [f"the map counts {n + m + one} artifacts, and the genesis holds {len(held)}"]
    out += [f"**The seven concerns hold {n} artifacts, the frame holds {m}, and one serves several concerns.** That one is `{name(of[split][0])}`,",
            f"which says how the platform runs, with a section for each subject. Together they are the {len(held)} artifacts of the genesis. A number",
            "counts a kind's artifacts. A dash means that no kind of that lane has its home there.", ""]

    for p in catalog["concerns"] + [f for f in catalog["frame"] if set(f["kinds"]) - set(LIBRARIES)]:
        out += [f"## {p['name']}", "", f"{p['asks']}", ""]
        if not p["kinds"] and not p.get("sections"):
            out += ["No artifact has its home here. The rules below govern it.", ""]
        else:
            out += ["| Artifact | What it is | Why it is here |", "|---|---|---|"]
        for k in p["kinds"]:
            if k in LIBRARIES:
                continue
            for i in of[k]:
                real = f". `{name(bound[i])}` names what realizes it" if i in bound else ""
                out.append(f"| `{name(i)}` | {title(i)[0].upper() + title(i)[1:]} | {why(i)}{real} |")
            if not of[k]:
                out.append(f"| `{kinds[k]['code']}`, none | {covers[k]} | {reasons[k]} |")
        for x in p.get("sections") or []:
            out.append(f"| `{name(of[split][0])}`, section `{x}` | {about[x].rstrip('.')} | Ledger {short(sources[x])} |")
        if out[-1]:
            out.append("")
        if p["constitutions"]:
            out += ["Its rules: " + ", ".join(f"`PPCN_{c}`" for c in p["constitutions"]) + ".", ""]
        for g in [g for g in catalog["gaps"] if g["concern"] == p["name"]] if p in catalog["concerns"] else []:
            out.append(f"- **{'Decided in code alone' if g['in'] == 'code' else 'Missing'}:** {g['what']}. {g['because']}.")
        if out[-1].startswith("- "):
            out.append("")

    rows = [r.groups() for r in (capabilities.ROW.match(l) for l in capability_map.read_text().splitlines()) if r]
    absent = [(i, q, a) for q, a, i, _ in rows if i not in held]
    out += ["## What another answer would bring", "", "The capability map names these, and this platform chose otherwise. No platform has built them yet." if absent else "This platform holds everything the capability map names.", ""]
    if absent:
        out += ["| Artifact | The answer that brings it |", "|---|---|"] + [f"| `{name(i)}` | {q}: {a} |" for i, q, a in absent] + [""]

    out += ["## The two libraries", "", "Most policy artifacts belong to two libraries. Look things up in them, and start reading with the concerns above.", "",
            f"**The constitutions ({len(laws)})** hold the rules. Each one restates one document of the standard, and `PPCN_MODEL_RULES` holds the rules of the model. Each",
            "section above names its own."]
    roads: dict[str, set] = {}
    for v in vocabulary:
        roads.setdefault("what runs produce" if not v.get("track") and v["level"] == 0 else v["road"], set()).add(registry[v["kind"]])
    counts = ", ".join(f"{len(s)} for {'the platform' if r == 'platform' else 'a domain' if r == 'domain' else 'a federation' if r == 'federation' else r}" for r, s in roads.items())
    shared = sum(len(s) for s in roads.values()) - len(set().union(*roads.values()))
    out += ["", f"**The kind definitions ({len(of['kind_definition'])})** say what an artifact of each kind may hold: {counts}. {shared} of them serve two owners, so they count twice.", ""]
    return "\n".join(out), []


def main(argv: list[str]) -> int:
    check = argv[-1] == "--check"
    args = [Path(a) for a in argv[1:len(argv) - check]]
    if len(args) != 4:
        print(__doc__)
        return 2
    text, wrong = draw(*args[:3])
    if wrong:
        print("\n".join(f"refused: {w}" for w in wrong))
        return 1
    if check:
        same = args[3].is_file() and args[3].read_text() == text
        print(f"{args[3].name} is what the platform holds" if same else f"{args[3].name} is out of date: draw it again")
        return 0 if same else 1
    ledger.put(args[3], text)
    print(f"wrote {args[3]}")
    return 0


if __name__ == "__main__":
    sys.exit(ledger.guarded("tools/lanes/draw_platform_map.py", main, sys.argv))
