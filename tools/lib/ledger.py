"""The ledger library: it reads the ledger of a platform or a federation, its template and its decision log
(`doc/DOSSIER_PROCESS.md`), checks them, and applies and rebases a change request. Two commands use
it: `ledger/check_ledger.py` (check, complete, next, digest, rebase) and `ledger/diff_to_ledger.py`. Its reader of
YAML and its digest serve every other tool too.

`check` reads the three files and reports every finding, then the ledger's state:

- template: the ledger declares the template it answers, and asks exactly that template's
  questions, with the same fact, field and option lines;
- shape: each answer fits its question's mark (`value`, `one`, `many` or `open`), names only its
  fields, and chooses only listed options, in the template's order;
- requires: every question an answered question requires is answered, and every `when` rule holds;
- decisions: every answer has an `explicit` or `carried` entry in the log, matched by question and
  digest. An entry's `origin` is one of `designer_supplied`, `designer_confirmed_translation`,
  `pgc_constraint` or `baseline_fact`, and the summary counts the entries with none.

It exits 0 when it finds nothing, and 1 otherwise. It writes nothing. `complete` also refuses an answer nobody has decided.

`next` tells a worker where the ledger stands: the first unanswered question and its stage, the
parked items that wait for it, the unplaced items, and how many findings `check` reports. The
dossier is the only state, so any worker can start a session from it.

`apply` applies change request `n`, `CR_<n>_DIFF_<NAME>.md`, to the full ledger of change request
`n - 1`, and writes `CR_<n>_FULL_…`. The change request's header names the ledger and the change
request number, then on the next line the SHA-256 of the full ledger it applies to and the snapshot
it builds on: ``predecessor: `<digest>` · baseline `<identity>` ``. It holds each question it
changes whole: the heading, fact and field lines exactly as the ledger asks them, and the complete
new answer. The full ledger it writes names what it merges, the predecessor's digest and the change
request's, on the line after its header. `apply` refuses a change request whose ledger, number or
predecessor differs, or that asks a question differently.

`rebase` points a change request at the full ledger before it and at the manifest version before it.
A platform change re-identifies every snapshot, so a change request drafted before it names a
baseline that no longer exists. Only the header line changes, never an answer.

`digest` prints the digest of one answer, or of one item of a list answer, for a log entry. A
digest is the SHA-256 of the answer's canonical form: JSON with sorted keys and no whitespace.

The ledger's YAML is a small subset: block mappings and lists, flow `[...]` and `{...}`, quoted
strings, `>-` folded text, `~`, whole numbers, `true` and `false`. Keys may contain spaces. The tool
uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]

# ---------- the reader ----------

KEY = re.compile(r"^([^:\[\]{}\"'#][^:\[\]{}\"']*?):(?: (.*)|)$")


def split_flow(s: str) -> list[str]:
    parts, depth, cur, quote = [], 0, "", None
    for ch in s:
        if quote:
            cur += ch
            if ch == quote:
                quote = None
            continue
        if ch in "\"'" and (not cur.strip() or cur.rstrip().endswith(":")):
            # a quote opens only where a value starts, as in YAML: "Carol's" is plain text
            quote = ch
        elif ch in "[{":
            depth += 1
        elif ch in "]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur.strip())
    return parts


def scalar(s: str):
    s = s.strip()
    if s.startswith("[") and s.endswith("]"):
        return [scalar(p) for p in split_flow(s[1:-1])]
    if s.startswith("{") and s.endswith("}"):
        out = {}
        for p in split_flow(s[1:-1]):
            k, _, v = p.partition(":")
            out[k.strip()] = scalar(v)
        return out
    if len(s) >= 2 and s[0] == s[-1] == '"':
        return s[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(s) >= 2 and s[0] == s[-1] == "'":
        return s[1:-1].replace("''", "'")
    if s in ("~", "null", ""):
        return None
    if s in ("true", "false"):
        return s == "true"
    if re.fullmatch(r"-?(0|[1-9]\d*)", s):
        return int(s)
    return s


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def folded(lines: list[str], i: int, indent: int) -> tuple[str, int]:
    """Read a `>-` block: the lines indented past `indent`, joined by single spaces."""
    words = []
    while i < len(lines) and indent_of(lines[i]) > indent:
        words.append(lines[i].strip())
        i += 1
    return " ".join(words), i


def value_after(rest: str, lines: list[str], i: int, indent: int):
    """The value after `key:` on line i-1. Returns the value and the next line."""
    if rest is None or rest.strip() == "":
        if i < len(lines) and indent_of(lines[i]) > indent:
            return parse(lines, i, indent_of(lines[i]))
        if i < len(lines) and indent_of(lines[i]) == indent and lines[i].lstrip().startswith("- "):
            return parse(lines, i, indent)
        return None, i
    if rest.strip() == ">-":
        return folded(lines, i, indent)
    return scalar(rest), i


def parse(lines: list[str], i: int, indent: int):
    if lines[i].startswith(" " * indent + "- "):
        out = []
        while i < len(lines) and indent_of(lines[i]) == indent and lines[i].lstrip().startswith("- "):
            rest = lines[i][indent + 2:]
            if KEY.match(rest) and not rest.startswith(("[", "{", '"', "'")):
                lines[i] = " " * (indent + 2) + rest
                item, i = parse(lines, i, indent + 2)
                out.append(item)
            elif rest.strip() == ">-":
                text, i = folded(lines, i + 1, indent)
                out.append(text)
            else:
                out.append(scalar(rest))
                i += 1
        return out, i
    out = {}
    while i < len(lines):
        line = lines[i]
        ind = indent_of(line)
        if ind < indent or (ind == indent and line.lstrip().startswith("- ") and out):
            break
        if ind > indent:
            raise ValueError(f"bad indent: {line!r}")
        m = KEY.match(line.strip())
        if not m:
            raise ValueError(f"not a key: {line!r}")
        key = m.group(1).strip()
        if key in out:
            raise ValueError(f"duplicate key {key!r}")
        out[key], i = value_after(m.group(2), lines, i + 1, indent)
    return out, i


def read_yaml(text: str):
    lines = [l for l in text.splitlines() if l.strip()]
    if len(lines) == 1 and not KEY.match(lines[0].strip()) and not lines[0].startswith("- "):
        return scalar(lines[0])
    return parse(lines, 0, 0)[0]


def digest(value) -> str:
    data = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


# ---------- the ledger's questions ----------

HEADING = re.compile(r"^#{3,4} ([A-Z]\d*-\d+) · (?:([a-z_]+) · )?(.+)$")
MARK = re.compile(r"^`(value|one|many|open)`")
SECTION = re.compile(r"^#{2,4} (?![A-Z]\d*-\d+ · )(.+)$")
HEADER = re.compile(r"^identity: `([^`]+)` · template `([^`]+)` · cr (\d+)$", re.M)


def header(path: Path) -> dict:
    """The ledger's identity, the template it answers, and the change request it stands at."""
    m = HEADER.search(path.read_text())
    if not m:
        return {}
    return {"identity": m.group(1), "template": m.group(2), "cr": int(m.group(3))}


