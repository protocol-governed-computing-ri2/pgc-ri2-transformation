"""Check a change's CR and its package, and write the check report (D-17, D-58).

    python3 -I check_cr.py <CR> <RI-2 root> <out>

<CR> is a CR file, `<domain>/dossier/change_requests/cr_<n>/CR_<n>_REQUEST_<DOMAIN>.md`. A tool refuses
a file whose name disagrees with its folder `cr_<n>` or with the domain its DN-1 declares. The CR holds the package as YAML blocks
under its lines (D-68). The check writes `package.yaml` beside the CR with `cr_to_package.py`.
<RI-2 root> is the `protocol-governed-computing-ri2` folder. <out>, the change's `carry/`, receives
`CHECK_REPORT_CR_<n>_<DOMAIN>.md`. The check projects the CR again into a temporary folder, and
compares it with the committed ledger, decision log, case requests and diff.

The report is the evidence the owner accepts a package on. It shows:
- the trace both ways: every element names the CR's lines it rests on, every question
  reaches an element, and each example, term, status, field and name reaches one. An example that
  runs in a later change has a package-only run case;
- the format: ids, prefixes, labels and the element's keys, no field left as `~`, a success
  outcome named for its event, a condition in every rule, no erased field that is required, and
  refusals named `refused` or `refused, …`;
- the state-by-event check over the whole domain, with its matrix;
- the run cases against their operations and outcomes, and each case run through its operation's
  authorization and rules with RI-2's own condition language, so a wrong outcome or message is refused;
- the labels, with every default listed for the owner, and the package-only blocks;
- the extension test against the change before, when there is one;
- the projection, checked by RI-2's own ledger checker with every kind contract and the ledger laws;
- the decision register and trace (P10).

A problem blocks acceptance. A notice is for the owner to read. The report holds no time, so the
same package always gives the same report. It exits 0 with no problem, 1 with any, and 3 on a defect
of its own.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PREFIXES = ("DN", "AC", "TM", "SD", "RC", "LK", "LC", "EV", "LS", "DL", "WF", "CP", "EF", "OS", "SV", "RQ", "RU", "VL", "RN", "BD")


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ---------- the CR ----------

def cr_text(text: str) -> str:
    """The CR as its answers read: without line numbers (D-56), `Clarify` tables, which hold a
    worker's open proposals, or the package's YAML blocks (D-68)."""
    text = re.sub(r"^```yaml\n.*?^```\n?", "", text, flags=re.M | re.S)
    kept, lines, n = [], text.split("\n"), 0
    while n < len(lines):
        cells = [c.strip() for c in lines[n].strip().strip("|").split("|")]
        if lines[n].strip().startswith("|") and cells[0] == "Clarify":
            while n < len(lines) and lines[n].strip().startswith("|"):
                n += 1
            continue
        kept.append(lines[n])
        n += 1
    return re.sub(r"`Q\d+\.\d+` ", "", "\n".join(kept))


def cr_sections(path: Path) -> dict[str, str]:
    text = cr_text(path.read_text())
    parts = re.split(r"^## (Q\d+) · [^\n]*\n", text, flags=re.M)
    return {parts[i]: parts[i + 1] for i in range(1, len(parts), 2)}


def table_rows(section: str, first_header: str) -> list[list[str]]:
    """The body rows of the first table in a section whose first header cell is `first_header`."""
    lines = section.splitlines()
    for n, line in enumerate(lines):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.strip().startswith("|") and cells and cells[0] == first_header:
            rows = []
            for row in lines[n + 2:]:
                if not row.strip().startswith("|"):
                    break
                rows.append([c.strip() for c in row.strip().strip("|").split("|")])
            return rows
    return []


def snake_upper(words: str) -> str:
    return re.sub(r"[^A-Z0-9]+", "_", words.upper()).strip("_")


# ---------- the checks ----------

class Report:
    def __init__(self):
        self.problems: list[tuple[str, str]] = []
        self.notices: list[tuple[str, str]] = []
        self.sections: list[str] = []

    def problem(self, area: str, what: str):
        self.problems.append((area, what))

    def notice(self, area: str, what: str):
        self.notices.append((area, what))


def check_format(blocks: list[dict], cr: int, rep: Report):
    for b in blocks:
        if b["prefix"] not in PREFIXES:
            rep.problem("format", f"{b['id']}: prefix {b['prefix']} is not a kind of the format")
        if b["since"] > cr:
            rep.problem("format", f"{b['id']}: since CR_{b['since']}, later than this change, CR_{cr}")


def check_unfilled(blocks: list[dict], rep: Report):
    """A `~` is a field the worker has not filled. An accepted package holds none."""
    def holes(v, path):
        if v is None:
            yield path
        elif isinstance(v, dict):
            for k, x in v.items():
                yield from holes(x, f"{path}.{k}" if path else str(k))
        elif isinstance(v, list):
            for i, x in enumerate(v):
                yield from holes(x, f"{path}[{i}]")
    for b in blocks:
        for path in holes(b["value"], ""):
            rep.problem("unfilled", f"{b['id']}: {path or 'the answer'} is ~, and waits for the analyst")


def check_rules_of_form(blocks: list[dict], rep: Report):
    """D-33: (a) a workflow's success outcome takes its event's name; (b) a rule states a condition;
    (c) a field that is erased is optional on its record. D-36: a request a rule stops ends in
    `refused`, and a refusal of a value already in use is named `refused, …`."""
    events = {b["id"]: b["value"].get("event") for b in blocks if b["prefix"] == "EV" and isinstance(b["value"], dict)}
    for b in blocks:
        v = b["value"]
        if not isinstance(v, dict):
            continue
        if b["prefix"] == "WF":
            for ev in v.get("announces") or []:
                name = events.get(ev)
                if name and name not in (v.get("outcomes") or []):
                    rep.problem("form", f"{b['id']}: announces {ev}, so its success outcome is named `{name}` (D-33)")
        if b["prefix"] == "WF":
            outcomes = v.get("outcomes") or []
            ruled = any(isinstance(r["value"], dict) and r["value"].get("applies_to") == v.get("operation")
                        and r["feeds"] for r in blocks if r["prefix"] == "RU")
            if ruled and "refused" not in outcomes:
                rep.problem("form", f"{b['id']}: a rule refuses {v.get('operation')}, so `refused` is one of its outcomes (D-36)")
            for o in (v.get("refuses") or {}):
                if not str(o).startswith("refused, "):
                    rep.problem("form", f"{b['id']}: `{o}` refuses a value already in use, so its name starts `refused, ` (D-36)")
        if b["prefix"] == "RU" and not v.get("holds"):
            rep.problem("form", f"{b['id']}: a rule states a condition in `holds`; a decision belongs in a DN block (D-33)")
        if b["prefix"] == "RC":
            for field, f in (v.get("fields") or {}).items():
                if isinstance(f, dict) and f.get("erased_when") and f.get("required"):
                    rep.problem("form", f"{b['id']}: {field} is erased when {f['erased_when']}, so it cannot be required (D-33)")


def cr_lines(text: str, here: Path) -> dict[str, str]:
    """Each numbered line of the CR, by its number, as written."""
    number = load("number_lines", here / "number_lines.py")
    raw = text.split("\n")
    lines = {}
    for i, _, at in number.items(raw):
        m = number.MARK.match(raw[i][at:])
        if m:
            lines[f"Q{m.group(1)}.{m.group(2)}"] = raw[i][at + len(m.group(0)):].strip()
    return lines


def check_trace(blocks: list[dict], lines: dict[str, str], sections: dict[str, str], answers: dict,
                rep: Report, own: list[dict]) -> dict:
    # `own` holds this CR's elements, which trace to its lines; `blocks` holds the full package (D57)
    reached: dict[str, list[str]] = {q: [] for q in sections}
    for b in own:
        for ref in b["lines"]:
            if ref == "header":
                continue
            if ref not in lines:
                rep.problem("trace", f"{b['id']}: from {ref}, which the CR does not have")
                continue
            reached.setdefault(ref.split(".")[0], []).append(b["id"])
    for q, ids in reached.items():
        if not ids:
            rep.problem("trace", f"{q} of the CR reaches no element")

    wf = [b for b in blocks if b["prefix"] == "WF"]
    # each example of Q10 is one run case's line; D-36: one that runs later is package-only
    examples = {k: v for k, v in lines.items() if k.startswith("Q10.") and v.endswith("|")}
    for lid, row in examples.items():
        cases = [b for b in own if b["prefix"] == "RN" and lid in b["lines"]]
        if len(cases) != 1:
            rep.problem("trace", f"the example {lid} has {len(cases)} run cases, not one")
            continue
        b, cells = cases[0], [c.strip() for c in row.strip("|").split("|")]
        later = len(cells) > 3 and cells[3] and not cells[3].lower().startswith("this change")
        if later and (b["feeds"] or not b["value"].get("runs_from")):
            rep.problem("trace", f"{b['id']}: its example runs in {cells[3]}, so the case is package-only "
                                 f"(`feeds: []`) and names that change in `runs_from` (D-36)")
        if not later and not b["feeds"]:
            rep.problem("trace", f"{b['id']}: its example runs in this change, so the case feeds O-5")

    terms = {r[0].lower() for r in table_rows(sections.get("Q6", ""), "Term") if r and r[0]}
    tm = {str(b["value"].get("term", "")).lower() for b in blocks if b["prefix"] == "TM"}
    for t in sorted(terms - tm):
        rep.problem("trace", f"the term `{t}` of Q6 has no TM block")

    statuses = {r[0] for r in table_rows(sections.get("Q4", ""), "Status") if r and r[0]}
    given = set()
    for b in wf:
        given |= set((b["value"].get("statuses") or {}).keys())
    for s in sorted(statuses - given):
        rep.problem("trace", f"status {s} of Q4 is in no workflow card's `statuses`")

    fields = [r[0].lower() for r in table_rows(sections.get("Q4", ""), "Field") if r and r[0]]
    inputs = [i for b in wf for i in (b["value"].get("inputs") or {})]
    for f in fields:
        if not any(f.startswith(i) for i in inputs):
            rep.problem("trace", f"the field `{f}` of Q4 is no workflow card's input")

    names = {r[0]: r[1].strip("`") for r in table_rows(sections.get("Q8", ""), "Kind") if len(r) > 1}
    ops = {snake_upper(b["value"]["operation"]) for b in wf}
    events = {snake_upper(str(e.get("event", ""))) for e in answers.get("O-4") or []}
    actors = {snake_upper(str(a.get("actor", ""))) for a in answers.get("B-4") or []}
    for kind, prefix, have in (("Workflow", "DBWF_", ops),
                               ("Event", "DBEV_", events), ("Actor", "DBAC_", actors)):
        name = names.get(kind, "")
        if name.startswith(prefix) and name[len(prefix):] not in have:
            rep.problem("trace", f"Q8 names the {kind.lower()} {name}, which no block gives")
    return reached


def check_states(answers: dict, blocks: list[dict], rep: Report) -> list[str]:
    ops = {o["operation"]: o for o in answers.get("O-1") or []}
    links = {l["link"] for l in answers.get("C-4") or []}
    states = {s["state"]: s for s in answers.get("C-1") or []}
    for name, s in states.items():
        lc = s.get("lifecycle") or {}
        sts, initial, final = lc.get("states") or [], lc.get("initial") or [], lc.get("final") or []
        trans = lc.get("transitions") or []
        for t in trans:
            if t.get("by") not in ops:
                rep.problem("states", f"{name}: a transition to {t.get('to')} is by {t.get('by')}, which is no operation")
            for end in ("from", "to"):
                if end in t and t[end] not in sts:
                    rep.problem("states", f"{name}: a transition names {t[end]}, which is no stage of it")
        reach, todo = set(initial), list(initial)
        while todo:
            at = todo.pop()
            for t in trans:
                if t.get("from") == at and t.get("to") not in reach:
                    reach.add(t["to"])
                    todo.append(t["to"])
        for t in trans:
            if "from" not in t and t.get("to") not in reach:
                reach.add(t["to"])
        for st in sts:
            if st not in reach:
                rep.problem("states", f"{name}: no transition reaches the stage {st}")
            if st not in final and not any(t.get("from") == st for t in trans):
                rep.problem("states", f"{name}: the stage {st} is not final, and nothing leaves it")
        for op in s.get("written_by") or []:
            if op not in ops:
                rep.problem("states", f"{name}: written by {op}, which is no operation")
    for op, o in ops.items():
        for thing, change in (o.get("affects") or {}).items():
            if thing in links:
                continue
            if thing not in states:
                rep.problem("states", f"{op} affects {thing}, which is no record")
                continue
            to = change.get("to") if isinstance(change, dict) else None
            trans = (states[thing].get("lifecycle") or {}).get("transitions") or []
            if to and not any(t.get("to") == to and t.get("by") == op for t in trans):
                rep.problem("states", f"{op} moves {thing} to {to}, and {thing}'s lifecycle declares no such transition")
            # a change that leaves several states lists each in `from`, and each needs its transition (D132)
            froms = change.get("from") if isinstance(change, dict) else None
            for f in froms if isinstance(froms, list) else [froms] if froms is not None else []:
                if to and not any(t.get("from") == f and t.get("to") == to and t.get("by") == op for t in trans):
                    rep.problem("states", f"{op} moves {thing} from {f} to {to}, and {thing}'s lifecycle declares no such transition")
    for e in answers.get("O-4") or []:
        op = ops.get(e.get("operation"))
        if not op:
            rep.problem("events", f"{e.get('event')} is announced by {e.get('operation')}, which is no operation")
            continue
        for c in e.get("carries") or []:
            if c not in (op.get("affects") or {}):
                rep.problem("events", f"{e.get('event')} carries {c}, which {e.get('operation')} does not affect")
    ev_ids = {b["id"] for b in blocks if b["prefix"] == "EV"}
    for b in blocks:
        if b["prefix"] == "WF" and len(b["value"].get("announces") or []) != 1:
            rep.problem("events", f"{b['id']} announces {len(b['value'].get('announces') or [])} events; a type-1 "
                                  f"workflow announces exactly one, on success (D-77)")
        if b["prefix"] == "WF":
            for ev in b["value"].get("announces") or []:
                if ev not in ev_ids:
                    rep.problem("events", f"{b['id']} announces {ev}, which is no event block")
    # each listener starts one workflow's operation on one event, and the event's `heard_by` names
    # exactly the workflows its listeners start (O-6)
    wf_of = {b["value"].get("operation"): b["id"] for b in blocks if b["prefix"] == "WF" and isinstance(b["value"], dict)}
    ev_of = {b["value"].get("event"): b for b in blocks if b["prefix"] == "EV" and isinstance(b["value"], dict)}
    heard: dict[str, set] = {}
    for b in blocks:
        if b["prefix"] != "LS" or not isinstance(b["value"], dict):
            continue
        op, ev = b["value"].get("operation"), b["value"].get("event")
        if op not in wf_of:
            rep.problem("events", f"{b['id']} starts {op}, which no workflow card names")
        # another member's event: its domain declares it, and the federation's laws check it (F3)
        if b["value"].get("from") is not None:
            continue
        if ev not in ev_of:
            rep.problem("events", f"{b['id']} starts on {ev}, which no event block names")
        elif op in wf_of:
            heard.setdefault(ev_of[ev]["id"], set()).add(wf_of[op])
    for b in blocks:
        if b["prefix"] == "EV" and isinstance(b["value"], dict) and set(b["value"].get("heard_by") or []) != heard.get(b["id"], set()):
            rep.problem("events", f"{b['id']}, {b['value'].get('event')}: heard_by names {sorted(b['value'].get('heard_by') or [])}, "
                                  f"and its listeners start {sorted(heard.get(b['id'], set()))}")
    # each deadline names a workflow card and a record (O-7)
    rc_names = {b["value"].get("state") for b in blocks if b["prefix"] == "RC" and isinstance(b["value"], dict)}
    for b in blocks:
        if b["prefix"] != "DL" or not isinstance(b["value"], dict):
            continue
        if b["value"].get("operation") not in wf_of:
            rep.problem("events", f"{b['id']}: time starts {b['value'].get('operation')}, which no workflow card names")
        if b["value"].get("record") not in rc_names:
            rep.problem("events", f"{b['id']}: it waits on {b['value'].get('record')}, which no record element names")
    for b in blocks:
        if b["prefix"] == "EV" and not b["value"].get("heard_by"):
            rep.notice("events", f"{b['id']}, {b['value'].get('event')}: no workflow hears it yet. The activity "
                                 f"trail keeps it until a listener arrives (D-19, Q-4)")

    # the matrix: each record's stage against each operation
    lines = []
    for name, s in states.items():
        lc = s.get("lifecycle") or {}
        cols = sorted(ops)
        lines.append(f"**{name}**\n")
        lines.append("| Stage | " + " | ".join(cols) + " |")
        lines.append("| --- | " + " | ".join("---" for _ in cols) + " |")
        trans = lc.get("transitions") or []
        for st in lc.get("states") or []:
            cells = []
            for op in cols:
                into = [t for t in trans if t.get("by") == op and t.get("to") == st]
                out = [t for t in trans if t.get("by") == op and t.get("from") == st]
                cell = []
                if into:
                    cell.append("enters" if all("from" not in t for t in into) else "enters from "
                                + ", ".join(t["from"] for t in into if "from" in t))
                if out:
                    cell.append("leaves to " + ", ".join(t["to"] for t in out))
                cells.append("; ".join(cell) or "—")
            mark = " (final)" if st in (lc.get("final") or []) else ""
            lines.append(f"| {st}{mark} | " + " | ".join(cells) + " |")
        lines.append("")
    return lines


def check_cases(answers: dict, blocks: list[dict], rep: Report):
    ops = {o["operation"]: o for o in answers.get("O-1") or []}
    for b in blocks:
        if b["prefix"] != "RN":
            continue
        v = b["value"]
        op = ops.get(v.get("when"))
        if not op:
            rep.problem("cases", f"{b['id']}: when {v.get('when')}, which is no operation")
            continue
        if v.get("then") not in (op.get("outcomes") or []):
            rep.problem("cases", f"{b['id']}: then {v.get('then')}, which is not an outcome of {v.get('when')}")
        for k in (v.get("request") or {}):
            if k not in (op.get("inputs") or {}):
                rep.problem("cases", f"{b['id']}: the request names {k}, which {v.get('when')} does not take")
        if not b["feeds"]:
            rep.notice("cases", f"{b['id']}: a package-only run case. Its block says when it runs")


def word(s) -> str:
    """A name as the runtime reads it: `last name` is `last_name` (CR_SCHEMA.md §3)."""
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


def check_run(answers: dict, blocks: list[dict], ri2: Path, rep: Report) -> list[str]:
    """D-39, fix a: run each case through its operation's checks, as RI-2's case generator does, with
    RI-2's own condition language. The authorization runs first, then the rules in O-2 order, and the
    first that fails stops the request. A case a rule stops ends in `refused` and shows that rule's
    message; every other case passes every rule, and shows its outcome's B-6 sentence when it has one.

    D-47, fix d: then RI-2's coverage law, over the cases RI-2 runs (`feeds O-5`). Each rule, and each
    authorization, refuses some case and passes another, and removing it changes some case.

    An authorization's `guard` (design 3b) runs after its `when`, over the caller and each record the
    request names as `@RN-<n>`: the record that case's request made, with the inputs of each later case
    in `after` that names it again. A caller named as an actor calls under that actor's sample name."""
    cl = load("ri2_condition_language", ri2 / "pgc-ri2-transformation" / "tools" / "lib" / "condition_language.py")

    def value(expr, env):
        cl._steps[0] = 0
        return cl.evaluate(cl.parse(str(expr)), env, cl.helpers(env))

    ops = {o["operation"]: o for o in answers.get("O-1") or []}
    auth = {a.get("operation"): a for a in answers.get("B-5") or []}
    says = {b.get("operation"): b.get("says") or {} for b in answers.get("B-6") or []}
    adds = {b.get("operation"): b.get("adds") or {} for b in answers.get("B-6") or []}
    samples = {b["value"].get("actor"): str(b["value"].get("sample_name", b["value"].get("actor")))
               for b in blocks if b["prefix"] == "AC"}
    made = {b["id"]: b["value"] for b in blocks if b["prefix"] == "RN"}

    def caller_of(v) -> str:
        c = "" if v.get("caller") is None else str(v.get("caller"))
        return samples.get(c, c)

    def record_of(v, ref: str) -> dict:
        """The record `@RN-<n>` names: what RN-<n>'s request made, changed by each later case in `after`."""
        rid = ref[1:]
        rec = {word(k): str(x) for k, x in ((made.get(rid) or {}).get("request") or {}).items()}
        order = v.get("after") or []
        for e in order[order.index(rid) + 1:] if rid in order else []:
            req = (made.get(e) or {}).get("request") or {}
            if ref in [str(x) for x in req.values()]:
                rec |= {word(k): str(x) for k, x in req.items() if str(x) != ref}
        return rec
    rules = [ru for ru in blocks if ru["prefix"] == "RU" and "O-2" in ru["feeds"]]  # in O-2 order, the RU ids

    def entries_of(v) -> dict:
        """A case's request as the run sees it: each input of its operation, empty ones filled."""
        inputs = ops[v["when"]].get("inputs") or {}
        empty = {word(k): str(d["when_empty"]) for k, d in inputs.items() if isinstance(d, dict) and d.get("when_empty") is not None}
        request = {word(k): str(x) for k, x in (v.get("request") or {}).items()}
        return {word(k): request.get(word(k), "") or empty.get(word(k), "") for k in inputs}

    def said(v, then):
        """The sentence B-6 says for a success outcome, with the words `adds` gives when its condition holds."""
        base = says.get(v["when"], {}).get(then)
        extra = adds.get(v["when"], {}).get(then)
        entries = {k: {"true": True, "false": False}.get(str(x).lower(), x) for k, x in entries_of(v).items()}
        if base is not None and isinstance(extra, dict) and cl.truth(value(extra.get("when"), {"admitted": {}, **entries})):
            return f"{base} {extra.get('words')}"
        return base

    def has_account(v, name: str) -> bool:
        states = {st.get("state"): st for st in answers.get("C-1") or [] if isinstance(st, dict)}
        owner = next((st.get("object_owner") for st in states.values() if st.get("object_owner")), None)
        key = next((word(f) for f, d in ((states.get(owner) or {}).get("fields") or {}).items()
                    if isinstance(d, dict) and d.get("unique_within") == "the service"), None)
        held = False
        for e in v.get("after") or []:
            c = made.get(e) or {}
            op = ops.get(c.get("when")) or {}
            touched = (op.get("affects") or {}).get(owner)
            change = touched.get("change") if isinstance(touched, dict) else None
            # an operation that names its caller's account and creates it makes the caller's own (K8)
            if opens_account(c.get("when")) and caller_of(c) == name and not str(c.get("then")).startswith("refused"):
                held = True
            for k, x in (c.get("request") or {}).items():
                if str(x) != name:
                    continue
                d = (op.get("inputs") or {}).get(k)
                # a delete that finds the account by its key field removes it (I2)
                if change == "deleted" and isinstance(d, dict) and d.get("by") is not None and word(d["by"]) == key:
                    held = False
                elif change != "deleted" and owner in (op.get("affects") or {}) and word(k) == key:
                    held = True
        return held

    def opens_account(name) -> bool:
        """True when an operation names its caller's account and creates it, so it admits a caller who
        has none yet."""
        owners = {st.get("object_owner") for st in answers.get("C-1") or [] if isinstance(st, dict) and st.get("object_owner")}
        made_by = (ops.get(name) or {}).get("affects") or {}
        return (auth.get(name) or {}).get("account") is True and any(isinstance(made_by.get(o), dict) and made_by[o].get("from") is None for o in owners)

    def stop(v, drop=None):
        """Where a case's request stops, in the runtime's order, or ("passes", None)."""
        outside = {o.get("operation") for o in answers.get("C-6") or []}
        if v.get("given") and not answers.get("C-1") and v["when"] not in outside:
            return "passes", None  # RI-2 runs it against a planted defect (ledger_to_run_cases.py, check 5)
        entries = entries_of(v)
        a = auth.get(v["when"])
        actor = {"name": caller_of(v)}
        if a and drop != "the authorization" and not cl.truth(value(a.get("when", "true"), {"admitted": {}, "actor": actor})):
            return "the authorization", a.get("refuses_with")
        # an operation that names its caller's account refuses a caller no account holds: the
        # account is the state that owns others, found by its one field unique within the service
        if a and a.get("account") is True and not opens_account(v["when"]) and drop != "the authorization" and not has_account(v, actor["name"]):
            return "the authorization", a.get("refuses_with")
        for ru in rules:
            r = ru["value"]
            if r.get("applies_to") == v["when"] and ru["id"] != drop and not cl.truth(value(r.get("holds"), {"admitted": {}, **entries})):
                return ru["id"], r.get("refuses_with")
        # the state step's guard, after the rules, as the runtime runs it
        if a and a.get("guard") and drop != "the authorization":
            records = {word(k): record_of(v, str(x)) for k, x in (v.get("request") or {}).items() if str(x).startswith("@")}
            if not cl.truth(value(a["guard"], {"admitted": {}, "actor": actor, **records})):
                return "the authorization", a.get("refuses_with")
        return "passes", None

    def wrong_of(v, stopped, message):
        then = str(v.get("then"))
        shown = (v.get("shows") or {}).get("message")
        if then == "refused":
            if stopped == "passes":
                return "it ends in `refused`, and every rule passes"
            if shown != message:
                return f"{stopped} stops it with {message!r}, and the case shows {shown!r} under `shows.message`"
        elif stopped != "passes":
            return f"it ends in `{then}`, and {stopped} stops it first, with {message!r}"
        elif "message" in (v.get("shows") or {}) and said(v, then) not in (None, shown):
            return f"`{then}` says {said(v, then)!r} (B-6), and the case shows {shown!r}"
        return None

    lines = ["| Case | Outcome | Stopped by | Agrees |", "| --- | --- | --- | --- |"]
    ran = []
    for b in blocks:
        if b["prefix"] != "RN":
            continue
        v = b["value"]
        if v.get("when") not in ops:
            continue  # check_cases names it
        try:
            stopped, message = stop(v)
        except cl.Fault as e:
            rep.problem("run", f"{b['id']}: RI-2's condition language cannot judge it: {e}")
            continue
        wrong = wrong_of(v, stopped, message)
        if wrong:
            rep.problem("run", f"{b['id']}: {wrong} (D-39)")
        if "O-5" in b["feeds"]:
            ran.append((b, stopped))
        lines.append(f"| {b['id']} | {v.get('then')} | {stopped} | {'**no**' if wrong else 'yes'} |")

    # the coverage law, as RI-2's case generator applies it
    lines += ["", "| Check | Refuses | Passes | Removing it changes |", "| --- | --- | --- | --- |"]
    for name in ops:
        mine = [(b, st) for b, st in ran if b["value"]["when"] == name]
        checks = ([("the authorization", f"{name}: the authorization")] if name in auth else []) + \
                 [(ru["id"], ru["id"]) for ru in rules if ru["value"].get("applies_to") == name]
        for drop, label in checks:
            refused = [b["id"] for b, st in mine if st == drop]
            passed = [b["id"] for b, st in mine if st != drop]
            changed = [b["id"] for b, _ in mine if wrong_of(b["value"], *stop(b["value"], drop))]
            for none, what in ((refused, "no case RI-2 runs refuses under it"), (passed, "no case RI-2 runs passes it"),
                               (changed, "removing it changes no case RI-2 runs")):
                if not none:
                    rep.problem("coverage", f"{label}: {what} (D-47)")
            lines.append(f"| {label} | {', '.join(refused) or '**none**'} | {len(passed)} cases | "
                         f"{', '.join(changed) or '**none**'} |")
    return lines


