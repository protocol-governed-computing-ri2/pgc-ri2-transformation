"""The neutral model view of a domain: its subdomain, record types, relation types, the intent of each workflow
and the capabilities its constitution lists, as a mapping from identity to
`{envelope: {identity, kind, governance: {governed_by}}, declaration}`.
A workflow and a constitution enter the view with the part of them the model holds (`MODEL_PART`).

The view has the shape of the generated artifacts' machine blocks, without their governance and
provenance. So one set of conditions, the laws in the kind definitions, judges both the ledger and the
artifacts. Two builders give the view:

- `from_ledger` works it out from a V1 ledger's answers (P-1, P-2, C-1, C-4 and O-1), without reading any
  generated file. The ledger check applies the laws to it before anything is generated;
- `from_blocks` reads it from machine blocks. `check_models.py --view` prints it.

Derivation compares the two. A difference means the generator and the ledger disagree. Uses only
the Python standard library.
"""

from __future__ import annotations

import json
import re

# the fields of a kind the model holds, where the model holds only part of it: a workflow's intent,
# and the capabilities a domain constitution lists
MODEL_PART = {"atomic_workflow": ("subdomain", "intent"), "domain_constitution": ("capabilities",)}

GOES = {"ends the link": "ends_the_link", "removes the other": "removes_the_other", "refuses": "refuses"}


def word(s) -> str:
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


def capabilities(answers: dict) -> list[str]:
    """The capabilities a domain requires (list 1 §5): each operation B-5 names, by its word. B-5 answers
    once for each operation, and says who may call it. So a change inside an operation leaves the
    list, and the answers it rests on, as they are. K12 compares the list with the workflows of O-1."""
    return [word(i.get("operation")) for i in answers.get("B-5") or [] if isinstance(i, dict)]


def subdomain_of(ns: str, name: str | None = None) -> str:
    """The identity of a subdomain. A domain whose ledger names no subdomains (B-7) has one, named
    after the domain (`doc/DOSSIER_PROCESS.md` §8)."""
    return f"{ns}::DPSD_{word(name or ns).upper()}"


def subdomains(answers: dict, ns: str) -> list[tuple[str, dict, dict | None]]:
    """Each subdomain: its identity, its declaration, and the B-7 item it comes from. With B-7
    empty, the one subdomain named after the domain, with the purpose P-2 states."""
    named = [s for s in answers.get("B-7") or [] if isinstance(s, dict)]
    if not named:
        return [(subdomain_of(ns), {"subdomain": word(ns), "purpose": str((answers.get("P-2") or {}).get("statement", ""))}, None)]
    return [(subdomain_of(ns, s.get("subdomain")), {"subdomain": word(s.get("subdomain")), "purpose": str(s.get("purpose", ""))}, s) for s in named]


def subdomain_for(answers: dict, ns: str, item: dict) -> str:
    """The subdomain a state, link or operation belongs to: the one it names, or the domain's one."""
    return subdomain_of(ns, item.get("subdomain") if answers.get("B-7") else None)


def reads(op: dict, states: dict, links: dict, ns: str) -> list[str]:
    """The record types a run of `op` reads without changing them, as identities, sorted (M5). They
    are its thing, the records it finds, the records its refusals look up, and the links it shows
    with their other ends. A query with no filters shows its thing's links and their other ends. The
    runtime grants reads of these and of what the operation affects. An operation that reads the
    request log reads no record type."""
    names = set()
    thing = op.get("thing")
    names.add(thing)
    names |= set((op.get("finds") or {}).keys())
    names |= set((op.get("refuses") or {}).values())
    shown = list(op.get("shows") or [])
    if op.get("does") == "query" and not op.get("filters"):
        shown += [n for n, lk in links.items() if thing in (lk.get("from"), lk.get("to"))]
    for n in shown:
        lk = links.get(n) or {}
        names |= {n, lk.get("from"), lk.get("to")}
    names -= set((op.get("affects") or {}).keys())
    out = []
    for n in names:
        if n in links:
            out.append(f"{ns}::DPRL_{word(n).upper()}")
        elif n in states:
            out.append(f"{ns}::DPRT_{word(n).upper()}")
    return sorted(out)


def unique_scope(u, owner) -> str | None:
    """A C-1 field's `unique_within` as the kind definition spells it: `the service` is `service`, and
    the record's `object_owner` field is `owner`. Any other word is None, and the caller refuses it.
    The ledger check and the model generator both read it here, so they accept the same words."""
    if u == "the service":
        return "service"
    if owner is not None and u == owner:
        return "owner"
    return None


def identity_form(ident):
    """A C-1 `identity` as the kind definition spells it: a list of field names; `assigned`, from the
    store's counter; or `keyed_address`, the counter hashed with the domain's secret (D49). Any other
    answer is None, and the caller refuses it."""
    if isinstance(ident, list):
        return [word(f) for f in ident]
    if isinstance(ident, str) and "the service assigns" in ident:
        return "keyed_address" if "as a keyed address" in ident else "assigned"
    return None