def template_identity(path: Path) -> str | None:
    m = re.search(r"^identity: `([^`]+)`", path.read_text(), re.M)
    return m.group(1) if m else None


def options_of(spec: str):
    """The options a `one` or `many` question lists: a list, or a mapping of group to list."""
    if not spec.startswith("options: "):
        return None
    body = spec[len("options: "):]
    groups = [g.strip() for g in body.split("; ")]
    if len(groups) > 1:
        out = {}
        for g in groups:
            name, _, rest = g.partition(": ")
            out[name] = [o.strip() for o in rest.split(" · ")]
        return out
    return [o.strip() for o in body.split(" · ")]


def facts_of(fact: str) -> dict:
    """The facts a question's fact line declares: what it requires, whether it is configuration,
    and its coherence rule."""
    out = {"requires": [], "configuration": False, "when": None, "seeds": []}
    for part in [p.strip() for p in fact.split(" · ")[1:]]:
        if part.startswith("requires "):
            out["requires"] = [r.strip() for r in part[len("requires "):].split(",")]
        elif part == "configuration":
            out["configuration"] = True
        elif part.startswith("when "):
            out["when"] = part[len("when "):].strip("`")
        elif part.startswith("seeds "):
            out["seeds"] = re.findall(r"\b[A-Z]{4}\b", part.replace("`", ""))
    return out