def check_after(answers: dict, blocks: list[dict], rep: Report):
    """D-47, fix e: `after` names the cases whose requests reach a case's starting state, in order.
    Each is a case RI-2 runs that ends in its operation's success outcome, and names its own earlier
    cases first. A case that names another run case in `given` names it in `after`."""
    ops = {o["operation"]: o for o in answers.get("O-1") or []}
    runs = {b["id"]: b for b in blocks if b["prefix"] == "RN" and "O-5" in b["feeds"]}
    cases = {b["id"]: b for b in blocks if b["prefix"] == "RN"}
    for b in blocks:
        if b["prefix"] == "AC" and "sample_name" not in b["value"]:
            rep.problem("cases", f"{b['id']}: no `sample_name`, the person who calls in run cases (D-47)")
    for bid, b in cases.items():
        v = b["value"]
        after = v.get("after") or []
        if not isinstance(after, list):
            rep.problem("cases", f"{bid}: `after` is not a list of run case ids (D-47)")
            continue
        for i, e in enumerate(after):
            if e == bid or e not in runs:
                rep.problem("cases", f"{bid}: after names {e}, which is not another run case that RI-2 runs (D-47)")
                continue
            ev = runs[e]["value"]
            acts = [o for o in (ops.get(ev.get("when")) or {}).get("outcomes") or [] if not str(o).startswith(("refused", "no change"))]
            if acts != [ev.get("then")]:
                rep.problem("cases", f"{bid}: after names {e}, which ends in `{ev.get('then')}`, not its operation's one success outcome (D-47)")
            missing = [x for x in (ev.get("after") or []) if x not in after[:i]]
            if missing:
                rep.problem("cases", f"{bid}: after names {e} before {', '.join(missing)}, which {e} runs after (D-47)")
        if "O-5" in b["feeds"]:
            named = [x for x in re.findall(r"\bRN-\d+\b", str(v.get("given") or "")) if x not in after]
            if named:
                rep.problem("cases", f"{bid}: given names {', '.join(named)}, and after does not (D-47)")


