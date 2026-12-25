"""Write a reading view of each artifact from its machine block, and compare the views with the
prose people wrote.

    python3 -I tools/lanes/draw_reading_views.py <views folder> <proposal>... [--compare]

The tool reads every file each proposal lists, as a candidate or as policy, and nothing else
(GC-4). For each artifact it writes `<views folder>/<KIND>/<NAME>.md`: the identity, the envelope as
a table, and each declaration field in the block's order. A list of mappings becomes a table. A view
holds nothing but what the block holds, so it cannot drift from it. Views are written, never
committed.

**The view of a shared policy artifact is the whole artifact** (D59). This covers the kind
definitions, constitutions, disclosure views, authorities, kind vocabulary, admissibility table
and evidence content rule. A person writes only what the block cannot say. The block gives
the rest, in the words every artifact of its kind shares: header rows such as kind, lane, authority
and acceptance, and sections such as a definition's identity, governance, references, changes and
projection, or a constitution's paragraph on how each requirement is enforced. The view puts each
part the person left out in its place, so a reader sees the complete artifact.

**`--compare` reports prose that its block does not back.** For each person's `.md` file, it reads
the prose outside the machine block. It reports each identity the prose names in backticks that
neither a proposal nor the block names, and each word the prose puts in a table's first column that the block never
uses. It ends with
`<n> of <m> artifacts with prose name something their block does not hold`. The owner decides from
the report which prose to retire. It also reports each header row or section the author of a shared
policy artifact wrote that says exactly what the block gives, and ends with
`<n> parts restate what their block gives`. The tool exits 0 either way: drift is a finding to read,
not a refusal.

Uses only the Python standard library.
"""

from __future__ import annotations

import re
import sys
import textwrap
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


# ---------- the page of a shared policy artifact ----------

LANES = {"PP": "platform policy", "PB": "platform behavior", "PE": "platform binding", "DP": "domain policy", "DB": "domain behavior",
         "DE": "domain binding", "FP": "federation policy"}
JUDGES = {
    "platform_profile": ("the platform profile that judges it", "profile that judges"),
    "platform_profile_and_environment_profile": ("the platform profile and the environment profile that judge it", "profiles that judge"),
    "domain_profile": ("the domain profile that judges it", "profile that judges"),
    "constituted_by": ("the authority that constituted it", None),
}
ROW = re.compile(r"^\| \*\*(.+?)\*\* \|")
# The order of each kind's sections. A section the author writes keeps its place, and one the block
# gives goes where this order puts it. `*` stands for every section the order does not name.
SECTIONS = {
    "kind_definition": ["Identity", "Governance", "The declaration", "*", "References", "Changes", "Projection"],
    "platform_constitution": ["What it holds", "*", "How each requirement is enforced", "Conditions it defines"],
    "disclosure_view": ["What it governs", "*"],
    "platform_authority": ["*"],
    "kind_vocabulary": ["*"],
    "admissibility_table": ["*"],
    "evidence_content_rule": ["*"],
}
# The order of the rows of each table, by the section that holds it; "" is the opening.
ROWS = {
    "": ["Kind", "Lane", "Authority", "Accepted by", "Defines", "Projection", "Restates", "Seeded from",
         "Obligations", "Standard revision", "Applies to", "*"],
    "What it governs": ["Use", "Source", "Carries", "Leaves out", "*"],
}


def fill(text: str) -> str:
    return textwrap.fill(text, 100, break_long_words=False, break_on_hyphens=False)


def words(items) -> str:
    """`a`, `b` and `c`, written as a list of words."""
    return ", ".join(f"`{x}`" for x in items)


def reference_fields(fields: dict, trace: list) -> list[str]:
    out = []
    for k, d in fields.items():
        if k in trace or not isinstance(d, dict):
            continue
        if d.get("holds") == "reference" or (d.get("holds") == "list" and d.get("of") == "reference"):
            out.append(k)
        for sub in [d] + list(d.get("options") or []):
            if isinstance(sub, dict) and isinstance(sub.get("fields"), dict):
                out += [f"{k}.{x}" for x in reference_fields(sub["fields"], trace)]
    return out


def governance_of(entry: dict) -> str:
    """How an artifact of one defined kind names what governs it, or nothing when genesis may leave it out."""
    after = entry.get("after_genesis_governed_by")
    if entry.get("governance_assertion") != "required" or after not in JUDGES:
        return ""
    if entry.get("namespace") == "domain":
        return f"names what governs it: {JUDGES[after][0]}. It may never write `governed_by: genesis`."
    return f"always names what governs it: {JUDGES[after][0]}. It may never write `governed_by: genesis`, even at genesis."