def moves(life: dict) -> list[dict]:
    """The moves of a C-1 lifecycle, each once, in the ledger's order. C-1 also says who takes each
    one. Two operations may take one move, and each workflow claims its own in its intent."""
    out = []
    for t in life.get("transitions") or []:
        move = {**({"from": word(t["from"])} if t.get("from") is not None else {}), "to": word(t.get("to"))}
        if move not in out:
            out.append(move)
    return out


def reference_to(ns: str, state: str) -> str:
    """The record type a reference field's `of` names: a C-1 state of the same domain, any subdomain."""
    return f"{ns}::DPRT_{word(state).upper()}"


def _object(st: dict, ns: str, sub: str | None = None) -> dict:
    ident = st.get("identity")
    identity = identity_form(ident) or ident
    owner = st.get("object_owner")
    fields = []
    for name, f in (st.get("fields") or {}).items():
        f = f if isinstance(f, dict) else {}
        out = {"name": word(name), "type": f.get("type"), "role": f.get("role"), "required": bool(f.get("required"))}
        if f.get("of") is not None:
            out["of"] = reference_to(ns, f["of"])
        u = f.get("unique_within")
        if u is not None:
            # a word neither reader accepts stays visibly the ledger's, so the kind definition refuses it
            out["unique_within"] = unique_scope(u, owner) or f"the ledger's {u!r}"
        if f.get("refuses_with") is not None:
            out["refuses_with"] = f["refuses_with"]
        if f.get("numbered_within") is not None:
            out["numbered_within"] = [word(k) for k in f["numbered_within"]] if isinstance(f["numbered_within"], list) else f["numbered_within"]
        if f.get("held_in") is not None:
            out["held_in"] = [word(s) for s in f["held_in"]] if isinstance(f["held_in"], list) else f["held_in"]
        if f.get("names_principal") is not None:
            out["names_principal"] = f["names_principal"]
        if f.get("protected") is not None:
            out["protected"] = [word(c) for c in f["protected"]] if isinstance(f["protected"], list) else f["protected"]
        if f.get("awaits_proof") is not None:
            out["awaits_proof"] = f["awaits_proof"]
        fields.append(out)
    life = st.get("lifecycle") if isinstance(st.get("lifecycle"), dict) else {}
    decl = {"object": word(st.get("state")), "subdomain": sub or subdomain_of(ns), "identified_by": identity}
    if st.get("same_when", "exactly") != "exactly":
        decl["same_when"] = word(st["same_when"])
    decl["fields"] = fields
    if owner is not None:
        decl["object_owner"] = word(owner)
    decl["lifecycle"] = {"states": [word(s) for s in life.get("states") or []],
                         "initial": [word(s) for s in life.get("initial") or []],
                         "final": [word(s) for s in life.get("final") or []],
                         "moves": moves(life)}
    return decl


def _link(lk: dict, ns: str, sub: str | None = None) -> dict:
    return {"link": word(lk.get("link")),
            "subdomain": sub or subdomain_of(ns),
            "from": f"{ns}::DPRT_{word(lk.get('from')).upper()}",
            "to": f"{ns}::DPRT_{word(lk.get('to')).upper()}",
            "cardinality": word(lk.get("cardinality")),
            "when_from_goes": GOES.get(lk.get("when_from_goes"), lk.get("when_from_goes")),
            "when_to_goes": GOES.get(lk.get("when_to_goes"), lk.get("when_to_goes"))}


def model_part(kind, mapping: dict) -> dict:
    """The part of a declaration, or of a kind definition's fields, that the model holds."""
    keep = MODEL_PART.get(kind)
    return mapping if keep is None else {k: v for k, v in mapping.items() if k in keep}


def record_type(name: str, states: dict, ns: str) -> str | None:
    """The record type an O-1 input names: an input named after a C-1 state names a record of that
    state (I1). Any other input holds a plain value, and gives None."""
    return f"{ns}::DPRT_{word(name).upper()}" if name in states else None


def deletes(affect: dict, state: dict) -> bool:
    """True when an O-1 `affects` entry deletes its record: its `change` says `deleted`, and it moves
    the record to a final state. A change to a final state that says anything else keeps it (D145)."""
    return affect.get("change") == "deleted" and affect.get("to") in ((state.get("lifecycle") or {}).get("final") or [])


def owner_of(name: str, change: dict, states: dict) -> str | None:
    """The C-1 state that owns the records a change with `every` moves: the state the field `every`
    names refers to (D158). None for a change that names no such field."""
    field = ((states.get(name) or {}).get("fields") or {}).get(change.get("every"))
    return field.get("of") if isinstance(field, dict) else None


def key(op: dict, states: dict) -> str | None:
    """The input that names the existing record an operation changes (K10): the one C-1 state its
    O-1 `affects` moves from a state, or with `every`, the state that owns each record it moves
    (D158). It refuses an operation that moves several, or that takes no input of that state's name."""
    moved = [n for n, c in (op.get("affects") or {}).items() if n in states and isinstance(c, dict) and c.get("from") is not None]
    if len(moved) > 1:
        raise SystemExit(f"refused: O-1 {op.get('operation')}: it moves {', '.join(moved)} from a state, and a workflow changes one existing record")
    if not moved:
        return None
    change = op["affects"][moved[0]]
    if change.get("every") is not None:
        owner = owner_of(moved[0], change, states)
        if owner not in (op.get("inputs") or {}):
            raise SystemExit(f"refused: O-1 {op.get('operation')}: it changes every {moved[0]} by {change['every']!r}, and takes no input named after the state that field refers to")
        return word(owner)
    if moved[0] not in (op.get("inputs") or {}):
        raise SystemExit(f"refused: O-1 {op.get('operation')}: it changes an existing {moved[0]}, and takes no input named {moved[0]} to find it")
    return word(moved[0])