def check_extension(cr_file: Path, own: list[dict], cr: int, project, ledger, rep: Report) -> list[str]:
    """What this CR adds and replaces, against the full package before it (D57). A CR holds only
    its change, so an element it leaves out stays as it was."""
    if cr == 0:
        return ["Genesis: no change comes before `CR_0`, so there is nothing to compare."]
    old = {b["id"]: b for b in project.compose(cr_file, ledger, cr - 1)}
    lines = []
    for b in own:
        if b["id"] not in old:
            lines.append(f"- added: {b['id']}, {b['title']}")
        elif b["value"] == old[b["id"]]["value"] and b["feeds"] == old[b["id"]]["feeds"] and b["label"] == old[b["id"]]["label"]:
            rep.notice("extension", f"{b['id']} restates CR_{old[b['id']]['since']}'s element unchanged: leave it out")
        else:
            lines.append(f"- replaced: {b['id']}, {b['title']}")
    return lines or ["No element was added or replaced."]


def check_projection(project_mod, cr_file: Path, ri2: Path, rep: Report) -> list[str]:
    """Project the CR again into a temporary folder, and compare it with the committed projection.
    The committed copy in the domain's `dossier/` is the only one kept."""
    with tempfile.TemporaryDirectory() as t:
        return projection_against(project_mod, cr_file, ri2, Path(t), rep)


