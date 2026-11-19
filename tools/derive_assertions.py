"""Generate a constitution's invariants from its decision table.

Run: python3 -I tools/derive_assertions.py <constitution.md> <standard-part.md> <out-dir> [--view <file>]

The constitution's `enforcement` holds one row for each requirement of the part it restates. The
tool reads the rows and the part's "Normative invariants" section. It writes one invariant for each
row into <out-dir>, named after its requirement: the row for KV-8 gives `PPIV_KV_8_V0.md`. Each
generated invariant is derived (GO-9): its `provenance` names the constitution and the standard's
revision, and it copies no text from the standard. With `--view`, the tool also writes a reading
view that joins each requirement's text with its row. Nobody commits the view.

The caller passes the part file at the revision the constitution names. The tool refuses and writes
nothing when any row or list disagrees with the part, when a refusal row lacks observational
evidence, when a property row names no gap, and when a `by_construction` row names no proof. It reports each property row as a coverage finding
(EN-1), grouped by its gap: `pending`, `by_construction` or `not_platform`. Two runs over the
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
    "by_construction": "No condition. Construction's own code makes it hold, and a test of construction proves it",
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


def name_of(requirement: str) -> str:
    """The invariant's name: the requirement's identity in capitals, such as PPIV_TR_15A_V0."""
    return f"PPIV_{requirement.replace('-', '_').upper()}_V0"


def discharge(row: dict) -> list[str]:
    """The evidence a generated invariant names. Each word points at a conformance case, named
    after the requirement and the condition, for the conformance repository to realize."""
    key = row["requirement"].lower().replace("-", "_")
    cond = row.get("refuses_when")
    if cond:
        return ["  discharge:", "    observational:", f"      admitted: {key}_holds",
                f"      refused: [{cond}]", f"      mutation: skip_{cond}",
                "      attribution: refusal_record_names_this_invariant"]
    return {
        "structural": ["  discharge:", "    structural:", f"      absent: {key}_violation"],
        "comparative": ["  discharge:", "    comparative:", f"      vary: {key}_inputs", f"      unchanged: {key}_consequences"],
        "derivational": ["  discharge:", "    derivational:", f"      rederive: {key}_result"],
    }[row["evidence"]]


def invariant(constitution: dict, part: str, row: dict) -> str:
    env, decl = constitution["envelope"], constitution["declaration"]
    req, cond = row["requirement"], row.get("refuses_when")
    name = name_of(req)
    gov = env["governance"]
    form = "refusal" if cond else "property"
    title = row.get("title")
    lines = [
        f"# {name} — {title[0].upper() + title[1:] if title else 'Generated invariant for ' + req}",
        "",
        f"identity: `platform::{name}`",
        "",
        f"`tools/derive_assertions.py` wrote this invariant from the decision for {req} in",
        f"`{env['identity']}`. Read {req} in part `{part}` of the standard, at revision",
        f"`{decl['standard_revision']}`. The requirement governs. Nobody edits this file.",
        "",
        "| | |",
        "|---|---|",
        "| **Kind** | `platform_invariant`, code `PPIV` |",
        "| **Lane** | Platform policy |",
        f"| **Constitution** | `{env['identity']}` |",
        f"| **Requirement** | {req} |",
        f"| **Form** | {form.capitalize()} |",
        f"| **Checked** | `{row['checked']}` |",
        f"| **Refused when** | {'`' + cond + '`' if cond else GAPS[row['gap']]} |",
        f"| **Evidence** | {row['evidence'].capitalize()} |",
    ] + ([f"| **Proved by** | {row['proof']} |"] if row.get("proof") else []) + [
        "",
        "## Machine block",
        "",
        "```yaml",
        "envelope:",
        f"  identity: platform::{name}",
        "  version: 0",
        "  kind: platform_invariant",
        "  governance:",
        f"    authority: {gov['authority']}",
        f"    governed_by: {gov['governed_by']}",
        f"    proposed_by: {gov['proposed_by']}",
        f"    accepted_by: [{', '.join(gov['accepted_by'])}]",
        "declaration:",
        f"  constitution: {env['identity']}",
        f"  requirement: [{req}]",
        f"  form: {form}",
        f"  checked: {row['checked']}",
    ]
    if cond:
        lines.append(f"  refuses_when: {cond}")
    else:
        lines.append(f"  gap: {row['gap']}")
    if title:
        lines.append(f"  title: \"{title}\"")
    if row.get("proof"):
        lines.append(f"  proof: \"{row['proof']}\"")
    lines += discharge(row)
    lines += ["  provenance:", f"    derived_from: {env['identity']}",
              f"    standard_revision: \"{decl['standard_revision']}\"", "```", ""]
    return "\n".join(lines)


def view(constitution: dict, texts: dict[str, str]) -> str:
    env, decl = constitution["envelope"], constitution["declaration"]
    out = [f"# {env['identity']} — reading view", "",
           f"Part `{decl['restates']}` of the standard at revision `{decl['standard_revision']}`, "
           "with the decision for each requirement.", "",
           "| Requirement | Title | What the standard requires | Checked | Refused when | Proof | Reason |",
           "|---|---|---|---|---|---|---|"]
    for row in decl["enforcement"]:
        r = row["requirement"]
        refused = row.get("refuses_when") or f"nothing yet: {row.get('gap')}"
        out.append(f"| {r} | {row.get('title', '')} | {texts[r]} | `{row['checked']}` | {refused} | {row.get('proof', '')} "
                   f"| {row.get('reason', '')} |")
    return "\n".join(out) + "\n"


def main(constitution_md: Path, part: Path, out: Path, view_to: Path | None) -> int:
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
    if sorted(decl.get("obligations", [])) != sorted(texts):
        wrong.append("obligations differ from the part's requirements")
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
    expected = [f"platform::{name_of(r)}" for r in decided]
    if decl.get("invariants") != expected:
        wrong.append(f"invariants must list {', '.join(expected)}, in row order")
    if wrong:
        print("refused: " + "\n  ".join([f"{constitution_md.name} disagrees with {part.name}"] + wrong))
        return 1
    files = {out / f"{name_of(r['requirement'])}.md": invariant(c, decl["restates"], r) for r in rows}
    out.mkdir(parents=True, exist_ok=True)
    for path, text in files.items():
        path.write_text(text)
    if view_to:
        view_to.parent.mkdir(parents=True, exist_ok=True)
        view_to.write_text(view(c, texts))
    print(f"wrote {len(files)} invariants for {c['envelope']['identity']} from {part.name} at {decl['standard_revision']}")
    for gap in GAPS:
        found = [r["requirement"] for r in rows if r.get("gap") == gap]
        if found:
            print(f"coverage findings (EN-1), {gap}: nothing refuses {', '.join(found)}")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    view_to = None
    if len(args) == 5 and args[3] == "--view":
        view_to = Path(args[4])
        args = args[:3]
    if len(args) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(args[0]), Path(args[1]), Path(args[2]), view_to))