DEFECT = "stopped on a defect of its own"


def guarded(tool: str, fn, *args) -> int:
    """Run a tool. A crash is the tool's defect, never the designer's. The tool then refuses with one
    sentence that names itself and the error, and gives exit status 3, so the build names a
    generator as the cause."""
    try:
        return fn(*args)
    except SystemExit:
        raise
    except Exception as e:  # noqa: BLE001 — every crash becomes one refusal that names the tool
        print(f"refused: {tool} {DEFECT}: {type(e).__name__}: {e}. Fix the tool; the ledger is not the cause.")
        return 3


def put(path: Path, text: str) -> None:
    """Write one generated file of a platform. Builds run side by side over one platform folder, and all
    give the same bytes. A file that already holds them stays as it is. Any other is written beside its
    place and moved there, so no reader ever sees half a file."""
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(f".{os.getpid()}_{path.name}")
    part.write_text(text, encoding="utf-8")
    os.replace(part, path)


def questions(path: Path) -> dict:
    """Each question: its heading, fact line, field line, field names, options, facts, section and
    answer, in the order the file asks them."""
    text = re.sub(r"^````.*?^````$", "", path.read_text(), flags=re.S | re.M)
    out = {}
    section = ""
    parts = re.split(r"^(?=#{3,4} [A-Z]\d*-\d+ · )", text, flags=re.M)
    for line in parts[0].splitlines():
        m = SECTION.match(line)
        if m:
            section = m.group(1)
    for part in parts[1:]:
        lines = part.splitlines()
        m = HEADING.match(lines[0])
        if not m:
            continue
        qid, name, asks = m.group(1), m.group(2), m.group(3)
        fact = lines[1] if len(lines) > 1 else ""
        spec = lines[2] if len(lines) > 2 else ""
        block = re.search(r"^```yaml\n(.*?)^```", part, re.S | re.M)
        names = re.findall(r"`([^`]+)`", spec.split(". ")[0])
        mark = MARK.match(fact)
        out[qid] = {
            "name": name, "asks": asks, "heading": lines[0], "fact": fact, "spec": spec,
            "mark": mark.group(1) if mark else None, "fields": names, "options": options_of(spec),
            "facts": facts_of(fact), "section": section,
            "raw": block.group(1) if block else None,
        }
        after = part[block.end():] if block else ""
        for line in after.splitlines():
            m2 = SECTION.match(line)
            if m2:
                section = m2.group(1)
    return out


def items_of(q: dict) -> list:
    """The confirmable units of an answer: the whole answer, or each item of a list of answers in
    the `fields` shape. A choice among listed options is confirmed whole."""
    a = q["answer"]
    if a is None:
        return []
    if q["mark"] == "many" and q.get("options") is None:
        return list(a)
    return [a]


def chosen(q: dict) -> list:
    """The options a `one` or `many` answer chooses, as a flat list."""
    a = q.get("answer")
    if a is None:
        return []
    if isinstance(a, dict):
        return [o for v in a.values() for o in (v or [])]
    return a if isinstance(a, list) else [a]


# ---------- the checks ----------

def options_shape(mark: str, a, opts) -> list[str]:
    """What is wrong with a choice among listed options."""
    if isinstance(opts, dict):
        if not isinstance(a, dict) or set(a) - set(opts):
            return [f"the answer is a mapping of {sorted(opts)} to lists of their options"]
        return [w for g, picked in a.items() for w in options_shape("many", picked, opts[g])]
    if mark == "one":
        return [] if isinstance(a, str) and a in opts else [f"a `one` answer is exactly one of: {' · '.join(opts)}"]
    if not isinstance(a, list):
        return ["a `many` answer is a list of the listed options, or [] for none"]
    wrong = [x for x in a if x not in opts]
    if wrong:
        return [f"{x!r} is not one of the listed options" for x in wrong]
    if a != [o for o in opts if o in a]:
        return ["a `many` answer lists its options in the template's order"]
    return []


