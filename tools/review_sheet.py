"""Check the enforcement review sheet, and write one reading view per constitution.

Run: python3 -I tools/review_sheet.py <standard-spec-dir> <proposal.yaml> <review.md> <views-dir>

The sheet holds one section per constitution, and one row per requirement of the part it restates.
The tool reads the constitutions from the proposal's closure, and each part from the standard. It
refuses, and writes nothing, when:

- a constitution has no section, or a section names no constitution of the closure;
- a section's rows differ from its part's requirements, in their order;
- a row's Sort is not A, B, C or D;
- a row names a condition and its Sort is not A, or its evidence is not observational;
- an A row names no condition and its Proof is not `to write`;
- a row names a condition that nothing evaluates: construction's own (BUILT_IN in census.py), or
  one a constitution defines;
- a title holds a double quote.

Otherwise it writes one reading view per constitution into <views-dir>, which joins each row with
the standard's text. Nobody commits the views. The tool never writes the sheet. It uses only the
Python standard library.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SECTION = re.compile(r"^## (\w+) · part `(\w+)`$")
COLUMNS = ["requirement", "title", "sort", "checked", "refused_when", "evidence", "proof", "why"]


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_sheet(review: Path) -> dict[str, tuple[str, list[dict]]]:
    """Each section: constitution name → (part, rows). A row maps each column to its plain text."""
    sections: dict[str, tuple[str, list[dict]]] = {}
    current = None
    for n, line in enumerate(review.read_text().splitlines(), 1):
        m = SECTION.match(line)
        if m:
            if m.group(1) in sections:
                raise ValueError(f"line {n}: a second section for {m.group(1)}")
            current = m.group(1)
            sections[current] = (m.group(2), [])
            continue
        if current is None or not line.startswith("| ") or line.startswith("| Requirement ") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.split("|")[1:-1]]
        if len(cells) != len(COLUMNS):
            raise ValueError(f"line {n}: {len(cells)} cells, {len(COLUMNS)} expected")
        row = {k: v.strip("`*").strip() for k, v in zip(COLUMNS, cells)}
        row["line"] = n
        sections[current][1].append(row)
    return sections


def main(spec_dir: Path, proposal: Path, review: Path, views: Path) -> int:
    lanes, derive, census = load("check_lanes"), load("derive_assertions"), load("census")
    prop = lanes.read_proposal(proposal)
    constitutions, defined = {}, set()
    for entry in prop["closure"]["policy"]:
        b = lanes.read_block(lanes.blocks_in(proposal.parent / entry["file"])[0])
        if b["envelope"]["kind"] == "platform_constitution":
            constitutions[b["envelope"]["identity"].split("::")[1]] = b["declaration"]
            defined |= {c["condition"] for c in b["declaration"].get("conditions", [])}
    evaluated = defined | census.BUILT_IN
    try:
        sections = read_sheet(review)
    except ValueError as e:
        print(f"refused: {review.name} {e}")
        return 1

    wrong: list[str] = []
    for name in sorted(set(constitutions) - set(sections)):
        wrong.append(f"{name}: no section")
    for name in sorted(set(sections) - set(constitutions)):
        wrong.append(f"{name}: no such constitution in the closure")
    tally: dict[str, int] = {}
    out = {}
    for name in sorted(set(sections) & set(constitutions)):
        part, rows = sections[name]
        if part != constitutions[name]["restates"]:
            wrong.append(f"{name}: the section names part {part}, the constitution restates {constitutions[name]['restates']}")
            continue
        texts = derive.requirements_of(sorted(spec_dir.glob(f"{part}_*.md"))[0])
        if [r["requirement"] for r in rows] != list(texts):
            wrong.append(f"{name}: its rows differ from part {part}'s requirements, in their order")
            continue
        for r in rows:
            at = f"line {r['line']}, {r['requirement']}"
            cond = r["refused_when"]
            if r["sort"] not in ("A", "B", "C", "D"):
                wrong.append(f"{at}: Sort {r['sort'] or 'empty'}, A, B, C or D expected")
            if cond and (r["sort"] != "A" or r["evidence"] != "observational"):
                wrong.append(f"{at}: a row with a condition takes Sort A and observational evidence")
            if not cond and r["evidence"] == "observational":
                wrong.append(f"{at}: observational evidence needs a condition")
            if r["sort"] == "A" and not cond and r["proof"] != "to write":
                wrong.append(f"{at}: an A row names its condition, or `to write` in Proof")
            if cond and cond not in evaluated:
                wrong.append(f"{at}: nothing evaluates {cond}")
            if '"' in r["title"]:
                wrong.append(f"{at}: a title holds no double quote")
            tally[r["sort"]] = tally.get(r["sort"], 0) + 1
        out[name] = [f"# {name} — reading view", "",
                     f"Part `{part}`, with the decision for each requirement.", "",
                     "| Requirement | What the standard requires | Sort | Refused when | Proof | Why |",
                     "|---|---|---|---|---|---|"]
        out[name] += [f"| {r['requirement']} | {texts[r['requirement']]} | {r['sort']} | {r['refused_when']} "
                      f"| {r['proof']} | {r['why']} |" for r in rows]
    if wrong:
        print(f"refused: {review.name}\n  " + "\n  ".join(wrong))
        return 1
    views.mkdir(parents=True, exist_ok=True)
    for name, lines in out.items():
        (views / f"{name}.md").write_text("\n".join(lines) + "\n")
    print(f"{sum(tally.values())} rows in {len(out)} constitutions: "
          + ", ".join(f"{v} {k}" for k, v in sorted(tally.items())))
    print(f"wrote {len(out)} reading views into {views}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(*(Path(a) for a in sys.argv[1:])))
