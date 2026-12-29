"""Read kind definitions (`PPKD`) and the kind vocabulary (`PPKV`) the way construction reads them.

**A definition may serve one concept on several roads.** A field, or an option of an `either`, that
names `roads` belongs to those roads alone. `shaped` gives the fields one road's kind holds. An
`either` with one option left on a road is that option.

**A trust decision has one shape.** The definition of kind definitions declares it, and `shaped` puts
it in place of each `trust_decision`.

**A reference says how many sources may reach one target,** in `reached_by`. `references` lists each
reference field of a definition with its path, and `follow` gives the values a declaration holds there.
`miscounts` compares the counts with the artifacts of one composition, with what stands beside what
in the fragments of each artifact, and with the members each aggregate of the vocabulary declares.

Uses only the Python standard library.
"""
from __future__ import annotations

# The order in which a governed unit's parts seal. A proposal is judged on the relations whose source
# sits in its own track or an earlier one: a component gets its realization only in the binding part.
RANK = {"policy": 0, "behavior": 1, "binding": 2}
LIMITS = {"any": (0, None), "one": (1, 1), "exactly_one": (1, 1), "at_most_one": (0, 1), "one_or_more": (1, None), "two_or_more": (2, None)}


def lane(entry: dict) -> str:
    """A kind's road and track in one word, such as `domain_behavior`. A kind that runs produce has no
    track, and gives an empty word."""
    return f"{entry['road']}_{entry['track']}" if "road" in entry and "track" in entry else ""


def shape(d, road: str, trust: dict):
    """One definition as `road` holds it, or None when it belongs to other roads."""
    if not isinstance(d, dict):
        return d
    if "roads" in d and road not in d["roads"]:
        return None
    d = {k: v for k, v in d.items() if k != "roads"}
    for key in ("holds", "of"):
        if d.get(key) == "trust_decision":
            d = {**d, key: "mapping", "fields": trust}
    if isinstance(d.get("fields"), dict):
        d["fields"] = shaped(d["fields"], road, trust)
    if isinstance(d.get("options"), list):
        d["options"] = [o for o in (shape(x, road, trust) for x in d["options"]) if o is not None]
        if d.get("holds") == "either" and len(d["options"]) == 1:
            d = {**{k: v for k, v in d.items() if k not in ("holds", "options")}, **d["options"][0]}
    return d


def shaped(fields: dict, road: str, trust: dict) -> dict:
    """The fields one road's kind holds, each as that road holds it."""
    out = {}
    for k, d in fields.items():
        s = shape(d, road, trust)
        if s is not None:
            out[k] = s
    return out


def language_of(vocab: dict, declaration_of) -> dict:
    """The declaration of the definition that defines kind definitions: the field language, the
    categories, what each track admits and the shape of a trust decision. Empty when it is missing."""
    named = next((e["definition"] for e in vocab.get("registry", []) if e["kind"] == "kind_definition"), None)
    return (declaration_of(named) if named else None) or {}


def references(fields: dict, path: str = "") -> list:
    """Each reference field in a definition's fields, as (path, definition). A list adds nothing to the
    path, so `steps.contract` names the contract of each step."""
    out = []
    for k, d in fields.items():
        out += _refs(d, f"{path}.{k}" if path else k)
    return out


def _refs(d, path: str) -> list:
    if not isinstance(d, dict):
        return []
    held = d.get("of") if d.get("holds") == "list" else d.get("holds")
    if held == "reference":
        return [(path, d)]
    if held == "mapping" and isinstance(d.get("fields"), dict):
        return references(d["fields"], path)
    if held == "either":
        return [r for o in d.get("options") or [] for r in _refs(o, path)]
    return []


def follow(value, path: str) -> list:
    """Every text a declaration holds at `path`, through every list on the way."""
    if isinstance(value, list):
        return [x for v in value for x in follow(v, path)]
    if not path:
        return [value] if isinstance(value, str) else []
    head, _, rest = path.partition(".")
    return follow(value[head], rest) if isinstance(value, dict) and head in value else []


def _wrong(n: int, limit: str) -> bool:
    low, high = LIMITS[limit]
    return n < low or (high is not None and n > high)


def _words(limit: str) -> str:
    return limit.replace("_", " ")


