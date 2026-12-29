"""Read a change's contract: its parent, its children and its translation (`doc/CHANGE_REQUESTS.md`).

    python3 -I contract.py <parent contract>            print each clause, by name
    python3 -I contract.py <parent contract> --review   print the owner review of the change

A change `CR_<n>` of a domain sits in `<domain>/dossier/change_requests/cr_<n>/` and holds:

- the parent contract, `CR_<n>_PARENT_<DOMAIN>.md`;
- one child contract per workflow the parent's workflow table names, `CR_<n>_<WORKFLOW>.md`;
- the translation, `CR_<n>_TRANSLATION_<DOMAIN>.yaml`: the package's elements, each keyed by its
  permanent name, each naming in `from` the clauses it rests on.

Each contract binds only below its one `## Authoritative` line. Above it sit the title, the
`## Non-authoritative` heading and quoted notes, which bind nothing. Below it sit headings, numbered
paragraphs and tables. Every binding clause carries a permanent name: a numbered paragraph starts
with it, as in ``1. `policy.retries` · …``, and a table row holds it in its `Name` column. A table
keyed by a `Field` column names each row by its field instead, and a `Record or log` column
qualifies the field with its record. A child's names are qualified by its workflow, as in
`register_contact/rule.permission`, so each child may use the same short names.

The reader refuses a second or a missing `## Authoritative` line, unexpected content, an unnamed
clause, a name of the wrong form or of an unknown kind, a name used twice in its scope, an
unfilled prompt, a table row of the wrong width, and a clause that names an identity only a machine
builds, such as a kind code or a digest (TR-6). The canonical form of a contract holds only
what binds: its identity, its headings, its named clauses and their cells, in order. A note above
`## Authoritative` leaves it unchanged. Any change below it changes it.

It exits 0, 1 when a contract breaks a rule of the format, and 3 on a defect of its own.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

FORMAT = "pgc-ri2 contract 1"
NAME = re.compile(r"[a-z][a-z_]*\.[a-z][a-z0-9_]{0,39}")
FIELD = re.compile(r"[a-z][a-z0-9_]{0,39}")
PARENT_KINDS = {"purpose", "scope", "term", "actor", "workflow", "event", "transition", "privacy",
                "policy", "setting", "testing"}
CHILD_KINDS = {"input", "step", "rule", "branch", "end", "case", "testing"}
PROMPT = re.compile(r"\[[A-Z][^\]]*\](?!\()")
# an identity only a machine builds: a namespaced name, a kind code with its name, or a digest
MACHINE_NAME = re.compile(r"\b[a-z][a-z0-9_]*::\w+|\b[PDF][PBE][A-Z]{2}_[A-Z][A-Z0-9_]*|\b[0-9a-f]{64}\b")
PARENT_FILE = re.compile(r"CR_(\d+)_PARENT_([A-Z0-9_]+)\.md")


class ContractError(Exception):
    """A contract breaks a rule of the format."""


def unquote(cell: str) -> str:
    return cell[1:-1] if len(cell) > 1 and cell[0] == cell[-1] == "`" else cell


def read_one(path: Path, scope: str | None, kinds: set[str]) -> list[dict]:
    """The clauses of one contract, in order. `scope` qualifies a child's names with its workflow."""
    if not path.is_file():
        raise ContractError(f"no contract at {path}")
    lines = path.read_text().splitlines()
    marks = [i for i, l in enumerate(lines) if l == "## Authoritative"]
    if len(marks) != 1:
        raise ContractError(f"{path.name}: has {len(marks)} `## Authoritative` lines, not one")
    for i, l in enumerate(lines[:marks[0]]):
        if l and not (l.startswith("# ") and i == 0) and l != "## Non-authoritative" and not l.startswith(">"):
            raise ContractError(f"{path.name}:{i + 1}: above `## Authoritative` stand only the title, "
                                f"`## Non-authoritative` and quoted notes")
    clauses, seen, heading, columns = [], set(), "", None
    i = marks[0] + 1

    def add(name: str, where: int, text: str, cells: dict | None):
        short = name
        if PROMPT.search(text):
            raise ContractError(f"{path.name}:{where}: an unfilled prompt: {PROMPT.search(text).group(0)}")
        if MACHINE_NAME.search(text):
            raise ContractError(f"{path.name}:{where}: `{MACHINE_NAME.search(text).group(0)}` is an identity a machine builds, "
                                f"and a contract says it in business words")
        full = f"{scope}/{short}" if scope else short
        if full in seen:
            raise ContractError(f"{path.name}:{where}: the name `{short}` appears twice")
        seen.add(full)
        clauses.append({"name": full, "heading": heading, "text": text, "cells": cells,
                        "file": path.name, "line": where})

    def check_name(name: str, where: int) -> str:
        if not NAME.fullmatch(name):
            raise ContractError(f"{path.name}:{where}: `{name}` is not a name such as `rule.positive_start`")
        if name.split(".")[0] not in kinds:
            raise ContractError(f"{path.name}:{where}: `{name}` is of a kind this contract does not hold: "
                                f"{', '.join(sorted(kinds))}")
        return name

    while i < len(lines):
        line, where = lines[i], i + 1
        i += 1
        if not line.strip():
            columns = None
            continue
        if line.startswith("### "):
            heading, columns = line[4:].strip(), None
            continue
        m = re.match(r"^\d+\. `([^`]+)` · (.+)$", line)
        if m:
            parts = [m.group(2)]
            while i < len(lines) and lines[i].startswith("   ") and lines[i].strip():
                parts.append(lines[i].strip())
                i += 1
            add(check_name(m.group(1), where), where, " ".join(parts), None)
            continue
        if re.match(r"^\d+\. ", line):
            raise ContractError(f"{path.name}:{where}: a numbered paragraph starts with its name, as ``1. `policy.retries` · …``")
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if columns is None:
                if i >= len(lines) or not lines[i].startswith("| ---"):
                    raise ContractError(f"{path.name}:{where}: a table starts with its header row and a `| --- |` line")
                if len(set(cells)) != len(cells) or not all(cells):
                    raise ContractError(f"{path.name}:{where}: a table's column names are unique and filled")
                if cells[0] != "Name" and "Field" not in cells:
                    raise ContractError(f"{path.name}:{where}: a table's first column is `Name`, or it is keyed by a `Field` column")
                columns = cells
                i += 1
                continue
            if len(cells) != len(columns):
                raise ContractError(f"{path.name}:{where}: a row of {len(cells)} cells, in a table of {len(columns)} columns")
            row = dict(zip(columns, cells))
            if columns[0] == "Name":
                name = check_name(unquote(row["Name"]), where)
            else:
                field = unquote(row["Field"])
                if not FIELD.fullmatch(field):
                    raise ContractError(f"{path.name}:{where}: the field `{field}` is not a key such as `first_name`")
                record = unquote(row.get("Record or log", ""))
                if record and not (NAME.fullmatch(record) and record.startswith("record.")):
                    raise ContractError(f"{path.name}:{where}: `{record}` is not a record's name such as `record.contact`")
                name = f"{record}.{field}" if record else field
            add(name, where, " · ".join(f"{k} = {v}" for k, v in row.items()), row)
            continue
        raise ContractError(f"{path.name}:{where}: below `## Authoritative` stand only headings, numbered paragraphs and tables")
    return clauses