def kind_definition_parts(decl: dict, rows: list, parts: dict) -> None:
    """A definition may define one concept on several roads, so each part speaks of each kind it defines."""
    kinds = decl["defines"]
    authored = [e for e in kinds if e.get("pattern")]
    named = [f"`{e['kind']}`" + (f", code `{e['pattern'][:4]}`, lane {LANES[e['pattern'][:2]]}" if e.get("pattern") else ", which runs produce") for e in kinds]
    rows.append(("", f"| **Defines** | {'; '.join(named)} |"))
    domain = [e for e in authored if e["namespace"] == "domain"]
    if domain:
        forms = " and ".join(f"`<domain>::{e['pattern']}`" for e in domain)
        parts["Identity"] = (f"**In a domain, each artifact's identity takes the form {forms}.** `<domain>` is "
                             "the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.")
    says = [(e, governance_of(e)) for e in authored if governance_of(e)]
    if says:
        parts["Governance"] = " ".join(f"**Each {e['kind'].replace('_', ' ') if len(authored) > 1 else 'artifact'}** {s}" for e, s in says)
    trace = decl.get("trace_fields") or []
    refs = reference_fields(decl.get("fields") or {}, trace)
    if trace == ["provenance"] and not refs:
        after = next((e.get("after_genesis_governed_by") for e, _ in says), None)
        carried = f" The envelope's `governed_by` carries the {JUDGES[after][1]} it." if after and JUDGES[after][1] else ""
        parts["References"] = f"**The declaration has no reference fields.**{carried} `provenance` is a trace field. Construction records it without resolving it."
    elif trace == ["provenance"]:
        parts["References"] = ("**`provenance` is a trace field.** Construction records it without resolving it. Every other "
                               "reference resolves to an admitted artifact of the kind its field names.")
    elif refs and not trace:
        parts["References"] = "**Every reference resolves to an admitted artifact of the kind its field names.**"
    changes = decl.get("changes") or {}
    if authored and changes.get("meaning_changes_when") == ["any_declaration_field"] and changes.get("meaning_kept_when") == ["prose"]:
        parts["Changes"] = ("**A change to any declaration field changes the artifact's meaning.** The artifact keeps its "
                            "identity, and the change arrives in a new snapshot. Rewording the prose changes no meaning.")
    if authored and decl.get("projection") == "none":
        parts["Projection"] = "This kind has no projection of its own. Each artifact appears in the snapshot's kind index and identity index."


def constitution_parts(identity: str, decl: dict, rows: list, parts: dict) -> None:
    rows.append(("", f"| **Standard revision** | `{decl['standard_revision']}` |"))
    lanes = decl.get("applies_to") or []
    if sorted(lanes) == sorted(LANES[c].replace(" ", "_") for c in LANES):
        rows.append(("", "| **Applies to** | Artifacts in every lane |"))
    elif lanes:
        named = [x.replace("_", " ") for x in lanes]
        rows.append(("", f"| **Applies to** | Artifacts in the {' and '.join([', '.join(named[:-1]), named[-1]] if len(named) > 1 else named)} lanes |"))
    part, first = decl["restates"], (decl.get("enforcement") or [{}])[0].get("requirement")
    if first:
        parts["How each requirement is enforced"] = (
            f"**The machine block's `enforcement` holds one row for each requirement of part `{part}`.** A row names where the "
            "rule runs, and the condition the checker reports when it refuses. A row with no condition names its gap instead: "
            "`pending` when a later activity or slice refuses it, `by_construction` when construction's own code makes it hold, "
            "and `not_platform` when it binds the standard. A refusal names the row by its constitution and requirement: "
            f"`{identity}#{first}`. Read each requirement in part `{part}` of the standard, at the revision this constitution names.")


def seeded_from(decl: dict, rows: list) -> None:
    items = (decl.get("provenance") or {}).get("items") or []
    if len(items) == 1:
        rows.append(("", f"| **Seeded from** | Checklist item {items[0]} |"))


