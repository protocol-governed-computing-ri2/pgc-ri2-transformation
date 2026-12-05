"""Draw a specification package's diagrams (D-20, PF-7).

    python3 -I draw_diagrams.py <CR> <RI-2 transformation>

<CR> is a CR file, `<domain>/dossier/change_requests/cr_<n>/CR_<n>_REQUEST_<DOMAIN>.md`. A tool refuses
a file whose name disagrees with its folder `cr_<n>` or with the domain its DN-1 declares.

It writes `diagrams/` beside the CR: Markdown files with Mermaid diagrams and tables, drawn from the
package's blocks alone. GitHub draws the Mermaid blocks. Nobody edits a diagram: `check_cr.py` draws them
again and refuses a package whose committed diagrams differ, byte for byte.

| Diagram | Shows |
| --- | --- |
| `records.md` | The records and their links, as an ER diagram, with each field's facts |
| `lifecycles.md` | Each record's stages and transitions, as a state diagram |
| `workflow_map.md` | Who starts each workflow, what it announces, and who hears it |
| `rules.md` | Every rule, by kind |
| `run_cases.md` | Every run case |

It exits 0 when it writes the diagrams, 1 when the package breaks the format, and 3 on a defect of its
own.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

HEAD = "> Drawn by `draw_diagrams.py` from the package's blocks. Do not edit: `check_cr.py` draws it again and compares."
CARDINALITY = {"one to one": "||--||", "one to many": "||--o{", "many to many": "}o--o{"}


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ident(words: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(words).lower()).strip("_")


def entity(words: str) -> str:
    return ident(words).upper()


def cell(v) -> str:
    if isinstance(v, dict):
        v = ", ".join(f"{k}: {cell(x)}" for k, x in v.items())
    elif isinstance(v, list):
        v = ", ".join(cell(x) for x in v)
    return str(v).replace("|", "\\|").replace("\n", " ")


def quoted(text: str) -> str:
    return str(text).replace('"', "'")


def records(blocks: list[dict]) -> dict[str, dict]:
    """Each record's RC and LC blocks merged, in the order of its RC block."""
    out: dict[str, dict] = {}
    for b in blocks:
        if b["prefix"] in ("RC", "LC"):
            v = b["value"]
            r = out.setdefault(v["state"], {"ids": []})
            r["ids"].append(b["id"])
            r.update(v)
    return out


def view_records(blocks: list[dict]) -> str:
    recs = records(blocks)
    links = [b for b in blocks if b["prefix"] == "LK"]
    lines = ["# Records", "", HEAD, "", "```mermaid", "erDiagram"]
    for name, r in recs.items():
        lines.append(f"    {entity(name)} {{")
        for field, f in (r.get("fields") or {}).items():
            key = " PK" if f.get("role") == "identity" else (" UK" if f.get("unique_within") else "")
            notes = ["required" if f.get("required") else "optional"]
            if f.get("changes"):
                notes.append(f"changes {f['changes']}")
            if f.get("erased_when"):
                notes.append(f"erased when {f['erased_when']}")
            lines.append(f"        {ident(f.get('type', 'text'))} {ident(field)}{key} \"{quoted(' · '.join(notes))}\"")
        lines.append("    }")
    for b in links:
        v = b["value"]
        arrow = CARDINALITY.get(v.get("cardinality"), "||--o{")
        lines.append(f"    {entity(v['from'])} {arrow} {entity(v['to'])} : \"{quoted(v['link'])}\"")
    lines += ["```", ""]
    for name, r in recs.items():
        lines += [f"## {name}", "", f"Blocks: {', '.join(r['ids'])}. Identity: {cell(r.get('identity'))}.", "",
                  "| Field | Type | Role | Required | Unique | Changes | Erased when |",
                  "| --- | --- | --- | --- | --- | --- | --- |"]
        for field, f in (r.get("fields") or {}).items():
            lines.append(f"| {field} | {cell(f.get('type', ''))} | {cell(f.get('role', ''))} | "
                         f"{'yes' if f.get('required') else 'no'} | {cell(f.get('unique_within', '—'))} | "
                         f"{cell(f.get('changes', '—'))} | {cell(f.get('erased_when', '—'))} |")
        lines.append("")
    if links:
        lines += ["## Links", "", "| Link | From | To | Cardinality | Block |", "| --- | --- | --- | --- | --- |"]
        lines += [f"| {b['value']['link']} | {b['value']['from']} | {b['value']['to']} | "
                  f"{b['value'].get('cardinality', '')} | {b['id']} |" for b in links]
        lines.append("")
    return "\n".join(lines)


def view_lifecycles(blocks: list[dict]) -> str:
    lines = ["# Lifecycles", "", HEAD, "",
             "Each record's stages. A bold stage is final. A record that keeps its stage in a field stays",
             "in a final stage: RI-2 never removes it.", ""]
    for name, r in records(blocks).items():
        lc = r.get("lifecycle") or {}
        final = lc.get("final") or []
        lines += [f"## {name}", "", "```mermaid", "stateDiagram-v2", "    direction LR"]
        for st in lc.get("states") or []:
            lines.append(f"    state \"{quoted(st)}\" as {ident(st)}")
        for t in lc.get("transitions") or []:
            start = ident(t["from"]) if "from" in t else "[*]"
            lines.append(f"    {start} --> {ident(t['to'])} : {quoted(t.get('by', ''))}")
        if final:
            lines.append("    classDef final font-weight:bold,stroke-width:3px")
            lines.append(f"    class {','.join(ident(s) for s in final)} final")
        lines += ["```", ""]
    return "\n".join(lines)