def projection_against(project_mod, cr_file: Path, ri2: Path, out: Path, rep: Report) -> list[str]:
    transformation = ri2 / "pgc-ri2-transformation"
    try:
        code = project_mod.run(cr_file, transformation, out)
    except project_mod.FormatError as e:
        rep.problem("projection", f"package_to_ledger.py refuses the package: {e}")
        return []
    if code != 0:
        rep.problem("projection", "package_to_ledger.py did not write the ledger")
        return []
    cr = project_mod.change_of(cr_file)
    name = project_mod.CR_FILE.fullmatch(cr_file.name).group(2)
    led, dec = out / f"CR_{cr}_FULL_DOMAIN_LEDGER_{name}.md", out / f"DOMAIN_DECISIONS_{name}.md"
    contracts = sorted((ri2 / "pgc-ri2-platforms" / "registry" / "platform-policy" / "KIND_CONTRACT").glob("PPKC_*.md"))
    cmd = [sys.executable, "-I", str(transformation / "tools" / "ledger" / "check_ledger.py"), "check",
           str(transformation / "catalogs" / "DOMAIN_LEDGER_TEMPLATE.md"), str(led), str(dec),
           "--laws", *map(str, contracts), str(transformation / "catalogs" / "DOMAIN_LEDGER_LAWS.md")]
    run = subprocess.run(cmd, capture_output=True, text=True)
    if run.returncode != 0 and run.stdout.strip():
        rep.problem("projection", "RI-2's ledger check reports findings; see the projection section")
    elif run.returncode != 0:  # D-36: a check that stops without a finding says why
        why = (run.stderr.strip().splitlines() or ["no output"])[-1]
        rep.problem("projection", f"RI-2's ledger check stopped with exit {run.returncode} and no finding: {why}")
    lines = [f"RI-2's ledger check, with {len(contracts)} kind contracts and the ledger laws, exits "
             f"{run.returncode}.", "", "```text", run.stdout.strip(), "```"]
    dossier, verification = project_mod.placed(cr_file)
    # a CR with a later one beside it: the decision log has grown since, so its slice at this change
    # must equal the projection; the case requests belong to the latest change (D57)
    # the committed manifest lists this CR's files as the projection names them (D62)
    m = project_mod.manifest_module()
    try:
        listed = m.read(dossier)["changes"]
        entry = listed[cr] if cr < len(listed) else None
    except m.ManifestError as e:
        listed, entry = [], None
        rep.problem("projection", f"the dossier's manifest: {e}")
    want = {"cr": cr, "request": cr_file.resolve().relative_to(dossier.resolve()).as_posix(), "ledger": led.name}
    if cr:
        want["diff"] = f"CR_{cr}_DIFF_{name}.md"
    # the owner's approval sits beside the projection's entry, and the build checks it
    if listed and {k: v for k, v in (entry or {}).items() if k != "approval"} != want:
        rep.problem("projection", f"the manifest lists CR_{cr} as {entry}, and the projection gives {want}: run package_to_ledger.py")
    later = cr + 1 < len(listed)
    ledger = project_mod.load_ledger_module(transformation)
    stale = []
    for made in sorted(out.glob("*.md")):
        if made.name.startswith("CHECK_REPORT_") or (later and made.name.startswith("CASE_REQUESTS_")):
            continue
        kept = (verification if made.name.startswith("CASE_REQUESTS_") else dossier) / made.name
        if made.name.startswith("DOMAIN_DECISIONS_") and kept.is_file():
            if ledger.decisions_at(kept, cr) != made.read_text():
                stale.append(made.name)
                rep.problem("projection", f"the committed {made.name}, as it stood at CR_{cr}, differs from the projection: run package_to_ledger.py")
            continue
        if not kept.is_file() or kept.read_bytes() != made.read_bytes():
            stale.append(made.name)
            rep.problem("projection", f"the committed {made.name} differs from the projection: run package_to_ledger.py")
    lines += ["", f"The committed projection: {'differs in ' + ', '.join(stale) if stale else 'equals the projection'}."]
    if run.stderr.strip():
        lines += ["", "Its error output:", "", "```text", run.stderr.strip(), "```"]
    return lines


