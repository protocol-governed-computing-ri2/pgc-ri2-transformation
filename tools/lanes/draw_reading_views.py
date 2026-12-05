"""Write a reading view of each artifact from its machine block, and compare the views with the
prose people wrote.

    python3 -I tools/lanes/draw_reading_views.py <views folder> <proposal>... [--compare]

The tool reads every file each proposal lists, as a candidate or as policy, and nothing else
(GC-4). For each artifact it writes `<views folder>/<KIND>/<NAME>.md`: the identity, the envelope as
a table, and each declaration field in the block's order. A list of mappings becomes a table. A view
holds nothing but what the block holds, so it cannot drift from it. Views are written, never
committed.

**`--compare` reports prose that its block does not back.** For each person's `.md` file, it reads
the prose outside the machine block. It reports each identity the prose names in backticks that
neither a proposal nor the block names, and each word the prose puts in a table's first column that the block never
uses. It ends with
`<n> of <m> artifacts with prose name something their block does not hold`. The owner decides from
the report which prose to retire. The tool exits 0 either way: drift is a finding to read, not a
refusal.

Uses only the Python standard library.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_lanes  # noqa: E402

ENTRY = re.compile(r"^\s*- \{identity: (\S+), file: (\S+), sha256: \w+\}$", re.M)
IDENTITY = re.compile(r"`([a-z_]+::[A-Z0-9_]+)(?:#[\w-]+)?`")
TABLE_FIELD = re.compile(r"^\| `([a-z_]+)` \|", re.M)


def inline(v) -> str:
    """One value on one line."""
    if isinstance(v, dict):
        return "{" + ", ".join(f"{k}: {inline(x)}" for k, x in v.items()) + "}"
    if isinstance(v, list):
        return "[" + ", ".join(inline(x) for x in v) + "]"
    if v is True:
        return "true"
    if v is False:
        return "false"
    if v is None:
        return "none"
    return str(v)


def cell(v) -> str:
    return inline(v).replace("|", "\\|")


def section(name: str, v) -> list[str]:
    """One declaration field as Markdown."""
    out = [f"### {name}", ""]
    if isinstance(v, list) and v and all(isinstance(x, dict) for x in v):
        cols: list[str] = []
        for x in v:
            cols += [k for k in x if k not in cols]
        out += ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        out += ["| " + " | ".join(cell(x.get(c, "")) for c in cols) + " |" for x in v]
    elif isinstance(v, dict):
        out += [f"- **{k}**: {inline(x)}" for k, x in v.items()] or ["none"]
    elif isinstance(v, list):
        out += [", ".join(f"`{inline(x)}`" for x in v) or "none"]
    else:
        out += [f"`{inline(v)}`"]
    return out + [""]


def view(block: dict) -> str:
    env = block.get("envelope", {})
    gov = env.get("governance", {}) or {}
    lines = [f"# {env.get('identity')}", "", "| | |", "|---|---|", f"| Kind | `{env.get('kind')}` |"]
    for label, key in (("Authority", "authority"), ("Governed by", "governed_by"), ("Proposed by", "proposed_by"), ("Accepted by", "accepted_by")):
        if key in gov:
            lines.append(f"| {label} | {cell(gov[key])} |")
    lines += ["", "## Declaration", ""]
    for k, v in (block.get("declaration") or {}).items():
        lines += section(k, v)
    return "\n".join(lines).rstrip() + "\n"


def listed(proposal: Path) -> list[tuple[str, Path]]:
    return [(m.group(1), (proposal.parent / m.group(2)).resolve()) for m in ENTRY.finditer(proposal.read_text())]


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if a != "--compare"]
    compare = "--compare" in argv
    if len(args) < 2:
        print(__doc__)
        return 2
    views, proposals = Path(args[0]), [Path(p) for p in args[1:]]
    seen: dict[str, Path] = {}
    for p in proposals:
        for identity, f in listed(p):
            seen.setdefault(identity, f)
    written, drift, prose = 0, 0, 0
    for identity, f in sorted(seen.items()):
        blocks = check_lanes.blocks_in(f)
        if len(blocks) != 1:
            print(f"refused: {f.name} holds {len(blocks)} machine blocks")
            return 1
        block = check_lanes.read_block(blocks[0])
        kind = str(block.get("envelope", {}).get("kind", "unknown")).upper()
        out = views / kind / f"{identity.split('::')[1]}.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(view(block))
        written += 1
        if not compare or f.suffix != ".md":
            continue
        text = f.read_text()
        outside = re.sub(r"^```yaml\n.*?^```", "", text, flags=re.S | re.M)
        prose += 1
        words = set(re.findall(r"\w+", blocks[0]))
        missing = sorted({i for i in IDENTITY.findall(outside) if i not in seen and i not in blocks[0]}
                         | {w for w in TABLE_FIELD.findall(outside) if w not in words})
        if missing:
            drift += 1
            print(f"{f.name}: the prose names {', '.join(missing)}, which its block does not hold")
    print(f"wrote {written} views into {views}")
    if compare:
        print(f"{drift} of {prose} artifacts with prose name something their block does not hold")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