def view_workflow_map(blocks: list[dict]) -> str:
    actors = {b["value"].get("actor"): b["id"] for b in blocks if b["prefix"] == "AC"}
    events = {b["id"]: b for b in blocks if b["prefix"] == "EV"}
    lines = ["# Workflow map", "", HEAD, "", "Who starts each workflow, what it announces, and who hears it.", "",
             "```mermaid", "flowchart LR"]
    rows = []
    for b in blocks:
        if b["prefix"] != "WF":
            continue
        v = b["value"]
        wf = ident(b["id"])
        lines.append(f"    {wf}[\"{quoted(v['operation'])}\"]")
        trigger = v.get("trigger") or {}
        for actor in (v.get("authorization") or {}).get("actors") or []:
            aid = ident(actors.get(actor, actor))
            lines.append(f"    {aid}([\"{quoted(actor)}\"]) -->|\"{quoted(trigger.get('intent', v['operation']))}\"| {wf}")
        for ev in v.get("announces") or []:
            e = events.get(ev)
            if not e:
                continue
            eid = ident(ev)
            lines.append(f"    {wf} --> {eid}>\"{quoted(e['value'].get('event'))}\"]")
            heard = e["value"].get("heard_by") or []
            for h in heard:
                lines.append(f"    {eid} -.-> {ident(h)}[\"{quoted(h)}\"]")
            if not heard:
                lines.append(f"    {eid} -.-> {eid}_none[\"no listener yet\"]")
            rows.append(f"| {v['operation']} ({b['id']}) | {cell(trigger)} | {e['value'].get('event')} ({ev}) | "
                        f"{cell(heard) if heard else 'nobody yet'} |")
    lines += ["```", "", "| Workflow | Trigger | Announces | Heard by |", "| --- | --- | --- | --- |"] + rows + [""]
    return "\n".join(lines)


def view_rules(blocks: list[dict]) -> str:
    lines = ["# Rules", "", HEAD, "", "| Rule | Kind | Applies to | Holds | Refuses with | Enforced by |",
             "| --- | --- | --- | --- | --- | --- |"]
    for b in blocks:
        if b["prefix"] != "RU":
            continue
        v = b["value"]
        kind = v.get("kind") or ("transition" if v.get("applies_to") else "")
        lines.append(f"| {b['id']}, {cell(b['title'])} | {cell(kind)} | {cell(v.get('applies_to', '—'))} | "
                     f"{cell(v.get('holds', ''))} | {cell(v.get('refuses_with', '—'))} | {cell(v.get('enforced_by', '—'))} |")
    return "\n".join(lines + [""])


def view_run_cases(blocks: list[dict]) -> str:
    lines = ["# Run cases", "", HEAD, "", "| Case | Given | Request | Then | Shows | Runs |",
             "| --- | --- | --- | --- | --- | --- |"]
    for b in blocks:
        if b["prefix"] != "RN":
            continue
        v = b["value"]
        runs = "in RI-2" if b["feeds"] else "package only"
        lines.append(f"| {b['id']}, {cell(b['title'])} | {cell(v.get('given', ''))} | {cell(v.get('request', ''))} | "
                     f"{cell(v.get('then', ''))} | {cell((v.get('shows') or {}).get('message', '—'))} | {runs} |")
    return "\n".join(lines + [""])


def render(blocks: list[dict]) -> dict[str, str]:
    """Every diagram, by file name. A pure function of the blocks."""
    return {
        "records.md": view_records(blocks),
        "lifecycles.md": view_lifecycles(blocks),
        "workflow_map.md": view_workflow_map(blocks),
        "rules.md": view_rules(blocks),
        "run_cases.md": view_run_cases(blocks),
    }


def run(cr: Path, transformation: Path) -> int:
    project = load("package_to_ledger", Path(__file__).resolve().parent / "package_to_ledger.py")
    ledger = project.load_ledger_module(transformation)
    try:
        blocks = project.read_blocks(cr, ledger)
    except project.FormatError as e:
        print(f"refused: {e}")
        return 1
    diagrams = cr.parent / "diagrams"
    diagrams.mkdir(exist_ok=True)
    for name, text in render(blocks).items():
        (diagrams / name).write_text(text)
    print(f"wrote {len(render(blocks))} diagrams into {diagrams}")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__.split("\n\n")[1])
        return 2
    try:
        return run(Path(argv[1]).resolve(), Path(argv[2]).expanduser().resolve())
    except Exception as e:  # noqa: BLE001 — a crash is the tool's defect, never the package's
        print(f"refused: draw_diagrams.py stopped on a defect of its own: {type(e).__name__}: {e}")
        return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv))