def check_diagrams(cr_file: Path, blocks: list[dict], here: Path, rep: Report):
    """PF-7: the committed diagrams are exactly what draw_diagrams.py draws from the blocks."""
    draw = load("draw_diagrams", here / "draw_diagrams.py")
    expected = draw.render(blocks)
    diagrams = cr_file.parent / "diagrams"
    if not diagrams.is_dir():
        rep.problem("diagrams", "no diagrams/: run draw_diagrams.py, and commit what it writes")
        return
    for name, text in expected.items():
        f = diagrams / name
        if not f.is_file():
            rep.problem("diagrams", f"diagrams/{name} is missing: run draw_diagrams.py")
        elif f.read_text() != text:
            rep.problem("diagrams", f"diagrams/{name} differs from what draw_diagrams.py draws: it is stale or edited by hand")
    for f in sorted(diagrams.iterdir()):
        if f.name not in expected and f.name != ".DS_Store":
            rep.problem("diagrams", f"diagrams/{f.name} is not a diagram draw_diagrams.py draws")


def package_digest(blocks: list[dict]) -> str:
    data = [[b["id"], b["feeds"], b["from"], b["label"], b["since"], b["value"]] for b in blocks]
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
                          .encode("utf-8")).hexdigest()


# ---------- the report ----------