def canonical(path: Path, clauses: list[dict]) -> dict:
    """What binds in one contract: its identity, and each clause's heading, name and content."""
    return {"format": FORMAT, "contract": path.stem,
            "clauses": [[c["heading"], c["name"], c["cells"] if c["cells"] is not None else c["text"]] for c in clauses]}


def digest(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
                          .encode("utf-8")).hexdigest()


def parts_of(parent: Path) -> tuple[int, str]:
    """The change's number and its domain, from the parent's file name and folder."""
    m = PARENT_FILE.fullmatch(parent.name)
    if not m:
        raise ContractError(f"{parent.name} is not a parent contract, CR_<n>_PARENT_<DOMAIN>.md")
    if parent.parent.name != f"cr_{m.group(1)}":
        raise ContractError(f"{parent.name} sits in {parent.parent.name}/, not in cr_{m.group(1)}/")
    if parent.parent.parent.name != "change_requests" or parent.parent.parent.parent.name != "dossier":
        raise ContractError(f"{parent.name} sits outside a domain's dossier/change_requests/")
    return int(m.group(1)), m.group(2)


def workflows_of(clauses: list[dict]) -> list[str]:
    return [c["name"].split(".", 1)[1] for c in clauses if c["name"].startswith("workflow.")]


def read(parent: Path) -> dict:
    """The whole change: every clause of the parent and its children, by name, in order, and each
    contract's canonical form. Each workflow the parent names in a later change needs no child, and
    in CR_0 each one does. A child whose workflow the parent does not name is refused."""
    n, domain = parts_of(parent)
    own = read_one(parent, None, PARENT_KINDS)
    contracts = [canonical(parent, own)]
    clauses = list(own)
    for wf in workflows_of(own):
        child = parent.parent / f"CR_{n}_{wf.upper()}.md"
        if not child.is_file():
            if n == 0:
                raise ContractError(f"{parent.name} names workflow.{wf}, and there is no child {child.name}")
            continue
        theirs = read_one(child, wf, CHILD_KINDS)
        contracts.append(canonical(child, theirs))
        clauses += theirs
    # a contract the parent does not name would bind nothing, and nobody would see it
    named = {parent.name, *(f"CR_{n}_{wf.upper()}.md" for wf in workflows_of(own))}
    alone = sorted(f.name for f in parent.parent.glob(f"CR_{n}_*.md") if f.name not in named)
    if alone:
        raise ContractError(f"{parent.name} names no workflow of {', '.join(alone)}: add its row to the workflow table, or take the contract away")
    return {"cr": n, "domain": domain, "clauses": {c["name"]: c for c in clauses}, "contracts": contracts,
            "translation": parent.parent / f"CR_{n}_TRANSLATION_{domain}.yaml"}


