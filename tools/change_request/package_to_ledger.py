"""Project a change's contract and translation into RI-2's domain ledger and decision log (`doc/CHANGE_REQUESTS.md`).

    python3 -I package_to_ledger.py <parent contract> <RI-2 transformation> [<out>] [--baseline <identity>]
    python3 -I package_to_ledger.py <parent contract> <RI-2 transformation> --digest
    python3 -I package_to_ledger.py <parent contract> <RI-2 transformation> --approve <owner>

<parent contract> is `<domain>/dossier/change_requests/cr_<n>/CR_<n>_PARENT_<DOMAIN>.md`. Beside it sit
the change's child contracts and its translation, `CR_<n>_TRANSLATION_<DOMAIN>.yaml`, as `contract.py`
reads them. The translation holds the package: each element is keyed by its permanent name, such
as `register_contact/rule.valid_names`, and names in `from` the clauses it rests on. The element's
kind, the part of its name before the dot, says which questions it may feed. <RI-2 transformation>
is RI-2's `pgc-ri2-transformation` folder: the tool reads its domain ledger template and uses its
ledger reader, so the package's YAML is read exactly as RI-2 reads it. The tool writes
`CR_<n>_FULL_DOMAIN_LEDGER_<DOMAIN>.md` and `DOMAIN_DECISIONS_<DOMAIN>.md` into the domain's
`dossier/` and, for a domain that keeps records, `CASE_REQUESTS_<DOMAIN>.md`, the run cases restated
as requests, into its `verification/`. Given <out>, it writes all three there instead.

The tool refuses a translation that leaves a binding clause untranslated, an element that rests on
a clause no contract holds, and a domain name that disagrees with `profile.domain`.

A later change holds only what it changes. The tool composes the full package from `CR_0` to
`CR_<n>`, in order, by name. An element with a new name adds it, with `since: CR_<n>`. An element
with an earlier name replaces that element's whole value and keeps its `since`. An element with an
earlier name and the value `removed` takes that element out. The tool qualifies each clause a
later change's element rests on with its change, such as `CR_1:register_contact/rule.valid_names`.
For `CR_<n>`, `n` above 0, it also:
- checks that the committed `CR_<n-1>_FULL_…` answers what `CR_0` to `CR_<n-1>` compose to;
- writes `CR_<n>_DIFF_<DOMAIN>.md`, each question whose answer changed, on that ledger and on the
  snapshot `--baseline` names. Without `--baseline` it keeps the baseline of the committed diff;
- applies the diff with RI-2's own `diff_to_ledger` rule, and refuses unless the result equals the
  projection byte for byte;
- keeps the decision log as it stood at `CR_<n-1>`, and adds one entry for each item of each
  changed question, with `cr: <n>`.

The projection is a pure function of the package and the template:
- each element that `feeds` a question gives one item of its answer, in the translation's order
  within its kind;
- a record's `record` and `lifecycle` elements merge into one C-1 item;
- a workflow card gives O-1, and its `authorization`, `public` and `interface` give B-5, B-6 and P-3;
- every key that a question does not ask stays in the package;
- a question no element feeds is answered `[]`, and X-1 to X-3 always are.

The restated run cases follow O-5's order. Each names its caller by the actor's `sample_name`, takes
its earlier requests from the cases its `after` names, and, when it ends in the operation's one
success outcome, lists the changes of the workflow card's `affects`. A request value
`@<workflow>/case.<name>` names the identifier that case's request created.

Every answer is written back and read again, and must come out equal. The decision log gets one
entry for each item RI-2 confirms, with the origin that the element's label maps to. A list answer
gets one more entry for the list as a whole, since RI-2 cites some lists whole; an empty list gets
only that one.

`--digest` prints the approval digest: what binds in every contract from `CR_0` to `CR_<n>`, and the
package they compose to. A note above `## Authoritative` leaves it unchanged. `--approve` records
the owner's approval of that digest in the dossier's manifest: who approved it, and the digest. The
approval stays outside the contracts, so approving never changes the bytes it covers. The build
checks each change's approval against the digest its contracts give now.

It exits 0 when it writes both files, 1 when the change breaks a rule of the format, and 3 on a
defect of its own.
"""
from __future__ import annotations

import contextlib
import functools
import hashlib
import importlib.util
import io
import json
import re
import sys
import tempfile
from pathlib import Path

ORIGIN = {
    "decision": "designer_supplied",
    "accepted default": "designer_confirmed_translation",
    "popular choice": "designer_confirmed_translation",
    "platform constraint": "pgc_constraint",
}
NAME = re.compile(r"(?:([a-z][a-z0-9_]*)/)?([a-z_]+)\.[a-z][a-z0-9_]{0,39}")
PREFIX = {  # an element's kind, the part of its name before the dot, and `doc/CHANGE_REQUESTS.md`'s kind
    "profile": "DN", "actor": "AC", "term": "TM", "subdomain": "SD", "record": "RC", "link": "LK",
    "lifecycle": "LC", "event": "EV", "listener": "LS", "deadline": "DL", "workflow": "WF",
    "computation": "CP", "effect": "EF", "outside_service": "OS", "service": "SV", "request": "RQ",
    "rule": "RU", "table": "VL", "case": "RN", "binding": "BD", "separation": "SP",
    "disclosure": "DS",
}
ELEMENT_KEYS = ("kind", "title", "from", "feeds", "label", "since", "value")
C1_FIELD_KEYS = ("type", "of", "role", "required", "unique_within", "refuses_with", "numbered_within", "normalize", "held_in", "names_principal", "protected", "awaits_proof")


class FormatError(Exception):
    """The package breaks a rule of `doc/CHANGE_REQUESTS.md`."""