def miscounts(admitted: dict, vocab: dict, judged: int = 2) -> list:
    """Each artifact that the wrong number of others reach, each whose fragments stand in the wrong number,
    and each aggregate with the wrong number of members, as (identity, detail). `judged` is the rank of the
    last track in the composition."""
    entries = {e["kind"]: e for e in vocab["vocabulary"]}
    defined = {e["kind"]: e["definition"] for e in vocab["registry"]}
    of_kind: dict[str, list] = {}
    for i in sorted(admitted):
        of_kind.setdefault(admitted[i]["envelope"]["kind"], []).append(i)
    out = []
    for kind in sorted(entries):
        if RANK.get(entries[kind].get("track"), 9) > judged or defined.get(kind) not in admitted:
            continue
        for path, d in references(shaped(admitted[defined[kind]]["declaration"].get("fields") or {}, entries[kind].get("road", ""), {})):
            limit = d.get("reached_by", "any")
            if limit == "any":
                continue
            sources: dict[str, list] = {}
            for s in of_kind.get(kind, []):
                for t in dict.fromkeys(follow(admitted[s].get("declaration"), path)):
                    sources.setdefault(t, []).append(s)
            want = d.get("to_kind", [])
            for t in sorted(i for k in (want if isinstance(want, list) else [want]) for i in of_kind.get(k, [])):
                got = sources.get(t, [])
                if _wrong(len(got), limit):
                    names = f": {', '.join(got)}" if got else ""
                    out.append((t, f"{len(got)} {kind} artifacts name it in {path}, and the kind definition asks for {_words(limit)}{names}"))
        table = {f["fragment"]: f for f in admitted[defined[kind]]["declaration"].get("fragments") or []}
        for f in table.values():
            if f.get("for_each") not in table:
                continue
            code, beside = f["fragment"], f["for_each"]
            for i in of_kind.get(kind, []):
                mine, theirs = (follow(admitted[i].get("declaration"), f"{c}.{table[c].get('named_by', '')}") for c in (code, beside))
                alone = [f"{code}/{n} and no {beside}/{n}" for n in mine if n not in theirs]
                alone += [f"{beside}/{n} and no {code}/{n}" for n in theirs if n not in mine and f["count"] == "exactly_one"]
                if alone:
                    out.append((i, f"it holds {', '.join(alone)}, and the kind definition asks for {_words(f['count'])} {code} for each {beside}"))
    for a in vocab.get("aggregates") or []:
        if entries.get(a["root"], {}).get("track") is None:
            continue
        for root in of_kind.get(a["root"], []):
            unit = root.split("::")[0] + "::"
            for m in a["members"]:
                if "through" in m or RANK.get(entries.get(m["kind"], {}).get("track"), 9) > judged:
                    continue
                n = sum(i.startswith(unit) for i in of_kind.get(m["kind"], []))
                if _wrong(n, m["count"]):
                    out.append((root, f"its {_words(a['aggregate'])} holds {n} {m['kind']} artifacts, and the vocabulary asks for {_words(m['count'])}"))
    return out


def loose_members(vocab: dict, definition_of) -> list:
    """Each member of an aggregate that no relation carries as the vocabulary says: `through` names a
    field that is missing, or a reference whose own count differs. Each comes as one detail."""
    kinds = {e["kind"] for e in vocab["vocabulary"]}
    out = []
    for a in vocab.get("aggregates") or []:
        for m in a["members"]:
            through = m.get("through")
            if a["root"] not in kinds or m["kind"] not in kinds:
                out.append(f"{a['aggregate']} names {a['root']} and {m['kind']}, and the vocabulary lists only one of them or neither")
                continue
            if through is None:
                continue
            holder, _, path = through.partition(".")
            fields = (definition_of(holder) or {}).get("fields") or {}
            found = dict(references(fields)).get(path)
            if found is None:
                if not holds_field(fields, path):
                    out.append(f"{a['aggregate']} reaches {m['kind']} through {through}, which no kind definition declares")
                continue
            # a relation that joins the member and the root says the count itself: the root takes one
            # target or several, or `reached_by` counts the members that name one root. A field inside a
            # list, or inside a field that may be missing, occurs any number of times
            to = found["to_kind"] if isinstance(found.get("to_kind"), list) else [found.get("to_kind")]
            if holder == a["root"] and m["kind"] in to:
                once = found.get("required") or (found.get("holds") == "list" and found.get("reached_by") == "exactly_one")
                says = "one" if once and _always(fields, path) else "any"
            elif holder == m["kind"] and a["root"] in to:
                says = {"exactly_one": "one"}.get(found.get("reached_by"), found.get("reached_by"))
            else:
                continue
            if says != m["count"]:
                out.append(f"{a['aggregate']} says {_words(m['count'])} {m['kind']} through {through}, and the kind definition says {_words(str(says))}")
    return out


def _always(fields: dict, path: str) -> bool:
    """Whether each field on the way to `path` is there once: a required mapping, and no list."""
    head, dot, rest = path.partition(".")
    if not dot:
        return True
    d = fields.get(head)
    return isinstance(d, dict) and d.get("holds") == "mapping" and bool(d.get("required")) and _always(d.get("fields") or {}, rest)


def holds_field(fields: dict, path: str) -> bool:
    """Whether a definition declares a field at `path`, a reference or not."""
    head, _, rest = path.partition(".")
    d = fields.get(head)
    if not isinstance(d, dict):
        return False
    if not rest:
        return True
    subs = [d] + [o for o in d.get("options") or [] if isinstance(o, dict)]
    return any(isinstance(s.get("fields"), dict) and holds_field(s["fields"], rest) for s in subs)