def review(parent: Path) -> str:
    """The owner review: each workflow's refusals in the order they are checked, its ends and its
    cases, by name. The owner reads what the machine will hold, before approving it."""
    c = read(parent)
    out = [f"# Review · `{c['domain'].lower()}` · CR_{c['cr']}", ""]
    for wf in workflows_of([v for v in c["clauses"].values() if "/" not in v["name"]]):
        mine = [v for k, v in c["clauses"].items() if k.startswith(wf + "/")]
        if not mine:
            continue
        out += [f"## workflow.{wf}", ""]
        for kind, title in (("rule", "Refusals, in the order they are checked"), ("end", "Ends"), ("case", "Cases")):
            rows = [v for v in mine if v["name"].split("/", 1)[1].startswith(kind + ".")]
            if rows:
                out += [f"**{title}**", ""]
                out += [f"{i}. `{v['name'].split('/', 1)[1]}` · {v['text']}" for i, v in enumerate(rows, 1)]
                out.append("")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    if len(argv) not in (2, 3) or (len(argv) == 3 and argv[2] != "--review"):
        print(__doc__.split("\n\n")[1])
        return 2
    try:
        parent = Path(argv[1]).resolve()
        if len(argv) == 3:
            print(review(parent))
            return 0
        c = read(parent)
        for name, v in c["clauses"].items():
            print(f"{name}  ({v['file']}:{v['line']})")
        print(f"{len(c['clauses'])} clauses in {len(c['contracts'])} contracts, digest {digest(c['contracts'])}")
        return 0
    except ContractError as e:
        print(f"refused: {e}")
        return 1
    except Exception as e:  # noqa: BLE001 — a crash is the tool's defect, never the contract's
        print(f"refused: contract.py stopped on a defect of its own: {type(e).__name__}: {e}")
        return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv))