def standard_parts(block: dict) -> tuple[list[tuple[str, str]], dict[str, str]]:
    """The table rows, each with the section that holds it, and the sections the block of a shared
    policy artifact determines, in the words every artifact of its kind shares. A person writes
    only what differs."""
    env, decl = block["envelope"], block["declaration"]
    gov = env.get("governance") or {}
    code = env["identity"].split("::")[1][:4]
    authority = str(gov.get("authority", "")).split("::")[-1].removeprefix("PPAU_").lower().replace("_", " ")
    accepted = " and ".join(f"The {a.replace('_', ' ')}" for a in gov.get("accepted_by") or [])
    rows = [("", f"| **Kind** | `{env['kind']}`, code `{code}` |"), ("", f"| **Lane** | {LANES[code[:2]].capitalize()} |"),
            ("", f"| **Authority** | The {authority} authority |"), ("", f"| **Accepted by** | {accepted} |")]
    parts: dict[str, str] = {}
    kind = env["kind"]
    if kind == "kind_definition":
        kind_definition_parts(decl, rows, parts)
    elif kind == "platform_constitution":
        constitution_parts(env["identity"], decl, rows, parts)
    elif kind == "disclosure_view":
        rows.append(("", f"| **Projection** | `{decl['projection']}` |"))
        seeded_from(decl, rows)
        rows += [("What it governs", f"| **Carries** | {words(decl.get('carries') or [])} |"),
                 ("What it governs", f"| **Leaves out** | {words(decl.get('omits') or [])} |")]
    elif kind == "kind_vocabulary":
        seeded_from(decl, rows)
    return rows, {k: fill(v) for k, v in parts.items()}


def split_page(text: str) -> tuple[str, list[tuple[str, str]], str]:
    """A person's file as its opening, its sections by heading, and its machine block."""
    head, sep, block = text.partition("\n## Machine block\n")
    pieces = re.split(r"^## (.+)\n", head, flags=re.M)
    return pieces[0].strip(), [(pieces[i], pieces[i + 1].strip()) for i in range(1, len(pieces), 2)], sep + block


def rank(order: list, name: str) -> int:
    return order.index(name) if name in order else order.index("*")


def with_rows(body: str, rows: list[str], order: list) -> str:
    """The text with each row put into its table, in the table's order."""
    lines = body.split("\n")
    table = [i for i, ln in enumerate(lines) if ROW.match(ln)]
    have = {ROW.match(lines[i]).group(1) for i in table}
    add = [r for r in rows if ROW.match(r).group(1) not in have]
    if not add:
        return body
    if not table:
        return body + "\n\n| | |\n|---|---|\n" + "\n".join(add)
    for r in add:
        r_rank = rank(order, ROW.match(r).group(1))
        table = [i for i, ln in enumerate(lines) if ROW.match(ln)]
        at = next((i for i in table if rank(order, ROW.match(lines[i]).group(1)) > r_rank), table[-1] + 1)
        lines.insert(at, r)
    return "\n".join(lines)


def standard_page(text: str, block: dict) -> str:
    """The whole artifact: the person's prose, with each row and section they left to the block."""
    opening, sections, machine = split_page(text)
    rows, parts = standard_parts(block)
    opening = with_rows(opening, [r for t, r in rows if t == ""], ROWS[""])
    sections = [(n, with_rows(b, [r for t, r in rows if t == n], ROWS.get(n, ["*"]))) for n, b in sections]
    order = SECTIONS[block["envelope"]["kind"]]
    named = [n for n, _ in sections]
    for name, body in parts.items():
        if name not in named:
            at = next((i for i, n in enumerate(named) if rank(order, n) > rank(order, name)), len(named))
            sections.insert(at, (name, body))
            named.insert(at, name)
    return opening + "\n\n" + "".join(f"## {n}\n\n{b}\n\n" for n, b in sections) + machine.lstrip("\n")


def restated(text: str, block: dict) -> list[str]:
    """The rows and sections a person wrote that say exactly what the block gives."""
    opening, sections, _ = split_page(text)
    rows, parts = standard_parts(block)
    flat = lambda s: " ".join(s.split())
    bodies = {"": opening, **dict(sections)}
    out = [f"its {ROW.match(r).group(1)} row" for t, r in rows if r in bodies.get(t, "").split("\n")]
    return out + [f"its {n} section" for n, b in sections if n in parts and flat(b) == flat(parts[n])]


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
    written, drift, prose, restating = 0, 0, 0, 0
    for identity, f in sorted(seen.items()):
        blocks = check_lanes.blocks_in(f)
        if len(blocks) != 1:
            print(f"refused: {f.name} holds {len(blocks)} machine blocks")
            return 1
        block = check_lanes.read_block(blocks[0])
        kind = str(block.get("envelope", {}).get("kind", "unknown")).upper()
        out = views / kind / f"{identity.split('::')[1]}.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        text = f.read_text() if f.suffix == ".md" else ""
        shared = bool(text) and block.get("envelope", {}).get("kind") in SECTIONS
        out.write_text(standard_page(text, block) if shared else view(block))
        written += 1
        if not compare or not text:
            continue
        for part in restated(text, block) if shared else []:
            restating += 1
            print(f"{f.name}: {part} says only what the block gives")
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
        print(f"{restating} parts restate what their block gives")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
