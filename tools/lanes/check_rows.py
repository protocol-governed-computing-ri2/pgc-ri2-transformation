"""Check a constitution's rows against the part of the standard it restates.

Run: python3 -I tools/lanes/check_rows.py <constitution.md> <standard-part.md> [--view <file>]

The constitution's `enforcement` holds one row for each requirement of the part it restates. Each
row is the rule in force for its requirement, and a refusal names it by constitution and
requirement, as in `platform::PPCN_KIND_VOCABULARY#KV-8`. The tool reads the rows and the part's
"Normative invariants" section. With `--view`, it writes a reading view that joins each
requirement's text with its row and the conformance cases that prove it. Nobody commits the view.

The caller passes the part file at the revision the constitution names. The tool refuses when any
row disagrees with the part, when a refusal row lacks observational evidence, when a property row
names no gap, and when a `by_construction` row names no proof. It reports each property row as a
coverage finding (EN-1), grouped by its gap: `pending`, `by_construction` or `not_platform`. It also
reports each row that runs ahead of the standard, with the change that proposes it. Two runs over the
same inputs write identical bytes. It uses only the Python standard library.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REQUIREMENT = re.compile(r"^- \*\*([A-Z]{2,3}-\d+[a-z]?)\.\*\* (.*?)(?=^- \*\*|^#|\Z)", re.S | re.M)


# Why nothing refuses a property row yet.
GAPS = {
    "pending": "Nothing yet. A later activity or a later slice will refuse it",
    "by_construction": "No condition. The platform's own code, construction's or the runtime's, makes it hold, and a test proves it",
    "not_platform": "Nothing. The requirement binds the standard, not a platform",
}


def checker():
    spec = importlib.util.spec_from_file_location("check_lanes", HERE / "check_lanes.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


HEADING = re.compile(r"^### ([A-Z]{2,3}-\d+[a-z]?) — (.*)$", re.M)


def requirements_of(part: Path) -> dict[str, str]:
    """Each requirement of the part, in order, with its text. Most parts list them in a "Normative
    invariants" section. Part 1c states each as a heading instead, `### AI-1 — <title>`, and the
    tool then reads the heading's title as the text."""
    text = part.read_text()
    m = re.search(r"^## \d+\. Normative invariants\n(.*?)(?=^## )", text, re.S | re.M)
    if m:
        return {r.group(1): " ".join(r.group(2).split()) for r in REQUIREMENT.finditer(m.group(1))}
    found = {h.group(1): h.group(2).strip() for h in HEADING.finditer(text)}
    if not found:
        raise ValueError(f"{part.name} has no Normative invariants section and no requirement headings")
    return found


def cases(row: dict) -> str:
    """The conformance cases that prove a row, named after its requirement and its condition, for
    the conformance repository to realize (`7a` §7)."""
    key = row["requirement"].lower().replace("-", "_")
    cond = row.get("refuses_when")
    if cond:
        return f"admitted `{key}_holds`, refused `{cond}`, mutation `skip_{cond}`, the record names the row"
    return {"structural": f"absent `{key}_violation`",
            "comparative": f"vary `{key}_inputs`, unchanged `{key}_consequences`",
            "derivational": f"rederive `{key}_result`"}[row["evidence"]]


def view(constitution: dict, texts: dict[str, str]) -> str:
    env, decl = constitution["envelope"], constitution["declaration"]
    out = [f"# {env['identity']} — reading view", "",
           f"Part `{decl['restates']}` of the standard at revision `{decl['standard_revision']}`, "
           "with the decision for each requirement.", "",
           "| Requirement | Title | What the standard requires | Checked | Refused when | Proof | Cases | Reason |",
           "|---|---|---|---|---|---|---|---|"]
    for row in decl["enforcement"]:
        r = row["requirement"]
        refused = row.get("refuses_when") or f"nothing yet: {row.get('gap')}"
        out.append(f"| {r} | {row.get('title', '')} | {texts[r]} | `{row['checked']}` | {refused} | {row.get('proof', '')} "
                   f"| {cases(row)} | {row.get('reason', '')} |")
    return "\n".join(out) + "\n"


def main(constitution_md: Path, part: Path, view_to: Path | None) -> int:
    lanes = checker()
    blocks = lanes.blocks_in(constitution_md)
    if len(blocks) != 1:
        print(f"refused: {constitution_md.name} holds {len(blocks)} machine blocks")
        return 1
    c = lanes.read_block(blocks[0])
    decl = c.get("declaration", {})
    texts = requirements_of(part)
    rows = decl.get("enforcement") or []
    wrong = []
    if not decl.get("standard_revision"):
        wrong.append("the constitution names no standard_revision")
    decided = [r.get("requirement") for r in rows]
    for r in sorted({r for r in decided if decided.count(r) > 1}):
        wrong.append(f"{r} has more than one row")
    for r in decided:
        if r not in texts:
            wrong.append(f"{r} is not a requirement of {part.name}")
    for r in texts:
        if r not in decided:
            wrong.append(f"{r} has no row")
    for row in rows:
        refusal = "refuses_when" in row
        if refusal != (row.get("evidence") == "observational"):
            wrong.append(f"{row.get('requirement')}: a refusal takes observational evidence, a property any other class")
        if refusal == ("gap" in row):
            wrong.append(f"{row.get('requirement')}: a property names its gap, and a refusal names none")
        for field in ("title", "proof", "reason"):
            if '"' in row.get(field, ""):
                wrong.append(f"{row.get('requirement')}: a {field} holds no double quote")
        if row.get("gap") == "by_construction" and not row.get("proof"):
            wrong.append(f"{row.get('requirement')}: a by_construction row names its proof")
    if wrong:
        print("refused: " + "\n  ".join([f"{constitution_md.name} disagrees with {part.name}"] + wrong))
        return 1
    if view_to:
        view_to.parent.mkdir(parents=True, exist_ok=True)
        view_to.write_text(view(c, texts))
    print(f"{c['envelope']['identity']}: {len(rows)} rows agree with {part.name} at {decl['standard_revision']}")
    for gap in GAPS:
        found = [r["requirement"] for r in rows if r.get("gap") == gap]
        if found:
            print(f"coverage findings (EN-1), {gap}: nothing refuses {', '.join(found)}")
    ahead = [f"{r['requirement']} ({r['ahead'].replace('_', ' ')}, change {r['change']})" for r in rows if r.get("ahead")]
    if ahead:
        print(f"ahead of the standard: {', '.join(ahead)}")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    view_to = None
    if len(args) == 4 and args[2] == "--view":
        view_to = Path(args[3])
        args = args[:2]
    if len(args) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(args[0]), Path(args[1]), view_to))