def check(template: Path, ledger: Path, decisions: Path, complete: bool = False) -> int:
    """Every finding in the ledger. With `complete`, an answer nobody has decided is a finding too:
    whatever builds from the ledger asks for that, so no open answer reaches an artifact (TR-17)."""
    found: list[tuple[str, str, str]] = []
    t, l = questions(template), questions(ledger)
    head, tid = header(ledger), template_identity(template)
    if not head:
        found.append(("template", "header", "the ledger declares no `identity: … · template … · cr <n>` line"))
    elif head["template"] != tid:
        found.append(("template", "header", f"the ledger answers {head['template']}, and the template given is {tid}"))

    # template
    for qid, tq in t.items():
        lq = l.get(qid)
        if not lq:
            found.append(("template", qid, "the ledger leaves out this question"))
            continue
        for part in ("heading", "fact", "spec"):
            if tq[part] != lq[part]:
                found.append(("template", qid, f"the {part} line differs from the template's"))
    for qid in l:
        if qid not in t:
            found.append(("template", qid, "the template has no such question"))

    # shape
    for qid, q in l.items():
        try:
            q["answer"] = read_yaml(q["raw"]) if q["raw"] is not None else None
        except ValueError as e:
            found.append(("shape", qid, f"the answer does not parse: {e}"))
            q["answer"] = None
            continue
        a, allowed = q["answer"], set(t.get(qid, q)["fields"])
        if a is None:
            continue
        opts = t.get(qid, q)["options"]
        if opts is not None:
            for what in options_shape(q["mark"], a, opts):
                found.append(("shape", qid, what))
            continue
        if q["mark"] == "open":
            if not (isinstance(a, list) and all(isinstance(x, str) for x in a)):
                found.append(("shape", qid, "an `open` answer is a list of needs, or [] for none"))
            continue
        if q["mark"] == "many":
            if not isinstance(a, list):
                found.append(("shape", qid, "a `many` answer is a list, or [] for none"))
                continue
            for n, item in enumerate(a, 1):
                if not isinstance(item, dict):
                    found.append(("shape", qid, f"item {n} is not a mapping"))
                    continue
                for k in item:
                    if k not in allowed:
                        found.append(("shape", qid, f"item {n} names {k!r}, which the question does not define"))
        elif q["mark"] == "one":
            if not (isinstance(a, dict) and len(a) == 1 and next(iter(a)) in allowed):
                found.append(("shape", qid, f"a `one` answer is exactly one of {sorted(allowed)}"))
        elif q["mark"] == "value":
            if not isinstance(a, dict):
                found.append(("shape", qid, "a `value` answer is a mapping"))
            else:
                for k in a:
                    if k not in allowed:
                        found.append(("shape", qid, f"names {k!r}, which the question does not define"))

    def answer(qid):
        a = l.get(qid, {}).get("answer")
        return a if isinstance(a, list) else []

    # requires and when
    given = {qid: q.get("answer") for qid, q in l.items()}
    for qid, q in l.items():
        if given.get(qid) is None:
            continue
        for r in t.get(qid, q)["facts"]["requires"]:
            if r not in l:
                found.append(("requires", qid, f"requires {r}, which the template does not ask"))
            elif given.get(r) is None:
                found.append(("requires", qid, f"requires {r}, which is unanswered"))
        rule = t.get(qid, q)["facts"]["when"]
        if rule:
            import condition_language as cl
            try:
                cl._steps[0] = 0
                holds = cl.truth(cl.evaluate(cl.parse(rule), {"answer": given}, cl.helpers({})))
            except Exception as e:  # a fault never passes a rule
                found.append(("requires", qid, f"the rule `{rule}` faults: {e}"))
                continue
            if not holds:
                found.append(("requires", qid, f"the answers break the rule `{rule}`"))

    # decisions
    log = read_yaml(re.search(r"^```yaml\n(.*?)^```", decisions.read_text(), re.S | re.M).group(1))
    confirmed = {(e.get("question"), e.get("answer_digest")) for e in log
                 if isinstance(e, dict) and e.get("confirmation") in ("explicit", "carried")}
    origins = ("designer_supplied", "designer_confirmed_translation", "pgc_constraint", "baseline_fact")
    no_origin = 0
    for n, e in enumerate(log if isinstance(log, list) else [], 1):
        if not isinstance(e, dict) or "origin" not in e:
            no_origin += 1
        elif e["origin"] not in origins:
            found.append(("decisions", str(e.get("question")), f"entry {n} has origin {e['origin']!r}, which is not one of {', '.join(origins)}"))
    unconfirmed = 0
    for qid, q in l.items():
        if qid.startswith("X-"):
            continue
        for n, item in enumerate(items_of(q), 1):
            if (qid, digest(item)) not in confirmed:
                unconfirmed += 1
                where = f"item {n}" if q["mark"] == "many" else "the answer"
                found.append(("decisions", qid, f"{where} has no confirmed entry ({digest(item)[:12]}…)"))

    # what nobody has decided yet
    asked = [qid for qid in l if not qid.startswith("X-")]
    unanswered = [qid for qid in asked if l[qid].get("answer") is None]
    opened, parked, unplaced = answer("X-1"), answer("X-2"), answer("X-3")
    if complete:
        found += [("undecided", qid, "nobody has answered it") for qid in unanswered]
        found += [("undecided", str(qid), f"it waits on an open question: {o.get('asks')}") for o in opened for qid in o.get("blocks") or []]

    # report
    for kind in ("template", "shape", "requires", "decisions", *(["undecided"] if complete else [])):
        rows = [f for f in found if f[0] == kind]
        print(f"{kind}: {len(rows)} finding{'s' if len(rows) != 1 else ''}")
        seen: dict = {}
        for _, qid, what in rows:
            seen[(qid, what)] = seen.get((qid, what), 0) + 1
        for (qid, what), n in seen.items():
            print(f"  {qid}  {what}{f'  (x{n})' if n > 1 else ''}")
    print()
    print(f"ledger: {len(asked) - len(unanswered)} of {len(asked)} questions answered"
          f"{' (unanswered: ' + ', '.join(unanswered) + ')' if unanswered else ''}")
    print(f"open: {len(opened)}, parked: {len(parked)}, unplaced: {len(unplaced)}, log entries: {len(log)}, unconfirmed answers: {unconfirmed}, entries with no origin: {no_origin}")
    for o in opened:
        print(f"  open, blocks {', '.join(map(str, o.get('blocks') or []))}: {o.get('asks')}")
    return 1 if found else 0