def _intent(op: dict, ns: str, links: set, comps: dict, states: dict | None = None, link_map: dict | None = None) -> dict:
    def given(name: str, v: dict) -> dict:
        of = record_type(name, states or {}, ns)
        out = {"required": bool(v.get("required")), "holds": "reference" if of else v.get("type")}
        if of:
            out["of"] = of
        if v.get("when_empty") is not None:
            out["when_empty"] = str(v["when_empty"])
        if of and v.get("by") is not None:
            out["by"] = word(v["by"])
        return out

    decl = {"operation": word(op.get("operation")),
            "inputs": {word(k): given(k, v or {}) for k, v in (op.get("inputs") or {}).items()}}
    if key(op, states or {}) is not None:
        decl["key"] = key(op, states or {})
    if op.get("affects"):
        affects = []
        for name, change in op["affects"].items():
            change = change if isinstance(change, dict) else {}
            code = "DPRL" if name in links else "DPRT"
            a = {"target": f"{ns}::{code}_{word(name).upper()}", "change": change.get("change")}
            # a change that leaves several states lists them in `from` (D132)
            a.update({end: [word(s) for s in change[end]] if isinstance(change[end], list) else word(change[end])
                      for end in ("from", "to") if change.get(end) is not None})
            if name in links and change.get("link") in ("adds", "ends"):
                a["link"] = change["link"]
            if change.get("erases"):
                a["erases"] = [word(f) for f in change["erases"]]
            if change.get("every") is not None:
                a["every"] = word(change["every"])
            affects.append(a)
        decl["affects"] = affects
    read = reads(op, states or {}, link_map or {}, ns)
    if read:
        decl["reads"] = read
    comp = comps.get(op.get("works_out"))
    if comp is not None:
        decl["works_out"] = {"from": [word(i) for i in comp.get("from") or []], "gives": [word(v) for v in comp.get("value") or []]}
    return decl


def from_ledger(answers: dict, ns: str) -> dict:
    """The view a V1 ledger's answers give. A domain with no states, links or operations gives none."""
    view = {}

    profile = f"{ns}::DPNP_{word(ns).upper()}"

    def put(code: str, name: str, kind: str, decl: dict) -> None:
        ident = f"{ns}::{code}_{word(name).upper()}"
        view[ident] = {"envelope": {"identity": ident, "kind": kind, "governance": {"governed_by": [profile]}},
                       "declaration": decl}

    links = {lk.get("link") for lk in answers.get("C-4") or [] if isinstance(lk, dict)}
    comps = {c.get("by"): c for c in answers.get("C-2") or [] if isinstance(c, dict)}
    states = {st.get("state"): st for st in answers.get("C-1") or [] if isinstance(st, dict)}
    link_map = {lk.get("link"): lk for lk in answers.get("C-4") or [] if isinstance(lk, dict)}
    if states or link_map or answers.get("O-1"):
        for ident, decl, _ in subdomains(answers, ns):
            put("DPSD", ident.split("::DPSD_")[1], "subdomain", decl)
    for st in answers.get("C-1") or []:
        if isinstance(st, dict):
            put("DPRT", st.get("state"), "record_type", _object(st, ns, subdomain_for(answers, ns, st)))
    for lk in answers.get("C-4") or []:
        if isinstance(lk, dict):
            put("DPRL", lk.get("link"), "relation_type", _link(lk, ns, subdomain_for(answers, ns, lk)))
    for op in answers.get("O-1") or []:
        if isinstance(op, dict):
            put("DBWF", op.get("operation"), "atomic_workflow", {"subdomain": subdomain_for(answers, ns, op), "intent": _intent(op, ns, links, comps, states, link_map)})
    if answers.get("O-1") or answers.get("B-5"):
        put("DPCN", ns, "domain_constitution", {"capabilities": {"required": capabilities(answers), "permitted": []}})
    return view


def from_blocks(blocks: list) -> dict:
    """The view machine blocks give: each block's identity, kind and declaration, without provenance."""
    view = {}
    for b in blocks:
        env = b.get("envelope", {})
        decl = model_part(env.get("kind"), {k: v for k, v in (b.get("declaration") or {}).items() if k != "provenance"})
        governed = (env.get("governance") or {}).get("governed_by")
        view[env.get("identity")] = {"envelope": {"identity": env.get("identity"), "kind": env.get("kind"),
                                                  "governance": {"governed_by": governed}}, "declaration": decl}
    return view


def canonical(view: dict) -> str:
    return json.dumps(view, sort_keys=True, indent=1, ensure_ascii=False) + "\n"
