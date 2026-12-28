"""Draw the meta-model of PGC from a sealed genesis: each kind as a class, each reference between
kinds as an association, and each law as a constraint.

    python3 -I tools/lanes/draw_meta_model.py <inspect> <genesis snapshot> <out.md>

The tool reads the sealed kind vocabulary and kind definitions through the inspector, and nothing
else (`tools/lib/baseline.py`). A kind is a class. A field of its declaration is an attribute,
written `name: holds`, with `?` when optional and `[*]` when it holds a list. A field that holds a
reference, at any depth, is an association to each kind its `to_kind` names. A condition of the
definition is a constraint, named by the law its message cites, such as `K10`. The view groups the
classes by lane, one Mermaid class diagram each, and lists each class's laws below it. Nobody draws
or edits the view, so it cannot drift from the definitions. Uses only the Python standard library.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / "lib")]
import definitions  # noqa: E402
from baseline import BY_KIND, Baseline  # noqa: E402

LANES = [("platform_policy", "Platform policy"), ("platform_behavior", "Platform behavior"), ("platform_binding", "Platform binding"),
         ("domain_policy", "Domain policy"), ("domain_behavior", "Domain behavior"), ("domain_binding", "Domain binding"),
         ("federation_policy", "Federation policy")]
LAW = re.compile(r'"([A-Z]{1,2}[0-9]+[a-z]?): ')


def name(kind: str) -> str:
    """A kind as a Mermaid class name."""
    return "".join(part.capitalize() for part in kind.split("_"))


def attribute(field: str, d: dict) -> str:
    holds = d.get("holds", "")
    if holds == "list":
        holds = f"{d.get('of', '')}[*]"
    return f"{field}{'' if d.get('required') else '?'}: {holds}"


def references(fields: dict, path: str = "") -> list[tuple[str, str, bool]]:
    """Each field, at any depth, that references other kinds: its path, each kind, and whether it holds a list."""
    out = []
    for f, d in (fields or {}).items():
        if not isinstance(d, dict):
            continue
        at = f"{path}.{f}" if path else f
        many = d.get("holds") == "list"
        if d.get("holds") == "reference" or (many and d.get("of") == "reference"):
            kinds = d.get("to_kind") or []
            for k in kinds if isinstance(kinds, list) else [kinds]:
                out.append((at, k, many))
        out += references(d.get("fields"), at)
        for option in d.get("options") or []:
            out += references(option.get("fields"), at)
    return out


def laws(conditions: list) -> list[str]:
    found = []
    for c in conditions or []:
        m = LAW.search(str(c.get("says", "")))
        label = m.group(1) if m else c.get("condition", "")
        if label not in found:
            found.append(label)
    return found


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__)
        return 2
    base = Baseline(Path(argv[1]), Path(argv[2]))
    vocab = base.declaration(base.only("kind_vocabulary"))["vocabulary"]
    # runs produce the kinds at level 0, and no lane holds one
    entries = {v["kind"]: v for v in vocab if v.get("level") != 0}
    lane_of = {k: definitions.lane(v) for k, v in entries.items()}
    code_of = {k: v["code"] for k, v in entries.items()}
    contracts = {}
    for identity in base.ask(BY_KIND, kind="kind_definition")["identities"]:
        d = base.declaration(identity)
        # one definition may define a concept on several roads, and each road holds its own fields
        for e in d["defines"]:
            if e["kind"] in entries:
                contracts[e["kind"]] = (identity, {**d, "fields": definitions.shaped(d.get("fields") or {}, entries[e["kind"]]["road"], {})})
    missing = sorted(set(lane_of) - set(contracts))
    if missing:
        print(f"refused: the vocabulary admits {', '.join(missing)}, and the genesis seals no definition for them")
        return 1

    out = [f"# The PGC meta-model\n\nDrawn from genesis `{base.identity}`: {len(contracts)} kinds, each a class with the fields "
           "its kind definition declares. An arrow is a reference from one kind to another, labelled by the field that holds it, "
           "`*` when the field holds a list. Each class lists its laws, the conditions its definition states. `?` marks an "
           "optional field, and `[*]` a list.\n"]
    for lane, title in LANES:
        kinds = sorted(k for k in contracts if lane_of.get(k) == lane)
        if not kinds:
            continue
        out.append(f"## {title}\n\n```mermaid\nclassDiagram")
        for k in kinds:
            _, d = contracts[k]
            out.append(f"  class {name(k)} {{\n    <<{code_of[k]}>>")
            for f, fd in sorted((d.get("fields") or {}).items(), key=lambda x: x[1].get("position", 0)):
                if f not in (d.get("trace_fields") or []):
                    out.append(f"    {attribute(f, fd)}")
            out.append("  }")
        for k in kinds:
            _, d = contracts[k]
            for at, target, many in references(d.get("fields")):
                if target in contracts and lane_of.get(target) == lane:
                    out.append(f"  {name(k)} --> {'\"*\" ' if many else ''}{name(target)} : {at}")
        out.append("```\n")
        cross = []
        for k in kinds:
            _, d = contracts[k]
            for at, target, many in references(d.get("fields")):
                if target in contracts and lane_of.get(target) != lane:
                    cross.append(f"| `{code_of[k]}` {k} | `{at}`{' (list)' if many else ''} | `{code_of[target]}` {target} |")
        if cross:
            out.append("References into other lanes:\n\n| From | Field | To |\n|---|---|---|\n" + "\n".join(cross) + "\n")
        out.append("| Kind | Laws |\n|---|---|")
        for k in kinds:
            identity, d = contracts[k]
            found = laws(d.get("conditions"))
            out.append(f"| `{code_of[k]}` {k} | {', '.join(found) if found else '—'} |")
        out.append("")
    Path(argv[3]).parent.mkdir(parents=True, exist_ok=True)
    Path(argv[3]).write_text("\n".join(out))
    print(f"wrote the meta-model of {len(contracts)} kinds to {argv[3]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