def next_step(template: Path, ledger: Path, decisions: Path) -> int:
    """Where the ledger stands, for the worker who starts the next session."""
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code = check(template, ledger, decisions)
    findings = sum(int(m.group(1)) for m in re.finditer(r"^\w+: (\d+) finding", out.getvalue(), re.M))
    l = questions(ledger)
    for q in l.values():
        try:
            q["answer"] = read_yaml(q["raw"]) if q["raw"] is not None else None
        except ValueError:
            q["answer"] = None
    first = next((qid for qid, q in l.items() if not qid.startswith("X-") and q["answer"] is None), None)
    parked = [i for i in (l.get("X-2", {}).get("answer") or []) if isinstance(i, dict)]
    unplaced = [i for i in (l.get("X-3", {}).get("answer") or []) if isinstance(i, dict)]
    if first:
        q = l[first]
        print(f"next: {first} · {q['asks']}")
        print(f"stage: {q['section']}")
        for i in parked:
            if i.get("for") == first:
                print(f"parked for it: {i.get('said')}")
    else:
        print("next: every question is answered")
    for i in unplaced:
        print(f"unplaced, for the template steward: {i.get('said')}")
    print(f"findings: {findings}{' (run check to read them)' if findings else ''}")
    return code


DIFF = re.compile(r"^predecessor: `([0-9a-f]{64})` · baseline `([0-9a-f]{64})`$", re.M)


