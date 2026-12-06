"""Write a reading view of each artifact from its machine block, and compare the views with the
prose people wrote.

    python3 -I tools/lanes/draw_reading_views.py <views folder> <proposal>... [--compare]

The tool reads every file each proposal lists, as a candidate or as policy, and nothing else
(GC-4). For each artifact it writes `<views folder>/<KIND>/<NAME>.md`: the identity, the envelope as
a table, and each declaration field in the block's order. A list of mappings becomes a table. A view
holds nothing but what the block holds, so it cannot drift from it. Views are written, never
committed.

**A kind contract's view is the whole contract** (D59). A person writes only what the block cannot
say: the opening, what each field means, the rules and the parts of the standard it restates. The
block gives the rest, in the words every contract shares: the header rows, and the identity,
governance, references, changes and projection sections. The view puts each one the person left out
in its place, so a reader sees the complete contract.

**`--compare` reports prose that its block does not back.** For each person's `.md` file, it reads
the prose outside the machine block. It reports each identity the prose names in backticks that
neither a proposal nor the block names, and each word the prose puts in a table's first column that the block never
uses. It ends with
`<n> of <m> artifacts with prose name something their block does not hold`. The owner decides from
the report which prose to retire. It also reports each header row or section a kind contract's
author wrote that says exactly what the block gives, and ends with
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


# ---------- a kind contract's page ----------

LANES = {"PP": "platform policy", "PB": "platform behavior", "DP": "domain policy", "DB": "domain behavior"}
ORDER = {"Identity": 0, "Governance": 1, "The declaration": 2, "References": 4, "Changes": 5, "Projection": 6}
JUDGES = {
    "platform_profile": ("the platform profile that judges it", "profile that judges"),
    "platform_profile_and_environment_profile": ("the platform profile and the environment profile that judge it", "profiles that judge"),
    "domain_profile": ("the domain profile that judges it", "profile that judges"),
    "constituted_by": ("the authority that constituted it", None),
}
ROW = re.compile(r"^\| \*\*(.+?)\*\* \|", re.M)


def fill(text: str) -> str:
    return textwrap.fill(text, 100, break_long_words=False, break_on_hyphens=False)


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


def contract_parts(block: dict) -> tuple[list[str], dict[str, str]]:
    """The header rows and the sections a kind contract's block determines, in the words every
    contract shares. A person writes only what differs."""
    env, decl = block["envelope"], block["declaration"]
    gov = env.get("governance") or {}
    code, target = env["identity"].split("::")[1][:4], decl["identity_rules"]["pattern"][:4]
    authority = str(gov.get("authority", "")).split("::")[-1].removeprefix("PPAU_").lower().replace("_", " ")
    accepted = " and ".join(f"The {a.replace('_', ' ')}" for a in gov.get("accepted_by") or [])
    note = f", lane {LANES[target[:2]]}" if target[:2] in ("DP", "DB") else ""
    rows = [f"| **Kind** | `{env['kind']}`, code `{code}` |", f"| **Lane** | {LANES[code[:2]].capitalize()} |",
            f"| **Authority** | The {authority} authority |", f"| **Accepted by** | {accepted} |",
            f"| **Contract for** | `{decl['contract_for']}`, code `{target}`{note} |"]
    parts = {}
    ns = decl["identity_rules"]["namespace"]
    if ns == "domain":
        parts["Identity"] = (f"**Each artifact's identity takes the form `<domain>::{decl['identity_rules']['pattern']}`.** `<domain>` is "
                             "the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.")
    after = decl.get("after_genesis_governed_by")
    judged = decl.get("governance_assertion") == "required" and after in JUDGES
    if judged and ns == "domain":
        parts["Governance"] = f"**Each artifact names what governs it:** {JUDGES[after][0]}. It may never write `governed_by: genesis`."
    elif judged:
        parts["Governance"] = (f"**Each artifact always names what governs it:** {JUDGES[after][0]}. It may never write "
                               "`governed_by: genesis`, even at genesis.")
    trace = decl.get("trace_fields") or []
    refs = reference_fields(decl.get("fields") or {}, trace)
    if trace == ["provenance"] and not refs:
        carried = f" The envelope's `governed_by` carries the {JUDGES[after][1]} it." if judged and JUDGES[after][1] else ""
        parts["References"] = f"**The declaration has no reference fields.**{carried} `provenance` is a trace field. Construction records it without resolving it."
    elif trace == ["provenance"]:
        parts["References"] = ("**`provenance` is a trace field.** Construction records it without resolving it. Every other "
                               "reference resolves to an admitted artifact of the kind its field names.")
    elif refs and not trace:
        parts["References"] = "**Every reference resolves to an admitted artifact of the kind its field names.**"
    changes = decl.get("changes") or {}
    if changes.get("meaning_changes_when") == ["any_declaration_field"] and changes.get("meaning_kept_when") == ["prose"]:
        parts["Changes"] = ("**A change to any declaration field changes the artifact's meaning.** The artifact keeps its "
                            "identity, and the change arrives in a new snapshot. Rewording the prose changes no meaning.")
    if decl.get("projection") == "none":
        parts["Projection"] = "This kind has no projection of its own. Each artifact appears in the snapshot's kind index and identity index."
    return rows, {k: fill(v) for k, v in parts.items()}


def split_page(text: str) -> tuple[str, list[tuple[str, str]], str]:
    """A person's contract file as its opening, its sections by heading, and its machine block."""
    head, sep, block = text.partition("\n## Machine block\n")
    pieces = re.split(r"^## (.+)\n", head, flags=re.M)
    return pieces[0].strip(), [(pieces[i], pieces[i + 1].strip()) for i in range(1, len(pieces), 2)], sep + block


def contract_page(text: str, block: dict) -> str:
    """The whole contract: the person's prose, with each row and section they left to the block."""
    opening, sections, machine = split_page(text)
    rows, parts = contract_parts(block)
    have = set(ROW.findall(opening))
    add = [r for r in rows if ROW.match(r).group(1) not in have]
    if add and "|---|---|\n" in opening:
        opening = opening.replace("|---|---|\n", "|---|---|\n" + "".join(r + "\n" for r in add), 1)
    elif add:
        opening += "\n\n| | |\n|---|---|\n" + "\n".join(add)
    named = [n for n, _ in sections]
    for name, body in parts.items():
        if name not in named:
            at = next((i for i, (n, _) in enumerate(sections) if ORDER.get(n, 3) > ORDER[name]), len(sections))
            sections.insert(at, (name, body))
            named.insert(at, name)
    return opening + "\n\n" + "".join(f"## {n}\n\n{b}\n\n" for n, b in sections) + machine.lstrip("\n")


def restated(text: str, block: dict) -> list[str]:
    """The rows and sections a person wrote that say exactly what the block gives."""
    opening, sections, _ = split_page(text)
    rows, parts = contract_parts(block)
    flat = lambda s: " ".join(s.split())
    out = [f"its {ROW.match(r).group(1)} row" for r in rows if r in opening.splitlines()]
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
        contract = bool(text) and block.get("envelope", {}).get("kind") == "kind_contract"
        out.write_text(contract_page(text, block) if contract else view(block))
        written += 1
        if not compare or not text:
            continue
        for part in restated(text, block) if contract else []:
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