def run(cr_file: Path, ri2: Path, out: Path) -> int:
    here = Path(__file__).resolve().parent
    project = load("package_to_ledger", here / "package_to_ledger.py")
    ledger = project.load_ledger_module(ri2 / "pgc-ri2-transformation")
    template = ledger.questions(ri2 / "pgc-ri2-transformation" / "catalogs" / "DOMAIN_LEDGER_TEMPLATE.md")
    try:
        cr = project.change_of(cr_file)
    except project.FormatError as e:
        print(f"refused: {e}")
        return 1
    rep = Report()
    generate = load("cr_to_package", here / "cr_to_package.py")
    try:
        _, blocks = generate.generate(cr_file, ri2 / "pgc-ri2-transformation", project)
        answers, _ = project.project(blocks, template)
    except project.FormatError as e:
        print(f"refused: {e}")
        return 1
    domain = next(b["value"]["name"] for b in blocks if b["id"] == "DN-1")
    sections = cr_sections(cr_file)
    lines = cr_lines(cr_file.read_text(), here)

    check_format(blocks, cr, rep)
    check_unfilled(blocks, rep)
    check_rules_of_form(blocks, rep)
    own = project.read_blocks(cr_file, ledger) if cr else blocks
    reached = check_trace(blocks, lines, sections, answers, rep, own)
    matrix = check_states(answers, blocks, rep)
    check_cases(answers, blocks, rep)
    check_after(answers, blocks, rep)
    runs = check_run(answers, blocks, ri2, rep)
    extension = check_extension(cr_file, own, cr, project, ledger, rep)
    projection = check_projection(project, cr_file, ri2, rep)
    check_diagrams(cr_file, blocks, here, rep)

    labels: dict[str, list[str]] = {}
    for b in blocks:
        labels.setdefault(b["label"], []).append(b["id"])
    only = [b for b in blocks if not b["feeds"]]

    name = domain.upper()
    r = [f"# Check Report · `{domain}` · `CR_{cr}`", "",
         "Written by `check_cr.py`. The owner accepts the package with this report. It holds no time: the",
         "same package always gives the same report.", "",
         "| Package | Digest | Blocks | Problems | Notices |", "| --- | --- | --- | --- | --- |",
         f"| `cr_{cr}/package.yaml` | `{package_digest(blocks)[:16]}…` | {len(blocks)} | "
         f"{len(rep.problems)} | {len(rep.notices)} |", "",
         "## Problems", ""]
    r += [f"- **{a}:** {w}" for a, w in rep.problems] or ["None."]
    r += ["", "## Notices", ""]
    r += [f"- **{a}:** {w}" for a, w in rep.notices] or ["None."]
    r += ["", "## Trace: the CR to the package", "",
          "| Answer | Blocks |", "| --- | --- |"]
    r += [f"| {q} | {', '.join(ids) if ids else '**none**'} |" for q, ids in reached.items()]
    r += ["", "The check also matches each Q10 example to one run case, each Q6 term to a TM element, each",
          "Q4 status and field to a workflow card, and each Q8 name to the element that gives it.", "",
          "## The state-by-event matrix", ""] + matrix
    r += ["## The run cases, run", "",
          "Each case runs through its operation's authorization and rules, in RI-2's order, with RI-2's own",
          "condition language. A case a rule stops shows that rule's message (D-39). Then RI-2's coverage",
          "law, over the cases RI-2 runs: each check refuses one, passes another, and removing it changes one",
          "(D-47).", ""] + runs + [""]
    r += ["## Labels", "", "| Label | Blocks |", "| --- | --- |"]
    r += [f"| `{l}` | {len(ids)}: {', '.join(ids)} |" for l, ids in sorted(labels.items())]
    r += ["", "Every `accepted default` and `popular choice` is the analyst's proposal that the owner "
          "confirmed. The owner reviews them here.", "",
          "## Package-only blocks", "", "RI-2 has no question for these yet (design 4b).", ""]
    r += [f"- {b['id']}, {b['title']}" for b in only] or ["None."]
    r += ["", "## The extension test", ""] + extension
    r += ["", "## The projection", ""] + projection
    r += ["", "## Decision register and trace (P10)", "",
          "| Block | Title | Label | From | Feeds | Since |", "| --- | --- | --- | --- | --- | --- |"]
    r += [f"| {b['id']} | {b['title']} | `{b['label']}` | {b['from']} | {', '.join(b['feeds']) or 'none'} | "
          f"CR_{b['since']} |" for b in blocks]
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"CHECK_REPORT_CR_{cr}_{name}.md"
    path.write_text("\n".join(r) + "\n")
    print(f"wrote {path.name}: {len(blocks)} blocks, {len(rep.problems)} problems, {len(rep.notices)} notices; "
          f"package digest {package_digest(blocks)}")
    for a, w in rep.problems:
        print(f"  problem  {a}: {w}")
    return 1 if rep.problems else 0


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__.split("\n\n")[1])
        return 2
    try:
        return run(Path(argv[1]).resolve(), Path(argv[2]).expanduser().resolve(), Path(argv[3]).resolve())
    except Exception as e:  # noqa: BLE001 — a crash is the tool's defect, never the package's
        print(f"refused: check_cr.py stopped on a defect of its own: {type(e).__name__}: {e}")
        return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv))