def diff_of(path: Path) -> dict:
    """A change request's header: the ledger it changes, the digest of the full ledger it applies
    to, and the snapshot it builds on."""
    h, m = header(path), DIFF.search(path.read_text())
    if not h or not m:
        raise SystemExit(f"refused: {path.name} names no ledger, predecessor and baseline in its header")
    return h | {"predecessor": m.group(1), "baseline": m.group(2)}


def apply(ledger: Path, change: Path, out: Path) -> int:
    """Apply one change request to the full ledger before it, and write the full ledger after it.
    The change holds whole questions, each with its heading, fact and field lines as the ledger asks
    them, and the complete new answer. Every other answer stays as it is."""
    before, d = header(ledger), diff_of(change)
    text = ledger.read_text()
    found = []
    if (d["identity"], d["template"]) != (before.get("identity"), before.get("template")):
        found.append(f"{change.name} changes {d['identity']} under {d['template']}, and {ledger.name} is {before.get('identity')} under {before.get('template')}")
    if d["cr"] != before.get("cr", -1) + 1:
        found.append(f"{change.name} is change request {d['cr']}, and {ledger.name} stands at {before.get('cr')}")
    if d["predecessor"] != hashlib.sha256(text.encode()).hexdigest():
        found.append(f"{change.name} applies to the ledger {d['predecessor'][:12]}…, and {ledger.name} is {hashlib.sha256(text.encode()).hexdigest()[:12]}…")
    old, new = questions(ledger), questions(change)
    if not new:
        found.append(f"{change.name} changes no question")
    for qid, q in new.items():
        if qid not in old:
            found.append(f"{change.name} changes {qid}, which the ledger does not ask")
        elif (q["heading"], q["fact"], q["spec"]) != (old[qid]["heading"], old[qid]["fact"], old[qid]["spec"]):
            found.append(f"{change.name} asks {qid} with other heading, fact or field lines than the ledger")
        elif q["raw"] is None:
            found.append(f"{change.name} gives {qid} no answer")
    if found:
        print("\n".join(f"refused: {f}" for f in found))
        return 1
    for qid, q in new.items():
        pat = re.compile(rf"(^#{{3,4}} {re.escape(qid)} · .*?\n```yaml\n).*?(^```)", re.M | re.S)
        text = pat.sub(lambda m: m.group(1) + q["raw"] + m.group(2), text, count=1)
    title = re.sub(r"^CR_\d+_", f"CR_{d['cr']}_", ledger.stem)
    text = re.sub(r"\A# \S+", f"# {title}", text, count=1)
    # the ledger before names what it merged; its own digest, in the new line, keeps that history
    text = re.sub(r"^merges: `[0-9a-f]{64}` · `[0-9a-f]{64}`\n", "", text, count=1, flags=re.M)
    text = HEADER.sub(f"identity: `{d['identity']}` · template `{d['template']}` · cr {d['cr']}\n"
                      f"merges: `{d['predecessor']}` · `{hashlib.sha256(change.read_bytes()).hexdigest()}`", text, count=1)
    out.write_text(text)
    print(f"wrote {out}")
    print(f"{change.name} changes {', '.join(new)}")
    return 0


def rebase(change: Path, before: Path, head: str) -> int:
    """Point a change request of a federation at the full ledger before it and at the manifest version `head`
    before it. A platform change re-identifies every snapshot, so a change request drafted before it names a
    baseline that no longer exists. Only the header line changes."""
    d = diff_of(change)
    digest = hashlib.sha256(before.read_bytes()).hexdigest()
    if (d["predecessor"], d["baseline"]) == (digest, head):
        print(f"{change.name} already builds on {head}")
        return 0
    change.write_text(DIFF.sub(f"predecessor: `{digest}` · baseline `{head}`", change.read_text(), count=1))
    print(f"{change.name} now applies to {before.name} {digest[:12]}… and builds on {head}")
    return 0