@functools.cache
def case_records():
    """The model of the records that run cases leave, beside this tool in `tools/lib/`."""
    path = Path(__file__).resolve().parent.parent / "lib" / "case_records.py"
    spec = importlib.util.spec_from_file_location("ri2_case_records", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_ledger_module(transformation: Path):
    path = transformation / "tools" / "lib" / "ledger.py"
    spec = importlib.util.spec_from_file_location("ri2_ledger", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def manifest_module():
    """The dossier manifest's reader and writer, beside this tool in `tools/lib/` (D62)."""
    path = Path(__file__).resolve().parent.parent / "lib" / "manifest.py"
    spec = importlib.util.spec_from_file_location("ri2_manifest", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ---------- reading the package ----------

def contract_module():
    """The contract reader, beside this tool."""
    path = Path(__file__).resolve().parent / "contract.py"
    spec = importlib.util.spec_from_file_location("ri2_contract", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def translation_module():
    """The transformation's own `translation_to_package.py`, which reads a short translation as the full package."""
    spec = importlib.util.spec_from_file_location("translation_to_package", Path(__file__).with_name("translation_to_package.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_change(parent: Path) -> dict:
    """The change's contracts, as `contract.py` reads them. A contract error is a format error."""
    c = contract_module()
    try:
        return c.read(parent)
    except c.ContractError as e:
        raise FormatError(str(e)) from None


def change_of(parent: Path) -> int:
    """The number of the change whose parent contract is `parent`."""
    c = contract_module()
    try:
        return c.parts_of(parent)[0]
    except c.ContractError as e:
        raise FormatError(str(e)) from None


def placed(parent: Path) -> tuple[Path, Path]:
    """Where the change's projection goes: the domain's `dossier/` and `verification/`."""
    dossier = parent.parent.parent.parent
    return dossier, dossier.parent / "verification"


def earlier_short(parent: Path, ledger) -> tuple[list[dict], list[tuple]]:
    """The package of the changes before `parent`'s, and their short translations, each with its
    clauses and the values of the package it stood on."""
    n, short, earlier = change_of(parent), translation_module(), []
    for k, f in enumerate(parents(parent, n - 1)):
        change = read_change(f)
        doc = ledger.read_yaml(change["translation"].read_text())
        if short.is_short(doc):
            stood = {b["id"]: b["value"] for b in compose(parent, ledger, k - 1)} if k else {}
            earlier.append((doc, change["clauses"], stood))
    return (compose(parent, ledger, n - 1) if n else []), earlier


def in_full(parent: Path, change: dict, doc: dict, ledger) -> dict:
    """The elements of a short translation in full, as `translation_to_package.py` reads them."""
    short = translation_module()
    package, earlier = earlier_short(parent, ledger)
    since = {b["id"]: b["since"] for b in package}
    try:
        elements = short.expand(doc, change["clauses"], {b["id"]: b["value"] for b in package}, earlier)
    except short.ShortError as e:
        raise FormatError(f"{change['translation'].name}: {e}") from None
    return {name: {"kind": short.kind_of(name), "title": e["title"], "from": e["from"], "feeds": e["feeds"], "label": e["label"],
                   "since": f"CR_{since.get(name, change['cr'])}", "value": e["value"]} for name, e in elements.items()}


def full_text(parent: Path, ledger) -> str:
    """The change's translation in full, as `translation_to_package.py full` prints it."""
    change = read_change(parent)
    doc = ledger.read_yaml(change["translation"].read_text())
    if translation_module().is_short(doc):
        doc = in_full(parent, change, doc, ledger)
    return yaml_text(doc, ledger) + "\n"


def reach_of(parent: Path, ledger) -> dict:
    """Each earlier element that a shared entry of this change alters, with the entries that do."""
    short = translation_module()
    doc = ledger.read_yaml(read_change(parent)["translation"].read_text())
    try:
        return short.reached(doc, earlier_short(parent, ledger)[1]) if short.is_short(doc) else {}
    except short.ShortError as e:
        raise FormatError(str(e)) from None


def read_blocks(parent: Path, ledger) -> list[dict]:
    """The change's own elements, from its translation. In full, each is `<name>: {kind, title, from,
    feeds, label, since, value}`, and `from` names the clauses it rests on. A translation in the short
    form (`translation_to_package.py`) gives the same elements. Every binding clause of the change feeds at least
    one element."""
    change = read_change(parent)
    path = change["translation"]
    if not path.is_file():
        raise FormatError(f"no translation at {path.name}, beside {parent.name}")
    try:
        elements = ledger.read_yaml(path.read_text())
    except ValueError as e:
        raise FormatError(f"{path.name} does not parse: {e}") from e
    if not isinstance(elements, dict):
        raise FormatError(f"{path.name} is not a mapping of elements")
    if translation_module().is_short(elements):
        elements = in_full(parent, change, elements, ledger)
    blocks, used = [], set()
    for num, (name, e) in enumerate(elements.items()):
        m = NAME.fullmatch(str(name))
        if not m or m.group(2) not in PREFIX:
            raise FormatError(f"`{name}` is not an element name such as `record.contact` or "
                              f"`register_contact/rule.valid_names`, of a kind `doc/CHANGE_REQUESTS.md` knows")
        if not isinstance(e, dict) or tuple(e) != ELEMENT_KEYS:
            raise FormatError(f"{name} gives {', '.join(e) if isinstance(e, dict) else e}, "
                              f"not {', '.join(ELEMENT_KEYS)}, in that order")
        if e["label"] not in ORIGIN:
            raise FormatError(f"{name} has label {e['label']!r}, which is not one of {', '.join(ORIGIN)}")
        since = re.fullmatch(r"CR_(\d+)", str(e["since"]))
        lines = [str(x) for x in e["from"]] if isinstance(e["from"], list) else []
        if not since or not lines:
            raise FormatError(f"{name}: `since` is CR_<n>, and `from` lists the clauses it rests on")
        for x in lines:
            if x not in change["clauses"]:
                raise FormatError(f"{name}: from `{x}`, which no contract of CR_{change['cr']} holds")
        used |= set(lines)
        blocks.append({
            "id": name, "prefix": PREFIX[m.group(2)], "num": num, "kind": e["kind"],
            "title": str(e["title"]), "feeds": [str(q) for q in e["feeds"] or []],
            "from": ", ".join(lines), "lines": lines, "label": e["label"],
            "since": int(since.group(1)), "value": e["value"], "file": path.name,
        })
    untranslated = [k for k in change["clauses"] if k not in used]
    if untranslated:
        raise FormatError(f"{len(untranslated)} binding clauses feed no element: {', '.join(untranslated)}")
    blocks.sort(key=lambda b: (b["prefix"], b["num"]))
    wrong = [f"{b['id']}: {w}" for b in blocks for w in shape_problems(b)]
    if wrong:
        raise FormatError("an element's answer has the wrong shape: " + "; ".join(wrong))
    if change["cr"] == 0 or any(b["id"] == "profile.domain" for b in blocks):
        declared = next((str(b["value"].get("name", "")) for b in blocks
                         if b["id"] == "profile.domain" and isinstance(b["value"], dict)), "")
        if change["domain"] != declared.upper():
            raise FormatError(f"{parent.name} names the domain {change['domain']}, and profile.domain declares {declared or 'none'}")
    return blocks


def request_of(home: Path, k: int, n: int) -> str:
    """The parent contract of CR_<k>, as the dossier's manifest lists it."""
    m = manifest_module()
    try:
        r = m.change(home, k).get("request")
    except m.ManifestError as e:
        raise FormatError(f"CR_{n} builds on CR_{k}: {e}") from None
    if not r:
        raise FormatError(f"CR_{n} builds on CR_{k}, and the manifest lists no contract for it")
    return r


def parents(parent: Path, upto: int) -> list[Path]:
    """The parent contracts of CR_0 to CR_<upto>, each as the dossier's manifest lists it."""
    n, home = change_of(parent), placed(parent)[0]
    out = []
    for k in range(upto + 1):
        f = parent if k == n else home / request_of(home, k, n)
        if not f.is_file():
            raise FormatError(f"CR_{n} builds on CR_{k}, and there is none at {f}")
        out.append(f)
    return out


def compose(parent: Path, ledger, upto: int | None = None) -> list[dict]:
    """The full package at `CR_<upto>`, `CR_<n>` unless given: the elements of `CR_0` to that change,
    in order, by name. A later change's element with a new name adds it, with `since` naming that
    change. One with an earlier name replaces that element's whole value and keeps its `since`, and
    one whose value is `removed` takes that element out. Each clause a later change's element rests
    on is qualified with its change, so `CR_0`'s package stays as it was. A replaced element keeps its
    place, and a new one follows every element of the changes before it, so a later change moves no
    answer it leaves alone."""
    upto = change_of(parent) if upto is None else upto
    held: dict[str, dict] = {}
    for k, f in enumerate(parents(parent, upto)):
        for b in read_blocks(f, ledger):
            if k:
                if b["id"] in held and b["since"] != held[b["id"]]["since"]:
                    raise FormatError(f"CR_{k}: {b['id']} replaces the element CR_{held[b['id']]['since']} added, "
                                      f"so it keeps `since: CR_{held[b['id']]['since']}`")
                if b["id"] not in held and b["since"] != k:
                    raise FormatError(f"CR_{k}: {b['id']} is new in CR_{k}, so it gives `since: CR_{k}`")
                b["num"] = held[b["id"]]["num"] if b["id"] in held else (k, b["num"])
                b["lines"] = [f"CR_{k}:{x}" for x in b["lines"]]
                b["from"] = ", ".join(b["lines"])
                if b["value"] == "removed":
                    if b["id"] not in held:
                        raise FormatError(f"CR_{k}: {b['id']} removes an element no earlier change holds")
                    del held[b["id"]]
                    continue
            elif b["value"] == "removed":
                raise FormatError(f"CR_0: {b['id']} removes an element, and CR_0 has nothing to remove")
            else:
                b["num"] = (0, b["num"])
            held[b["id"]] = b
    return sorted(held.values(), key=lambda b: (b["prefix"], b["num"]))


def package_digest(blocks: list[dict]) -> str:
    """The package's digest: each element's name, feeds, clauses, label, origin and value."""
    data = [[b["id"], b["feeds"], b["from"], b["label"], b["since"], b["value"]] for b in blocks]
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()


def approval_digest(parent: Path, ledger) -> str:
    """What the owner approves: what binds in every contract of `CR_0` to `CR_<n>`, and the package
    they compose to. A note above `## Authoritative` leaves it unchanged."""
    contracts = [read_change(f)["contracts"] for f in parents(parent, change_of(parent))]
    data = {"contracts": contracts, "package": package_digest(compose(parent, ledger))}
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()


def shape_problems(b: dict) -> list[str]:
    """The shapes the tools read (D-39, fix b): a block of the wrong shape is refused by name, never
    a crash. CR_SCHEMA.md §2 shows each shape."""
    v, p, out = b["value"], b["prefix"], []

    def text(x):
        return isinstance(x, str) and x != ""

    def mapping(key, value):
        if key in value and not isinstance(value[key], dict):
            out.append(f"`{key}` is a mapping")

    if p == "RN" and isinstance(v, dict):
        for key in ("request", "shows"):
            mapping(key, v)
        if "given" in v and not isinstance(v["given"], (str, dict)):
            out.append("`given` is text or a mapping")
        for key in ("when", "then"):
            if key in v and not text(v[key]):
                out.append(f"`{key}` is text")
    if p in ("RC", "LC") and isinstance(v, dict) and "lifecycle" in v:
        life = v["lifecycle"]
        if not isinstance(life, dict):
            out.append("`lifecycle` is a mapping")
        else:
            for key in ("states", "initial", "final"):
                if key in life and not (isinstance(life[key], list) and all(text(x) for x in life[key])):
                    out.append(f"`lifecycle.{key}` is a list of stage names")
            trans = life.get("transitions")
            if not (isinstance(trans, list) and trans):
                out.append("`lifecycle.transitions` lists at least one transition; a creation transition leaves `from` out")
            else:
                for t in trans:
                    if not (isinstance(t, dict) and text(t.get("to")) and text(t.get("by"))
                            and ("from" not in t or text(t["from"]))):
                        out.append("each transition gives `to` and `by`, and `from` only as a stage name; a creation transition leaves `from` out")
                        break
    if p == "WF" and isinstance(v, dict):
        if not (isinstance(v.get("outcomes"), list) and all(text(x) for x in v["outcomes"])):
            out.append("`outcomes` is a list of outcome names")
        for key in ("inputs", "affects", "refuses", "statuses"):
            mapping(key, v)
        if isinstance(v.get("inputs"), dict) and not all(isinstance(x, dict) for x in v["inputs"].values()):
            out.append("each of `inputs` is a mapping, with `type` and `required`")
    if p == "LK" and isinstance(v, dict):
        for key in ("link", "from", "to", "cardinality"):
            if not text(v.get(key)):
                out.append(f"`{key}` is text")
    return out


# ---------- projecting ----------

def keep(d: dict, allowed) -> dict:
    return {k: v for k, v in d.items() if k in allowed}


def project(blocks: list[dict], template: dict) -> tuple[dict, dict]:
    """The answer to each template question, and the blocks behind each answer item."""
    items: dict[str, list] = {q: [] for q in template}
    sources: dict[str, list] = {q: [] for q in template}

    def add(q, item, block):
        if q not in template:
            raise FormatError(f"{block['id']} feeds {q}, which the template does not ask")
        items[q].append(item)
        sources[q].append([block])

    states: dict[str, tuple[dict, list]] = {}
    workflows = []
    for b in blocks:
        v = b["value"]
        for q in b["feeds"]:
            allowed = template[q]["fields"]
            if q == "C-1":
                if not isinstance(v, dict) or "state" not in v:
                    raise FormatError(f"{b['id']} feeds C-1 and names no state")
                merged, srcs = states.setdefault(v["state"], ({}, []))
                for k, val in v.items():
                    if k in merged and merged[k] != val:
                        raise FormatError(f"{b['id']} gives {v['state']}'s {k} a second value")
                    merged[k] = val
                srcs.append(b)
            elif b["prefix"] == "WF" and q in ("B-5", "B-6", "P-3"):
                part = {"B-5": "authorization", "B-6": "public", "P-3": "interface"}[q]
                if part not in v:
                    raise FormatError(f"{b['id']} feeds {q} and has no `{part}`")
                head = {} if q == "P-3" else {"operation": v["operation"]}
                add(q, keep({**head, **v[part]}, allowed), b)
                if q == "P-3":
                    workflows.append((v["operation"], len(items[q]) - 1))
            elif isinstance(v, list):
                for one in v:
                    add(q, keep(one, allowed) if isinstance(one, dict) else one, b)
            elif isinstance(v, dict):
                add(q, keep(v, allowed), b)
            else:
                raise FormatError(f"{b['id']} feeds {q} with an answer that is neither a mapping nor a list")

    for state, (merged, srcs) in states.items():
        item = keep(merged, template["C-1"]["fields"])
        item["fields"] = {k: keep(f, C1_FIELD_KEYS) for k, f in merged.get("fields", {}).items()}
        items["C-1"].append(item)
        sources["C-1"].append(srcs)

    # P-3: every message a person sees, from the rules, the authorization, the separations and the
    # public sentences
    for operation, n in workflows:
        messages = []
        for item in items["O-2"]:
            if item.get("applies_to") == operation and item.get("refuses_with"):
                messages.append(item["refuses_with"])
        for item in items["B-5"]:
            if item.get("operation") == operation and item.get("refuses_with"):
                messages.append(item["refuses_with"])
        for item in items["B-9"]:
            if operation in (item.get("operations") or []) and item.get("refuses_with"):
                messages.append(item["refuses_with"])
        for item in items["B-6"]:
            if item.get("operation") == operation:
                messages.extend((item.get("says") or {}).values())
        items["P-3"][n]["messages"] = messages

    answers = {}
    for q, spec in template.items():
        if spec["mark"] in ("value", "one"):
            if len(items[q]) > 1:
                raise FormatError(f"{q} takes one answer, and {len(items[q])} blocks feed it")
            answers[q] = items[q][0] if items[q] else None
        else:
            answers[q] = items[q]
    return answers, sources


# ---------- the run cases, restated as requests (D-47, fix e) ----------

def word(s) -> str:
    """A name as the runtime reads it: `email fingerprint` is `email_fingerprint`."""
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


def quoted(v) -> str:
    """A request value as the reader gives it back: a yes or no value stays one, and any other is text."""
    return ("true" if v else "false") if isinstance(v, bool) else json.dumps(str(v), ensure_ascii=False)


def flow(d: dict) -> str:
    return "{" + ", ".join(f"{k}: {quoted(v if isinstance(v, bool) else ref(v))}" for k, v in d.items()) + "}"


REF = re.compile(r"@([a-z][a-z0-9_]*/case\.[a-z][a-z0-9_]*)")


def ref(v) -> str:
    """A request value as the case generator reads it: `@register_contact/case.wants_wallet`, the
    identifier that case's request created, becomes `@register_contact_case_wants_wallet`, the name
    its restated request keeps it under."""
    return REF.sub(lambda m: "@" + word(m.group(1)), str(v))


def refs(request: dict) -> set[str]:
    """The run cases whose created identifier a request names."""
    return {m for v in (request or {}).values() for m in REF.findall(str(v))}


def restated_cases(blocks: list[dict], answers: dict) -> list[dict]:
    """Each O-5 case as RI-2's case generator reads it: caller, earlier requests, request, changes."""
    callers, roles = {}, set()
    for b in blocks:
        if b["prefix"] == "AC":
            if "sample_name" not in b["value"]:
                raise FormatError(f"{b['id']} names no `sample_name`, the person who calls in run cases")
            callers[b["value"]["actor"]] = str(b["value"]["sample_name"])
            # a role's sample is the person who acts in it, and the run case acts as the role
            if b["value"].get("kind") == "role":
                roles.add(b["value"]["actor"])
    states = {st["state"]: st for st in answers.get("C-1") or []}
    ops = {o["operation"]: o for o in answers.get("O-1") or []}
    cases = [b for b in blocks if b["prefix"] == "RN" and "O-5" in b["feeds"]]
    by_id = {b["id"]: b for b in cases}

    def caller(v) -> str:
        c = v.get("caller")
        # a person may have signed in with another address than the actor's sample
        return str(v["signed_in_as"]) if v.get("signed_in_as") is not None else callers.get(c, "" if c is None else str(c))

    def acting(v) -> str:
        """`, acting_as: <role>` when the case's caller is a role, or nothing."""
        return f", acting_as: {quoted(v['caller'])}" if v.get("caller") in roles else ""

    def done(op: dict) -> str | None:
        acts = [o for o in op.get("outcomes") or [] if not str(o).startswith(("refused", "no change"))]
        return acts[0] if len(acts) == 1 else None

    def left_by(v: dict):
        """The records the cases in `after` leave (`tools/lib/case_records.py`)."""
        records = case_records().Records(answers)
        for e in v.get("after") or []:
            if e in by_id:
                records.take(e, by_id[e]["value"].get("when"), by_id[e]["value"].get("request") or {})
        return records

    def found_by(v: dict) -> dict[str, str]:
        """Each input of a case that finds a record by a field (I2), with the earlier run case whose
        request created the record that holds the value given (D144)."""
        inputs = (ops.get(v.get("when")) or {}).get("inputs") or {}
        return {k: at for k, at in left_by(v).named(v.get("when"), v.get("request") or {}).items()
                if at in by_id and isinstance(inputs.get(k), dict) and inputs[k].get("by") is not None}

    def changes(b: dict, op: dict) -> list[str]:
        by_field = found_by(b["value"])
        out = []
        for thing, a in sorted((op.get("affects") or {}).items(), key=lambda kv: word(kv[0])):
            if a.get("every") is not None:
                # a change to every record of one owner (D158): the event the owner's own change announces
                # starts it first, so a case that asks for it by command finds none left to change
                continue
            if a.get("link") == "adds":
                out.append(f"{{type: {word(thing)}, change: created}}")
            elif "link" not in a and a.get("from") is not None and a.get("to") is not None:
                # a transition of a record the operation finds: its lifecycle field takes the new state,
                # and each input that is a field of the record takes the value the request gives
                st = states.get(thing, {})
                life = [f for f, d in (st.get("fields") or {}).items() if isinstance(d, dict) and d.get("role") == "lifecycle"]
                if a.get("change") == "deleted" and a["to"] in ((st.get("lifecycle") or {}).get("final") or []):
                    # a change that says `deleted` removes the record with DELETE_RECORD (D104, D145)
                    out.append(f"{{type: {word(thing)}, change: removed}}")
                    continue
                # the lifecycle field changes only when the transition leaves its state
                held = [f"{word(life[0])}: {word(a['to'])}"] if life and a["to"] != a["from"] else []
                # an input that finds another record leaves that record's identifier in the field
                held += [f"{word(k)}: {quoted('@' + word(by_field[k]) if k in by_field else ref(val))}"
                         for k, val in (b["value"].get("request") or {}).items() if k in (st.get("fields") or {}) and k != thing]
                # a field the change copies takes an input, or what another field of the record held
                if a.get("copies"):
                    records = left_by(b["value"])
                    request = b["value"].get("request") or {}
                    old = records.record(records.named(op["operation"], request).get(thing))
                    held += [f"{word(into)}: {quoted(records.prepared(thing, word(into), request[source] if source in request else old.get(word(source), '')))}"
                             for into, source in a["copies"].items()]
                out.append(f"{{type: {word(thing)}, change: updated, record: {{{', '.join(held)}}}}}")
            elif "link" not in a and a.get("from") is None and a.get("to") is not None:
                life = [f for f, d in (states.get(thing, {}).get("fields") or {}).items()
                        if isinstance(d, dict) and d.get("role") == "lifecycle"]
                # the store holds a lifecycle state as a word: `awaiting review` is `awaiting_review`;
                # the record also holds the fixed values `sets` gives it (D-52)
                held = ([f"{word(life[0])}: {word(a['to'])}"] if life else []) + \
                       [f"{word(k)}: {quoted(v)}" for k, v in (a.get("sets") or {}).items()]
                record = f", record: {{{', '.join(held)}}}" if held else ""
                out.append(f"{{type: {word(thing)}, change: created{record}}}")
            else:
                raise FormatError(f"{b['id']}: {op['operation']} changes {thing} ({a}), and a restated case "
                                  "can name only a created record or an added link yet")
        return out

    restated = []
    for n, b in enumerate(cases, 1):
        v = b["value"]
        op = ops.get(v.get("when"))
        if op is None:
            raise FormatError(f"{b['id']}: when {v.get('when')}, which is no operation")
        given = []
        # a request that names `@<case>` reads the identifier that case's request created, so that
        # request keeps it `as` the case's name
        named = refs(v.get("request")) | set(found_by(v).values())
        for e in v.get("after") or []:
            named |= refs(by_id[e]["value"].get("request")) if e in by_id else set()
        for e in v.get("after") or []:
            if e not in by_id:
                raise FormatError(f"{b['id']}: after names {e}, which is no run case that RI-2 runs")
            ev = by_id[e]["value"]
            keep_as = f", as: {word(e)}" if e in named else ""
            given.append(f"{{caller: {quoted(caller(ev))}{acting(ev)}, operation: {ev['when']}, inputs: {flow(ev.get('request') or {})}{keep_as}}}")
        for r in named:
            if r not in (v.get("after") or []):
                raise FormatError(f"{b['id']}: its requests name @{r}, which `after` does not list")
        idle = str(v.get("finds_nothing")).lower() in ("yes", "true")
        made = changes(b, op) if str(v.get("then")) == done(op) and not idle else []
        holding = v.get("holding", "held")
        if holding not in ("held", "none", "revoked") or (holding != "held" and v.get("caller") not in roles):
            raise FormatError(f"{b['id']}: holding {holding!r}; a case whose caller is a role says `held`, `none` or `revoked`")
        restated.append({"case": n, "id": b["id"], "cr": b["since"], "caller": caller(v),
                         "acting_as": v["caller"] if v.get("caller") in roles else None,
                         "holding": holding, "known_as": v.get("known_as"), "given": given,
                         "request": flow(v.get("request") or {}), "changes": made})
    return restated


def case_requests_text(domain: str, blocks: list[dict], answers: dict) -> str:
    lines = [f"# CASE_REQUESTS_{domain.upper()}", "",
             f"How each `{domain}` case of O-5 runs. `package_to_ledger.py` restates it from the specification",
             "package's run cases, so the package stays the one source (D-47). Each case starts from an",
             "empty store. The requests under `given` are the requests of the cases the run case names in",
             "`after`, and each must end as its operation says it ends. Then the case's own request runs.",
             "",
             "- **A caller is a person,** named by the address they signed in with: the `signed_in_as` of the run",
             "  case, or the `sample_name` of the actor it names.",
             "- **`changes` lists every record the case's request changes,** from the workflow card's",
             "  `affects`, when the case ends in the operation's success outcome. A created record holds at",
             "  least the fields shown. An empty list means the store stays as it was.",
             ]
    restated = restated_cases(blocks, answers)
    if any(r["acting_as"] for r in restated):
        lines[9:9] = ["  When that actor is a role, the person acts in it (`acting_as`) and holds it when the case",
                        "  starts. A case lists under `unheld` a role its caller never held, and under `revoked` a",
                        "  role the owner revoked before its request runs. `known_as` is the reference the sign-in",
                        "  member gives for that person, when it knows them."]
    lines += ["", "## Machine block", "", "```yaml"]
    for r in restated:
        lines.append(f"- case: {r['case']}")
        if r["cr"]:
            lines.append(f"  cr: {r['cr']}")
        lines.append(f"  caller: {quoted(r['caller'])}")
        if r["acting_as"]:
            lines.append(f"  acting_as: {quoted(r['acting_as'])}")
        if r["known_as"] is not None:
            lines.append(f"  known_as: {quoted(r['known_as'])}")
        if r["holding"] == "none":
            lines.append(f"  unheld: [{quoted(r['acting_as'])}]")
        if r["holding"] == "revoked":
            lines.append(f"  revoked: [{quoted(r['acting_as'])}]")
        lines.append("  given: []" if not r["given"] else "  given:")
        lines += [f"    - {g}" for g in r["given"]]
        lines.append(f"  request: {r['request']}")
        lines.append("  changes: []" if not r["changes"] else "  changes:")
        lines += [f"    - {c}" for c in r["changes"]]
    return "\n".join(lines + ["```", ""])


# ---------- writing YAML in RI-2's subset ----------

def scalar_text(v, ledger, in_list: bool) -> str:
    if v is None:
        return "~"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, list) and not v:
        return "[]"
    if isinstance(v, dict) and not v:
        return "{}"
    s = str(v)
    if "\\" in s or "\n" in s:
        raise FormatError(f"a value holds a backslash or a line break: {s[:40]!r}")
    plain = (s == s.strip() and s not in ("", ">-") and ledger.scalar(s) == s
             and not (in_list and ledger.KEY.match(s)))
    return s if plain else '"' + s.replace('"', '\\"') + '"'


def emit(v, ledger, indent: int = 0) -> list[str]:
    pad = " " * indent
    if isinstance(v, dict) and v:
        out = []
        for k, val in v.items():
            if not ledger.KEY.match(f"{k}:"):
                raise FormatError(f"key {k!r} cannot be written in RI-2's subset")
            if isinstance(val, (dict, list)) and val:
                out.append(f"{pad}{k}:")
                out += emit(val, ledger, indent + 2)
            else:
                out.append(f"{pad}{k}: {scalar_text(val, ledger, False)}")
        return out
    if isinstance(v, list) and v:
        out = []
        for item in v:
            if isinstance(item, dict) and item:
                lines = emit(item, ledger, indent + 2)
                out.append(f"{pad}- {lines[0].lstrip()}")
                out += lines[1:]
            elif isinstance(item, list) and item:
                raise FormatError("a list directly inside a list cannot be written in RI-2's subset")
            else:
                out.append(f"{pad}- {scalar_text(item, ledger, True)}")
        return out
    return [pad + scalar_text(v, ledger, False)]


def yaml_text(v, ledger) -> str:
    text = "\n".join(emit(v, ledger)) + "\n"
    if ledger.read_yaml(text) != v:
        raise FormatError(f"an answer does not read back equal: {text[:80]!r}")
    return text


# ---------- writing the two files ----------

def ledger_text(domain: str, cr: int, template_path: Path, answers: dict, ledger) -> str:
    text = template_path.read_text()
    body = text[text.index("\n## P. Problem") + 1:]
    parts = re.split(r"^(?=### [A-Z]\d*-\d+ · )", body, flags=re.M)
    out = [parts[0]]
    for part in parts[1:]:
        qid = re.match(r"### ([A-Z]\d*-\d+) · ", part).group(1)
        a = answers[qid]
        new = yaml_text(a, ledger) if a is not None else "~\n"
        out.append(re.sub(r"^```yaml\n.*?^```", lambda m: "```yaml\n" + new + "```", part, count=1, flags=re.S | re.M))
    name = domain.upper()
    head = (f"# CR_{cr}_FULL_DOMAIN_LEDGER_{name}\n\n"
            f"identity: `{domain}::DOMAIN_LEDGER_{name}` · template `platform::DOMAIN_LEDGER_TEMPLATE` · cr {cr}\n\n")
    return head + "".join(out)


def decision_entries(cr: int, answers: dict, sources: dict, template: dict, ledger, only=None) -> list[dict]:
    """One entry for each item RI-2 confirms, of every question, or of the questions in `only`."""
    entries = []
    for qid, spec in template.items():
        if qid.startswith("X-") or answers[qid] is None or (only is not None and qid not in only):
            continue
        if spec["mark"] == "many" and spec.get("options") is None:
            pairs = list(zip(answers[qid], sources[qid]))
            # RI-2 cites a list either item by item or as a whole, as the profile does B-3 and C-5:
            # the log confirms both, and an empty list as a whole only
            pairs.append((answers[qid], [b for blocks in sources[qid] for b in blocks]))
        else:
            pairs = [(answers[qid], sources[qid][0] if sources[qid] else [])]
        for item, blocks in pairs:
            if not blocks:
                said, label = "no block of the package feeds it: confirmed empty in the package", "decision"
            else:
                # merged blocks take the label with the most owner involvement
                label = min((b["label"] for b in blocks), key=list(ORIGIN).index)
                ids = ", ".join(dict.fromkeys(f"{b['id']} ({b['label']})" if len(blocks) > 1 else b["id"] for b in blocks))
                src = "; ".join(sorted({b["from"] for b in blocks}))
                said = f"{ids}: confirmed in the package, from the CR {src}"
            entries.append({
                "question": qid,
                "cr": cr,
                "answer_digest": ledger.digest(item),
                "designer_said": said,
                "origin": ORIGIN[label],
                "confirmed_by": "the owner",
                "confirmation": "explicit" if all(b["since"] == cr for b in blocks) else "carried",
                "worker": "change_request/package_to_ledger.py",
            })
    return entries


def decisions_text(domain: str, entries: list[dict], ledger) -> str:
    name = domain.upper()
    return (f"# DOMAIN_DECISIONS_{name}\n\n"
            f"identity: `{domain}::DOMAIN_DECISIONS_{name}` · ledger `{domain}::DOMAIN_LEDGER_{name}`\n\n"
            "Each entry records one answer item of the projected ledger. `change_request/package_to_ledger.py` writes\n"
            "it from the accepted specification package. `designer_said` names the package blocks and the\n"
            "CR answers they trace to.\n\n"
            "```yaml\n" + yaml_text(entries, ledger) + "```\n")


def answers_of(path: Path, ledger) -> dict:
    """Each question's answer in a ledger file, `None` where it gives none."""
    return {q: (ledger.read_yaml(v["raw"]) if v["raw"] is not None else None) for q, v in ledger.questions(path).items()}


def changed(before: dict, after: dict) -> list[str]:
    """The questions whose answer differs, in the order the template asks them."""
    return [q for q in after if before.get(q) != after[q]]


def log_entries(cr_file: Path, n: int, template: dict, ledger) -> list[dict]:
    """The decision log at `CR_<n>`: every item of `CR_0`, then, for each later change, the items of
    each question it changed, with that change's number. The log only grows."""
    entries, before = [], None
    for k in range(n + 1):
        answers, sources = project(compose(cr_file, ledger, k), template)
        entries += decision_entries(k, answers, sources, template, ledger, None if k == 0 else changed(before, answers))
        before = answers
    return entries


def diff_text(domain: str, n: int, full: str, questions: list[str], before: Path, baseline: str) -> str:
    """`CR_<n>_DIFF_<DOMAIN>.md`: each changed question as the full ledger asks and answers it."""
    name = domain.upper()
    parts = [re.search(rf"^#{{3,4}} {re.escape(q)} · .*?^```yaml\n.*?^```\n", full, re.S | re.M).group(0) for q in questions]
    return (f"# CR_{n}_DIFF_{name}\n\n"
            f"identity: `{domain}::DOMAIN_LEDGER_{name}` · template `platform::DOMAIN_LEDGER_TEMPLATE` · cr {n}\n"
            f"predecessor: `{hashlib.sha256(before.read_bytes()).hexdigest()}` · baseline `{baseline}`\n\n"
            + "\n".join(parts))


def through_diff(cr_file: Path, n: int, domain: str, full: str, answers: dict, template: dict, ledger,
                 dossier: Path, baseline: str | None) -> tuple[Path, str]:
    """Write `CR_<n>_DIFF_<DOMAIN>.md` into `dossier`, and return it with the full ledger at `CR_<n>`.
    The full ledger is the projection, and RI-2's `diff_to_ledger` rule, applied to the ledger before,
    must write the same bytes (D57)."""
    name = domain.upper()
    home = placed(cr_file)[0]
    m = manifest_module()
    try:
        before = m.ledger_of(home, n - 1)
    except m.ManifestError as e:
        raise FormatError(f"CR_{n} changes the ledger CR_{n - 1} projects: {e}") from None
    if not before.is_file():
        raise FormatError(f"CR_{n} changes the ledger CR_{n - 1} projects, and there is none at {before}")
    drift = changed(answers_of(before, ledger), project(compose(cr_file, ledger, n - 1), template)[0])
    if drift:
        raise FormatError(f"{before.name} differs from what CR_0 to CR_{n - 1} compose to, in {', '.join(drift)}: "
                          f"project CR_{n - 1} again")
    if baseline is None:
        listed = m.read(home)["changes"]
        kept = home / listed[n]["diff"] if n < len(listed) else home / f"CR_{n}_DIFF_{name}.md"
        if not kept.is_file():
            raise FormatError(f"CR_{n} builds on a release: give --baseline, the head of the CR_{n - 1} release")
        baseline = ledger.diff_of(kept)["baseline"]
    questions = changed(answers_of(before, ledger), answers)
    if not questions:
        raise FormatError(f"CR_{n} changes no answer of {before.name}")
    diff = dossier / f"CR_{n}_DIFF_{name}.md"
    diff.write_text(diff_text(domain, n, full, questions, before, baseline))
    full = ledger.HEADER.sub(lambda m: m.group(0) + f"\nmerges: `{hashlib.sha256(before.read_bytes()).hexdigest()}` · "
                             f"`{hashlib.sha256(diff.read_bytes()).hexdigest()}`", full, count=1)
    with tempfile.TemporaryDirectory() as t:
        applied = Path(t) / f"CR_{n}_FULL_DOMAIN_LEDGER_{name}.md"
        with contextlib.redirect_stdout(io.StringIO()) as said:
            code = ledger.apply(before, diff, applied)
        if code != 0:
            raise FormatError(f"diff_to_ledger refuses {diff.name}: {said.getvalue().strip()}")
        if applied.read_text() != full:
            got, want = applied.read_text().splitlines(), full.splitlines()
            at = next((i for i, (a, b) in enumerate(zip(got, want)) if a != b), min(len(got), len(want)))
            raise FormatError(f"diff_to_ledger applies {diff.name} to a full ledger that differs from the projection "
                              f"at line {at + 1}")
    return diff, full


def run(cr_file: Path, transformation: Path, out: Path | None = None, baseline: str | None = None) -> int:
    """Project the CR. Without `out`, write the ledger and the decision log into the domain's
    `dossier/`, and the case requests into its `verification/`. With `out`, write all three there.
    A later CR also gets its diff, beside the ledger (D57)."""
    ledger = load_ledger_module(transformation)
    template_path = transformation / "catalogs" / "DOMAIN_LEDGER_TEMPLATE.md"
    template = ledger.questions(template_path)
    cr = change_of(cr_file)
    blocks = compose(cr_file, ledger)
    domain_blocks = [b for b in blocks if b["id"] == "profile.domain"]
    if not domain_blocks:
        raise FormatError("the package has no profile.domain, which names the domain")
    domain = domain_blocks[0]["value"]["name"]
    answers, sources = project(blocks, template)
    dossier, verification = (out, out) if out else placed(cr_file)
    dossier.mkdir(parents=True, exist_ok=True)
    name = domain.upper()
    led = dossier / f"CR_{cr}_FULL_DOMAIN_LEDGER_{name}.md"
    dec = dossier / f"DOMAIN_DECISIONS_{name}.md"
    full = ledger_text(domain, cr, template_path, answers, ledger)
    diff = None
    if cr:
        diff, full = through_diff(cr_file, cr, domain, full, answers, template, ledger, dossier, baseline)
    led.write_text(full)
    dec.write_text(decisions_text(domain, log_entries(cr_file, cr, template, ledger), ledger))
    # a domain that keeps records restates every case; any other restates its cases when one names a
    # role, so the run finds the person who acts in it, and keeps no file otherwise
    req = verification / f"CASE_REQUESTS_{name}.md"
    restates = bool(answers.get("C-1")) or any(r["acting_as"] for r in restated_cases(blocks, answers))
    if not restates and req.is_file():
        req.unlink()
    if restates:
        verification.mkdir(parents=True, exist_ok=True)
        req.write_text(case_requests_text(domain, blocks, answers))
        restated = ledger.read_yaml(req.read_text().split("```yaml\n", 1)[1].split("```", 1)[0])
        if not isinstance(restated, list) or len(restated) != len(answers.get("O-5") or []):
            raise FormatError(f"{req.name} does not read back as one restated case for each O-5 case")
    fed = sum(1 for b in blocks if b["feeds"])
    print(f"wrote {led.name}, {dec.name}: {len(blocks)} blocks, {fed} projected, "
          f"{len(blocks) - fed} package-only; {sum(1 for a in answers.values() if a)} questions answered")
    if diff:
        print(f"wrote {diff.name}: changes {', '.join(ledger.questions(diff))}; diff_to_ledger gives the projection byte for byte")
    if not out:
        # the dossier's manifest lists this CR's files, so no tool finds them by name (D62)
        entry = {"cr": cr, "request": cr_file.resolve().relative_to(dossier.resolve()).as_posix(),
                 "diff": diff.name if diff else None, "ledger": led.name}
        written = manifest_module().record(dossier, domain, dec.name, entry)
        print(f"wrote {written.name}: change request {cr}")
    return 0


def approve(cr_file: Path, transformation: Path, by: str | None) -> int:
    """Print the approval digest; with `by`, record the owner's approval of it in the manifest."""
    digest = approval_digest(cr_file, load_ledger_module(transformation))
    print(f"package {digest}")
    if by is not None:
        dossier, n = placed(cr_file)[0], change_of(cr_file)
        m = manifest_module()
        entries = m.read(dossier)["changes"]
        if n >= len(entries) or (dossier / entries[n].get("request", "")).resolve() != cr_file.resolve():
            raise FormatError(f"the manifest lists no contract {cr_file.name} for CR_{n}: project it first")
        entry = dict(entries[n])
        entry["approval"] = {"by": by, "package": digest}
        listed = m.read(dossier)
        written = m.record(dossier, listed["system"], listed["decisions"], entry)
        print(f"wrote {written.name}: {by} approves change request {n}")
    return 0


def main(argv: list[str]) -> int:
    a = list(argv[1:])
    if len(a) in (3, 4) and a[2] in ("--digest", "--approve"):
        if (a[2] == "--digest") != (len(a) == 3):
            print(__doc__.split("\n\n")[1])
            return 2
        try:
            return approve(Path(a[0]).resolve(), Path(a[1]).expanduser().resolve(), a[3] if len(a) == 4 else None)
        except FormatError as e:
            print(f"refused: {e}")
            return 1
    baseline = None
    if "--baseline" in a:
        i = a.index("--baseline")
        if i + 1 >= len(a) or not re.fullmatch(r"[0-9a-f]{64}", a[i + 1]):
            print(__doc__.split("\n\n")[1])
            return 2
        baseline = a[i + 1]
        del a[i:i + 2]
    if len(a) not in (2, 3):
        print(__doc__.split("\n\n")[1])
        return 2
    try:
        return run(Path(a[0]).resolve(), Path(a[1]).expanduser().resolve(),
                   Path(a[2]).resolve() if len(a) == 3 else None, baseline)
    except FormatError as e:
        print(f"refused: {e}")
        return 1
    except Exception as e:  # noqa: BLE001 — a crash is the tool's defect, never the package's
        print(f"refused: package_to_ledger.py stopped on a defect of its own: {type(e).__name__}: {e}")
        return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv))
