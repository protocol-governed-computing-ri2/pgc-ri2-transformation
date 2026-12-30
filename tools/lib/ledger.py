"""The ledger library: it reads a platform or domain ledger, its template and its decision log
(`doc/DOSSIER_PROCESS.md`), checks them, and applies and rebases a change request. Two commands use
it: `ledger/check_ledger.py` (check, next, digest, view, rebase) and `ledger/diff_to_ledger.py`.

`check` reads the three files and reports every finding, then the ledger's state:

- template: the ledger declares the template it answers, and asks exactly that template's
  questions, with the same fact, field and option lines;
- shape: each answer fits its question's mark (`value`, `one`, `many` or `open`), names only its
  fields, and chooses only listed options, in the template's order;
- requires: every question an answered question requires is answered, and every `when` rule holds;
- terms: every input, request entry, written field and CEL name is a term the ledger defines;
- references: every operation, outcome and actor an answer names is one the ledger declares. Under
  template V1, every operation a state's `written_by` or transitions name, every `on_record` input
  and every `atomic_with` operation is one the ledger declares;
- types: a rule calls `matches` only on an input whose type is text;
- model: with `--laws`, under template V1, the model view the answers give (`model_view.py`) fits
  each kind definition's fields and meets its conditions, the same laws that judge the generated
  artifacts. Each finding names the question to fix;
- decisions: every answer has an `explicit` or `carried` entry in the log, matched by question and
  digest. An entry's `origin` is one of `designer_supplied`, `designer_confirmed_translation`,
  `pgc_constraint` or `baseline_fact`, and the summary counts the entries with none.

It exits 0 when it finds nothing, and 1 otherwise. It writes nothing.

`next` tells a worker where the ledger stands: the first unanswered question and its stage, the
parked items that wait for it, the unplaced items, and how many findings `check` reports. The
dossier is the only state, so any worker can start a session from it.

`view` prints the model view a V1 ledger's answers give, as canonical JSON.

`apply` applies change request `n`, `CR_<n>_DIFF_<NAME>.md`, to the full ledger of change request
`n - 1`, and writes `CR_<n>_FULL_…`. The change request's header names the ledger and the change
request number, then on the next line the SHA-256 of the full ledger it applies to and the snapshot
it builds on: ``predecessor: `<digest>` · baseline `<identity>` ``. It holds each question it
changes whole: the heading, fact and field lines exactly as the ledger asks them, and the complete
new answer. The full ledger it writes names what it merges, the predecessor's digest and the change
request's, on the line after its header. `apply` refuses a change request whose ledger, number or
predecessor differs, or that asks a question differently.

`rebase` points a change request at the full ledger before it and at its predecessor release's head.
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


def reaches_outside(qs: dict) -> bool:
    """True when an operation reaches an outside system: the C-6 answer names at least one. Such a
    domain gets the many-operation lane, with a door to the outside in place of a store."""
    q = qs.get("C-6")
    return bool(q and q.get("raw") is not None and read_yaml(q["raw"]))


def has_lane(qs: dict) -> bool:
    """True when the domain gets the lane for many operations: it remembers state, or it reaches an
    outside system."""
    return keeps_state(qs) or reaches_outside(qs)


# the outside systems an operation may reach (C-6), each by the identity the platform gives it
REACHES = {"a mail server": "platform::PPOS_MAIL_SERVER"}
# what a C-2 computation reads (`reads_only`): its inputs alone, the default, or its inputs and the
# domain's secret, which makes it a side effect through the platform's keyed-hash door (D48)
READS_ONLY = {"its inputs": False, "its inputs and the domain's secret": True}


def uses_secret(comp: dict) -> bool:
    """True when a C-2 computation hashes with the domain's secret."""
    return READS_ONLY.get(comp.get("reads_only", "its inputs"), False)
# how the platform knows a caller (B-4 `identified_by`): each method, with the credential it verifies
METHODS = {"a mailed link": ("verified_credential", "mailed_link"), "a member's key": ("verified_credential", "member_key"),
           "a sign-in through a member": ("sign_in_through_member", None), "a declared name": ("declared_name", None)}
# the facts about a caller a method may prove (B-4 `proves`), and an operation may need (B-5 `needs`)
FACTS = {"controls the address": "controls_the_address", "holds the key": "holds_the_key", "one principal per person": "one_principal_per_person"}
# what a trust decision says (B-4 `trusts`)
TRUSTS = ("covers", "looked_at", "look_again")
# how two values compare (C-1 same_when, O-1 filters): each option names one closed rule
SAME_WHEN = ("exactly", "ignoring case and repeated spaces")


def keeps_state(qs: dict) -> bool:
    """True when the domain remembers something: its C-1 answer names at least one state. Such a
    domain gets the semantic model and the generators for records."""
    q = qs.get("C-1")
    return bool(q and q.get("raw") is not None and read_yaml(q["raw"]))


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

def requirement_prefix(domain: str) -> str:
    """The prefix of a domain constitution's requirements: the initials of the domain's name, or the
    first two letters of a one-word name. CC for collatz_conjecture, WE for webmail."""
    words = domain.split("_")
    return (words[0][:2] if len(words) == 1 else "".join(p[0] for p in words)).upper()


def standing_policies(answers: dict) -> list[tuple[dict, str]]:
    """Each answer of O-6 and then of O-7 that grants a start, with the requirement of its constitution row. Each
    question numbers its own rows in a band of its own: O-6 from 101 and O-7 from 201, past the rules
    of O-2. A new rule, listener or deadline then leaves every other row's requirement as it was, so a
    change request never moves a row that sealed behavior names."""
    prefix = requirement_prefix(answers["P-1"]["name"])
    return ([(pol, f"{prefix}-{n}") for n, pol in enumerate(answers.get("O-6") or [], 101)]
            + [(pol, f"{prefix}-{n}") for n, pol in enumerate(answers.get("O-7") or [], 201)])


def service_rules(answers: dict) -> list[tuple[dict, str]]:
    """Each service of C-7, with the requirement of the constitution row that states its delivery
    rule, numbered from 301, past the deadlines."""
    prefix = requirement_prefix(answers["P-1"]["name"])
    return [(sv, f"{prefix}-{n}") for n, sv in enumerate(answers.get("C-7") or [], 301)]


def separation_rules(answers: dict) -> list[tuple[dict, str]]:
    """Each separation of B-9, with the requirement of the constitution row that states it, numbered
    from 401, past the services."""
    prefix = requirement_prefix(answers["P-1"]["name"])
    return [(sep, f"{prefix}-{n}") for n, sep in enumerate(answers.get("B-9") or [], 401)]


def disclosure_rules(answers: dict) -> list[tuple[dict, str]]:
    """Each disclosure of B-10, with the requirement of the constitution row that states it, numbered
    from 501, past the separations."""
    prefix = requirement_prefix(answers["P-1"]["name"])
    return [(one, f"{prefix}-{n}") for n, one in enumerate(answers.get("B-10") or [], 501)]


def kinds_of(answers: dict) -> dict:
    """Each actor of B-4, by name, with its kind: `person`, `role` or `member`."""
    return {i.get("actor"): i.get("kind") for i in answers.get("B-4") or [] if isinstance(i, dict)}


def commanders(auth: dict, kinds: dict) -> list[str]:
    """The actors of one B-5 answer that may command its operation: each person and each role. Another
    member never calls by command. It starts an operation by a request, a reply or an event (O-6)."""
    return [x for x in auth.get("actors") or [] if kinds.get(x) != "member"]


# what the domain says of an arrival its path does not take, in the ledger's words and the artifact's (W2)
LATE = {"a later path starts it": "later_path", "it no longer matters": "no_longer_matters"}


def path_name(pol: dict, listens: list[dict]) -> str:
    """The name of the start path one answer of O-6 or O-7 gives, among all those of its
    operation. The command path is `command`."""
    word = lambda s: re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")  # noqa: E731
    if "request" in pol:
        return f"request_{word(pol['request'])}"
    if "reply" in pol:
        # two members may serve one service name, so each path then names its member too
        shared = any("reply" in x and x["reply"] == pol["reply"] and x["outcome"] == pol["outcome"] and x["from"] != pol["from"] for x in listens)
        return f"reply_{word(pol['from']) + '_' if shared else ''}{word(pol['reply'])}_{word(pol['outcome'])}"
    if "event" not in pol:
        return f"deadline_{word(pol['record'])}_{word(pol['state'])}"
    return f"event_{word(pol['from']) + '_' if pol.get('from') is not None else ''}{word(pol['event'])}"


def key_of(op: dict, states: dict) -> str | None:
    """The C-1 state whose record an operation's key finds (K10): the state it moves from a state, or
    with `every`, the state that owns the records it moves (D158). The operation moves exactly one
    state and takes an input of that name. The model view refuses every other case."""
    import model_view
    moved = [n for n, c in (op.get("affects") or {}).items() if n in states and isinstance(c, dict) and c.get("from") is not None]
    if len(moved) != 1:
        return None
    change = op["affects"][moved[0]]
    found = model_view.owner_of(moved[0], change, states) if change.get("every") is not None else moved[0]
    return found if found in (op.get("inputs") or {}) else None


def touched(op: dict) -> set:
    """The C-1 states and links an operation reads or changes: its thing, what it finds, what its
    refusals look up and what it affects."""
    return ({op.get("thing")} | set(op.get("finds") or {}) | set((op.get("refuses") or {}).values())
            | set(op.get("affects") or {}))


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


def split_laws(paths: list[Path]) -> tuple[list[Path], list[dict]]:
    """The kind definitions and model rules among `paths`, and the ledger laws of each ledger-law
    catalog among them (`catalogs/DOMAIN_LEDGER_LAWS.md`)."""
    import check_lanes as cl
    contracts, ledger_laws = [], []
    for p in paths:
        block = cl.read_block(cl.blocks_in(p)[0])
        if "ledger_laws" in block:
            ledger_laws += block["ledger_laws"]
        else:
            contracts.append(p)
    return contracts, ledger_laws


def law_findings(answers: dict, rules: list[dict]) -> list[tuple[str, str, str]]:
    """Apply each declared ledger law to the answers. Each finding names the questions the law
    gives."""
    import check_lanes as cl
    subject = {"answers": answers, "envelope": {"identity": "ledger"}}
    return [("laws", str(rule.get("question", "")), str(says))
            for rule in rules for _, (_, _, says) in cl.LANGUAGE.apply([rule], [subject], {"admitted": {}})]


def model_findings(answers: dict, ledger_id: str, laws: list[Path]) -> list[tuple[str, str, str]]:
    """Apply each kind definition's fields and conditions to the model view the answers give, and then
    the rules of the model that judge a whole composition (`PPCN_MODEL_RULES`, its conditions over the
    candidates). Each finding names the question to fix: C-1 for a record type, C-4 for a relation type,
    O-1 for a workflow's intent, and both C-1 and O-1 when a move and an intent disagree."""
    import check_lanes as cl
    import model_view
    contracts, composed = {}, []
    for p in laws:
        d = cl.read_block(cl.blocks_in(p)[0])["declaration"]
        for e in d.get("defines") or []:
            contracts[e["kind"]] = d
        if "enforcement" in d:
            composed += [c for c in d.get("conditions") or [] if c["over"] == "candidates"]
    view = model_view.from_ledger(answers, ledger_id.split("::")[0])
    run = cl.Run(view, set(view), set(contracts))
    # the view holds the domain's policy and its workflows, so it is judged as a behavior is
    env = {"admitted": view, "proposed": list(view.values()), "proposer": None, "judged": 1}
    where = {"subdomain": "P-2", "record_type": "C-1", "relation_type": "C-4", "atomic_workflow": "O-1"}
    out = []
    for ident, b in view.items():
        kind = b["envelope"]["kind"]
        contract = contracts.get(kind)
        if contract is None or kind not in where:
            continue
        name = ident.split("::")[1]
        run.root = b["declaration"]
        raw: list = []
        traced = set(contract.get("trace_fields") or [])
        fields = model_view.model_part(kind, {k: v for k, v in cl.DEFINITIONS.shaped(contract["fields"], "domain", {}).items() if k not in traced})
        cl.fits_mapping(b["declaration"], fields, "declaration", run, raw)
        for _, at, what in raw:
            out.append(("model", where[kind], f"{name}: {at}: {what}"))
        if raw:
            continue
        for _, (_, at, says) in cl.LANGUAGE.apply(contract.get("conditions") or [], [b], env):
            qid = "C-1, O-1" if str(says).startswith("K2") else where[kind]
            out.append(("model", qid, f"{name}: {says}"))
    # a composition is judged once each part of it holds
    if not out:
        for who, (_, at, says) in cl.LANGUAGE.apply(composed, list(view.values()), env):
            out.append(("model", "C-1, O-1" if str(says).startswith("K11") else "O-1", f"{who.split('::')[1]}: {says}"))
    return out


def check(template: Path, ledger: Path, decisions: Path, laws: list[Path] | None = None, complete: bool = False) -> int:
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

    terms = {i.get("term") for i in answer("T-1") if isinstance(i, dict)}
    operations = {i.get("operation"): i for i in answer("O-1") if isinstance(i, dict)}
    outcomes = {o for op in operations.values() for o in (op.get("outcomes") or [])}
    actors = {i.get("actor") for i in answer("B-4") if isinstance(i, dict)}

    def term(qid, what, name):
        if name not in terms:
            found.append(("terms", qid, f"{what} {name!r} is not a term T-1 defines"))

    def operation(qid, what, name):
        if name not in operations:
            found.append(("references", qid, f"{what} {name!r} is not an operation O-1 declares"))

    # terms
    for op in operations.values():
        for name in (op.get("inputs") or {}):
            term("O-1", "input", name)
    for i in answer("P-3"):
        for name in (i.get("enters") or {}):
            term("P-3", "entry", name)
    for i in answer("O-5"):
        for name in (i.get("request") or {}):
            term("O-5", "request entry", name)
    for i in answer("C-2"):
        for name in (i.get("from") or []):
            term("C-2", "input", name)
    for i in answer("C-3"):
        for name in (i.get("writes") or {}):
            term("C-3", "written field", name)

    for i in answer("C-2"):
        if isinstance(i, dict) and i.get("reads_only", "its inputs") not in READS_ONLY:
            found.append(("shape", "C-2", f"{i.get('by')!r} reads only {i.get('reads_only')!r}; write "
                          + " or ".join(repr(k) for k in READS_ONLY)))

    # references
    def reads(question: str, what: str, condition, names: set, kind: str) -> None:
        """A condition of the domain: the engine can evaluate it, and it reads only `names` (K14)."""
        import condition_language
        try:
            condition_language.check(condition_language.parse(str(condition)))
        except condition_language.Fault as e:
            found.append(("types", question, f"the engine cannot evaluate {what}: {e}"))
            return
        for n in condition_language.names_in(str(condition)):
            if n not in names:
                found.append(("references", question, f"{what} reads {n!r}, which is not {kind}"))

    for i in answer("O-2"):
        operation("O-2", "applies_to", i.get("applies_to"))
        inputs = {n.replace(" ", "_") for n in (operations.get(i.get("applies_to"), {}).get("inputs") or {})}
        reads("O-2", "the rule", i.get("holds", ""), inputs, f"an input of {i.get('applies_to')!r}")
        types = {n.replace(" ", "_"): (d or {}).get("type") if isinstance(d, dict) else None
                 for n, d in (operations.get(i.get("applies_to"), {}).get("inputs") or {}).items()}
        for n, call in [(n, "matches()") for n in re.findall(r"(?<![.\w])([A-Za-z_]\w*)\.matches\(", str(i.get("holds", "")))] \
                + [(n, "blank_inside()") for n in re.findall(r"(?<![.\w])blank_inside\(([A-Za-z_]\w*)\)", str(i.get("holds", "")))]:
            if n in types and types[n] != "text":
                found.append(("types", "O-2", f"the rule calls {call} on {n!r}, whose type is {types[n]!r}, not text"))
    # who may call, and how the platform knows them (B-4): each actor has a kind, one method, the facts
    # the method proves, how long it lasts and what it takes on trust
    kinds = {i.get("actor"): i.get("kind") for i in answer("B-4") if isinstance(i, dict)}
    for i in answer("B-4"):
        if not isinstance(i, dict):
            continue
        who, method, via = i.get("actor"), i.get("identified_by"), i.get("signs_in_through")
        if i.get("kind") not in ("person", "role", "member"):
            found.append(("shape", "B-4", f"{who!r}: `kind` is person, role or member, not {i.get('kind')!r}"))
        if method not in METHODS:
            found.append(("shape", "B-4", f"{who!r}: `identified_by` is one of {', '.join(METHODS)}, not {method!r}"))
        if (method == "a sign-in through a member") != (isinstance(via, dict) and bool(via.get("from")) and bool(via.get("service"))):
            found.append(("shape", "B-4", f"{who!r}: a sign-in through a member names that member `from` and its `service` in `signs_in_through`, and no other method does"))
        proves = i.get("proves")
        if not isinstance(proves, list) or [f for f in proves if f not in FACTS] or (method == "a declared name") != (proves == []):
            found.append(("shape", "B-4", f"{who!r}: `proves` lists facts among {', '.join(FACTS)}. A declared name proves none, and every other method at least one"))
        if not i.get("lasts") or not isinstance(i.get("trusts"), dict) or set(i["trusts"]) != set(TRUSTS) or not all(i["trusts"].values()):
            found.append(("shape", "B-4", f"{who!r}: the answer gives `lasts`, and `trusts` with {', '.join(TRUSTS)}"))
    for i in answer("B-5"):
        operation("B-5", "operation", i.get("operation"))
        for a in i.get("actors") or []:
            if a not in actors:
                found.append(("references", "B-5", f"actor {a!r} is not an actor B-4 declares"))
            # a member never calls by command: a request or a reply of its own starts the operation
            elif kinds[a] == "member" and not any(isinstance(ls, dict) and ls.get("operation") == i.get("operation") and ls.get("from") == a
                                                  and ("request" in ls or "reply" in ls) for ls in answer("O-6")):
                found.append(("references", "B-5", f"{i.get('operation')!r} admits the member {a!r}, and no O-6 answer names a request or a reply of {a!r} that starts it"))
        commands, needs = [a for a in i.get("actors") or [] if kinds.get(a) != "member"], i.get("needs")
        if bool(commands) != isinstance(needs, list) or [f for f in needs or [] if f not in FACTS]:
            found.append(("shape", "B-5", f"{i.get('operation')!r}: `needs` lists facts among {', '.join(FACTS)} when a person or a role may command the operation, and stays out when only members start it"))
        if not commands and (i.get("account") or i.get("on_record") or i.get("guard")):
            found.append(("references", "B-5", f"{i.get('operation')!r} checks its caller's account or records, and no person or role may command it"))
    # the acts the domain keeps apart (B-9): roles nobody holds together, or whether a role's holder may
    # act on a record about themselves. Construction says which operations need an answer (G7)
    for n, i in enumerate(answer("B-9"), 1):
        if not isinstance(i, dict):
            continue
        roles_, ops_ = i.get("roles"), i.get("operations")
        listed = roles_ if roles_ is not None else ops_
        if (roles_ is None) == (ops_ is None) or not isinstance(listed, list) or not listed or not i.get("reason"):
            found.append(("shape", "B-9", f"item {n} names `roles` to keep apart or the `operations` it answers for, never both, and gives its `reason`"))
            continue
        if (ops_ is not None) != (i.get("own_record") in ("refused", "allowed")) or (i.get("own_record") == "refused") != bool(i.get("refuses_with")):
            found.append(("shape", "B-9", f"item {n}: `operations` come with `own_record`, refused or allowed, and `refused` with `refuses_with`"))
        for r in roles_ or []:
            if kinds.get(r) != "role":
                found.append(("references", "B-9", f"item {n} keeps {r!r} apart, which is no role B-4 declares"))
        if roles_ is not None and len(set(roles_)) < 2:
            found.append(("shape", "B-9", f"item {n} keeps one role apart from nothing"))
        for o in ops_ or []:
            operation("B-9", "operation", o)
    # who may learn a protected value (B-10): a class some C-1 field carries, or one outcome of one
    # operation. Construction compares each one with what the operations show (P3, P4 and P5)
    marked = {c for st in answer("C-1") if isinstance(st, dict) for f in (st.get("fields") or {}).values() if isinstance(f, dict)
              for c in (f.get("protected") if isinstance(f.get("protected"), list) else [])}
    for n, i in enumerate(answer("B-10"), 1):
        if not isinstance(i, dict):
            continue
        classes = i.get("classes")
        if (classes is None) == (i.get("outcome") is None) or (i.get("outcome") is None) != (i.get("operation") is None) \
                or (classes is not None and (not isinstance(classes, list) or not classes)) \
                or i.get("about") not in ("themselves", "anyone") or not i.get("reason"):
            found.append(("shape", "B-10", f"item {n} names the `classes` it opens, or one `outcome` of one `operation`, says `about` themselves or anyone, and gives its `reason`"))
            continue
        if i.get("to") not in actors:
            found.append(("references", "B-10", f"item {n} opens a value to {i.get('to')!r}, which is no actor B-4 declares"))
        for c in classes or []:
            if c not in marked:
                found.append(("references", "B-10", f"item {n} opens the class {c!r}, which protects no C-1 field"))
        if classes is None:
            operation("B-10", "operation", i["operation"])
            if i["operation"] in operations and i["outcome"] not in (operations[i["operation"]].get("outcomes") or []):
                found.append(("references", "B-10", f"item {n} names {i['outcome']!r}, which is no outcome of {i['operation']!r}"))
    for i in answer("B-6"):
        operation("B-6", "operation", i.get("operation"))
        for o in (i.get("result_classes") or {}):
            if o not in outcomes:
                found.append(("references", "B-6", f"{o!r} is not an outcome O-1 declares"))
        inputs = {n.replace(" ", "_") for n in (operations.get(i.get("operation"), {}).get("inputs") or {})}
        for o, more in (i.get("adds") or {}).items():
            reads("B-6", f"the condition of the words added to {o!r}", (more or {}).get("when", ""), inputs, f"an input of {i.get('operation')!r}")
    for i in answer("O-5"):
        operation("O-5", "when", i.get("when"))
        if i.get("then") not in outcomes:
            found.append(("references", "O-5", f"then {i.get('then')!r} is not an outcome O-1 declares"))
        # an actor who signs in through another member is many people, each under a reference, so a
        # case may name another of them when that actor may call the operation (D147)
        through = {x.get("actor") for x in answer("B-4") if isinstance(x, dict) and x.get("signs_in_through")}
        admits = {x for b5 in answer("B-5") if isinstance(b5, dict) and b5.get("operation") == i.get("when") for x in b5.get("actors") or []}
        if i.get("caller") is not None and i.get("then") != "refused" and i.get("caller") not in actors and not (through & admits):
            found.append(("references", "O-5", f"caller {i.get('caller')!r} is not an actor B-4 declares"))
        if i.get("signed_in_as") is not None and kinds.get(i.get("caller")) not in ("person", "role"):
            found.append(("shape", "O-5", f"case {i.get('when')!r}: `signed_in_as` gives the address of a person, and {i.get('caller')!r} is no person or role B-4 declares"))
        # `delivers`: the outcomes of the runs the case's own events start, each an outcome of an
        # operation an O-6 listener starts on an event the case's operation announces
        if i.get("delivers") is not None:
            heard = {e.get("event") for e in answer("O-4") if isinstance(e, dict) and e.get("operation") == i.get("when")}
            starts = {ls.get("operation") for ls in answer("O-6") if isinstance(ls, dict) and ls.get("from") is None and ls.get("event") in heard}
            can = {o for op in starts for o in ((operations.get(op) or {}).get("outcomes") or [])}
            if not isinstance(i["delivers"], list):
                found.append(("shape", "O-5", f"case {i.get('when')!r}: `delivers` lists the outcomes its events start, in order, or none"))
            else:
                for o in i["delivers"]:
                    if o not in can:
                        found.append(("references", "O-5", f"case {i.get('when')!r} delivers {o!r}, which no operation an event of {i.get('when')!r} starts gives"))
    for i in answer("C-3"):
        if i.get("after") not in outcomes:
            found.append(("references", "C-3", f"after {i.get('after')!r} is not an outcome O-1 declares"))
        for key in ("when_it_fails", "when_unknown"):
            if not isinstance(i.get(key), dict) or i[key].get("outcome") not in outcomes:
                found.append(("shape", "C-3", f"{i.get('by')!r}: `{key}` names the `outcome` the operation then ends with, one O-1 declares (X1)"))
    # in a domain that remembers state, an operation names what it acts on, and its link changes and
    # refusals, in fields (template O-1)
    states_of = {st.get("state"): st for st in answer("C-1") if isinstance(st, dict)}
    links_of = {lk.get("link") for lk in answer("C-4") if isinstance(lk, dict)}
    records_of = {r.get("record") for r in answer("C-5") if isinstance(r, dict)}
    for op in operations.values() if states_of else []:
        name, thing = op.get("operation"), op.get("thing")
        if thing not in set(states_of) | links_of | records_of:
            found.append(("references", "O-1", f"{name!r} acts on {thing!r}, which is no state of C-1, link of C-4 or record of C-5"))
        for target, change in (op.get("affects") or {}).items():
            if target in links_of and (change or {}).get("link") not in ("adds", "ends"):
                found.append(("references", "O-1", f"{name!r} changes the link {target!r}, and its `link` says neither adds nor ends"))
            sets = (change or {}).get("sets") if isinstance(change, dict) else None
            if sets is not None:
                # fixed values a created record takes (D51): a mapping of the record's own fields
                fields = (states_of.get(target) or {}).get("fields") or {}
                if target not in states_of or change.get("from") is not None or not isinstance(sets, dict):
                    found.append(("references", "O-1", f"{name!r} sets fixed values on {target!r}, which it does not create as a C-1 state"))
                else:
                    for k in sets:
                        if k not in fields:
                            found.append(("references", "O-1", f"{name!r} sets {k!r} on {target!r}, which is no field of {target!r}"))
            copies = (change or {}).get("copies") if isinstance(change, dict) else None
            if copies is not None:
                # each field takes an input or, in a change to one record that stays, another field of that record
                fields, given = (states_of.get(target) or {}).get("fields") or {}, op.get("inputs") or {}
                life = (states_of.get(target) or {}).get("lifecycle") or {}
                stays = change.get("from") is not None and change.get("every") is None and not (change.get("change") == "deleted" and change.get("to") in (life.get("final") or []))
                if target not in states_of or not isinstance(copies, dict):
                    found.append(("references", "O-1", f"{name!r} copies into {target!r}, which is no C-1 state"))
                else:
                    for into, source in copies.items():
                        if into not in fields or not (source in given or stays and source in fields and into != source):
                            found.append(("references", "O-1", f"{name!r} copies {source!r} into {into!r} of {target!r}. A copy fills a field of {target!r} from one of the operation's inputs or, when it changes one record, from another field of that record"))
            if isinstance(change, dict) and change.get("every") is not None:
                # a change to every record of one owner: the field that holds the owner (D158)
                f = ((states_of.get(target) or {}).get("fields") or {}).get(change["every"])
                if change.get("from") is None or not isinstance(f, dict) or f.get("type") != "reference" or not f.get("required") or f.get("of") not in (op.get("inputs") or {}):
                    found.append(("references", "O-1", f"{name!r} changes every {target!r} by {change['every']!r}, which is no required reference of an existing {target!r} to a record the operation takes (K10)"))
            erases = (change or {}).get("erases") if isinstance(change, dict) else None
            if erases is not None:
                # the fields a change erases: optional attributes of the record it changes (P1)
                fields = (states_of.get(target) or {}).get("fields") or {}
                if target not in states_of or change.get("from") is None or not isinstance(erases, list):
                    found.append(("references", "O-1", f"{name!r} erases fields of {target!r}, which it does not change as a C-1 state (P1)"))
                else:
                    for k in erases:
                        f = fields.get(k)
                        if not isinstance(f, dict) or f.get("required") or f.get("role") != "attribute":
                            found.append(("references", "O-1", f"{name!r} erases {k!r} of {target!r}, which is no optional attribute of {target!r} (P1)"))
        mine = op.get("outcomes") or []
        affects = op.get("affects") or {}
        for outcome, field in (op.get("refuses") or {}).items():
            if outcome not in mine:
                found.append(("references", "O-1", f"{name!r} refuses with {outcome!r}, which is not one of its outcomes"))
            # a field of the thing comes first, as the template lists it: a field may share its name
            # with the C-1 state it refers to
            if field in (states_of.get(thing, {}).get("fields") or {}):
                # a value already used in a field is a refusal only when the field is unique
                f = (states_of[thing]["fields"] or {}).get(field)
                if not isinstance(f, dict) or f.get("unique_within") is None:
                    found.append(("references", "O-1", f"{name!r} reports {field!r} already used, and {field!r} is unique within nothing: give it unique_within"))
            elif field in states_of:
                if field not in affects:
                    found.append(("references", "O-1", f"{name!r} reports the identity of {field!r}, which it does not affect"))
                elif not isinstance(states_of[field].get("identity"), list):
                    found.append(("references", "O-1", f"{name!r} reports the identity of {field!r}, whose identity names no fields"))
            elif field in links_of:
                card = next((x.get("cardinality") for x in answer("C-4") if isinstance(x, dict) and x.get("link") == field), None)
                if (affects.get(field) or {}).get("link") != "adds" or card != "one to one":
                    found.append(("references", "O-1", f"{name!r} reports {field!r} already held; it must be a one to one link the operation adds"))
            else:
                found.append(("references", "O-1", f"{name!r} reports {field!r}, which is no field of {thing!r}, no state it affects and no link it adds"))
        for given, f in (op.get("finds") or {}).items():
            if given not in (op.get("inputs") or {}) or given not in states_of:
                found.append(("references", "O-1", f"{name!r} finds {given!r}, which is not both an input and a C-1 state"))
            if not isinstance(f, dict) or set(f) - {"missing", "out_of_state", "in"} or "missing" not in f or ("in" in f) != ("out_of_state" in f and given not in affects):
                found.append(("shape", "O-1", f"{name!r} finds {given!r} with `missing`, and `out_of_state` with `in` for a record it does not change, and nothing else"))
                continue
            for k, o in f.items():
                if k != "in" and o not in mine:
                    found.append(("references", "O-1", f"{name!r} finds {given!r}: {k} {o!r} is not one of its outcomes"))
            life = (states_of.get(given, {}).get("lifecycle") or {}).get("states") or []
            for s_ in f.get("in") or []:
                if s_ not in life:
                    found.append(("references", "O-1", f"{name!r} finds {given!r} in {s_!r}, which is no lifecycle state of {given!r}"))
            if "out_of_state" in f and "in" not in f and (affects.get(given) or {}).get("from") is None:
                found.append(("references", "O-1", f"{name!r} finds {given!r} out of state, and `affects` gives it no `from` state"))
        if op.get("works_out") is not None:
            comp = next((c for c in answer("C-2") if isinstance(c, dict) and c.get("by") == op["works_out"]), None)
            ends = op.get("ends") or {}
            if comp is None:
                found.append(("references", "O-1", f"{name!r} works out {op['works_out']!r}, which no C-2 computation does"))
            elif set(ends) != set(comp.get("outcomes") or []) or not any(v == "goes on" for v in ends.values()):
                found.append(("references", "O-1", f"{name!r}: `ends` names each outcome of {op['works_out']!r} once, and at least one goes on"))
            else:
                for o, to in ends.items():
                    if to != "goes on" and to not in mine:
                        found.append(("references", "O-1", f"{name!r} ends {o!r} with {to!r}, which is not one of its outcomes"))
                for i in comp.get("from") or []:
                    if i not in (op.get("inputs") or {}):
                        found.append(("references", "O-1", f"{name!r} works out {op['works_out']!r} from {i!r}, which is not one of its inputs"))
        filters = op.get("filters")
        if filters is not None:
            fields = states_of.get(thing, {}).get("fields") or {}
            life = (states_of.get(thing, {}).get("lifecycle") or {}).get("states") or []
            if op.get("does") != "query" or not isinstance(filters, dict) or set(filters) - {"match", "same_when", "states", "when_none_given"}:
                found.append(("shape", "O-1", f"{name!r}: only a query filters, with `match`, `same_when`, `states` and `when_none_given`"))
            else:
                for i, fld in (filters.get("match") or {}).items():
                    if i not in (op.get("inputs") or {}) or fld not in fields:
                        found.append(("references", "O-1", f"{name!r} matches {i!r} to {fld!r}; it must be an input and a field of {thing!r}"))
                if filters.get("same_when", "exactly") not in SAME_WHEN:
                    found.append(("references", "O-1", f"{name!r}: same_when is one of {', '.join(SAME_WHEN)}"))
                else:
                    # the engine compares a field in the form the record keeps it in, so the filter must say the same (D213)
                    says = filters.get("same_when", "exactly")
                    for fld in (filters.get("match") or {}).values():
                        lower = bool((fields.get(fld) or {}).get("normalize"))
                        if fld in fields and lower != (says != "exactly"):
                            found.append(("references", "O-1", f"{name!r} compares {fld!r} {says}, and {thing!r} keeps it {'in lower case' if lower else 'as given'}; the filter and the field must agree"))
                for s_ in filters.get("states") or []:
                    if s_ not in life:
                        found.append(("references", "O-1", f"{name!r} lists the state {s_!r}, which is no lifecycle state of {thing!r}"))
                if filters.get("when_none_given") not in ("lists nothing", "lists every record"):
                    found.append(("references", "O-1", f"{name!r}: when_none_given is either lists nothing or lists every record"))
        for lk in op.get("shows") or []:
            ends = next(((x.get("from"), x.get("to")) for x in answer("C-4") if isinstance(x, dict) and x.get("link") == lk), None)
            if op.get("does") != "read" or ends is None or thing not in ends:
                found.append(("references", "O-1", f"{name!r} shows {lk!r}; only a read shows, and only a C-4 link of its thing"))
    seen_events = set()
    for i in answer("O-4"):
        if not isinstance(i, dict):
            continue
        operation("O-4", "operation", i.get("operation"))
        if i.get("event") in seen_events:
            found.append(("references", "O-4", f"the event {i.get('event')!r} is named twice; each event is announced by one operation"))
        seen_events.add(i.get("event"))
        affected = set((operations.get(i.get("operation"), {}).get("affects") or {})) & set(states_of)
        for c in i.get("carries") or []:
            if c not in affected:
                found.append(("references", "O-4", f"{i.get('event')!r} carries {c!r}, which is no C-1 state {i.get('operation')!r} affects"))
        # an event carries no field an operation erases: the trail keeps every event, and the relay
        # copies it into other members' trails (V4)
        erased = {(t, f) for o in operations.values() for t, ch in (o.get("affects") or {}).items()
                  if isinstance(ch, dict) for f in (ch.get("erases") or []) if isinstance(ch.get("erases"), list)}
        for c, fs in (i.get("fields") or {}).items() if isinstance(i.get("fields"), dict) else []:
            for f in fs or []:
                if (c, f) in erased:
                    found.append(("references", "O-4", f"{i.get('event')!r} carries {c!r}'s {f!r}, which an operation erases, and no event may carry it (V4)"))
    # listeners (O-6): an event another operation announces starts an operation, which takes each
    # input from what the event carries. The answer is the owner's grant (`3g` §4)
    events_by = {e.get("event"): e for e in answer("O-4") if isinstance(e, dict)}
    seen_listeners = set()
    own_name = ((l.get("P-1") or {}).get("answer") or {}).get("name") if isinstance((l.get("P-1") or {}).get("answer"), dict) else None
    # services (C-7): the requests the domain serves for other members (`2g` §7.3)
    services = {}
    for i in answer("C-7"):
        if not isinstance(i, dict):
            continue
        sv = i.get("service")
        if set(i) != {"service", "takes", "replies", "delivery", "reply_within", "rule", "reason"}:
            found.append(("shape", "C-7", f"{sv!r}: the answer names `service`, `takes`, `replies`, `delivery`, `reply_within`, `rule` and `reason`"))
            continue
        if sv in services:
            found.append(("references", "C-7", f"the service {sv!r} is named twice"))
        services[sv] = i
        if i["delivery"] not in ("queued", "interactive"):
            found.append(("references", "C-7", f"{sv!r}: `delivery` is queued or interactive, not {i['delivery']!r}"))
        if isinstance(i["reply_within"], bool) or not isinstance(i["reply_within"], int) or i["reply_within"] <= 0:
            found.append(("shape", "C-7", f"{sv!r}: `reply_within` is a whole number of seconds, more than none"))
        if not isinstance(i["takes"], dict) or not all(isinstance(v, dict) and v.get("type") for v in i["takes"].values()):
            found.append(("shape", "C-7", f"{sv!r}: each field it `takes` gives its `type`"))
        if not isinstance(i["replies"], dict) or not i["replies"] or not all(isinstance(r, dict) and isinstance(r.get("gives"), dict) for r in i["replies"].values()):
            found.append(("shape", "C-7", f"{sv!r}: each reply outcome gives a mapping of the fields it `gives`"))
        if not i.get("rule") or not i.get("reason"):
            found.append(("shape", "C-7", f"{sv!r}: the answer states its delivery `rule` and its `reason`"))
    # requests (O-1 `requests`): each names another member's service, an outcome of its operation, a
    # state the operation affects, and where each field comes from
    for name, op in operations.items():
        for r in op.get("requests") or []:
            if not isinstance(r, dict) or set(r) != {"from", "service", "on", "about", "takes"}:
                found.append(("shape", "O-1", f"{name!r}: each request names `from`, `service`, `on`, `about` and `takes`"))
                continue
            if r["from"] == own_name:
                found.append(("references", "O-1", f"{name!r} requests {r['service']!r} of its own domain; a request goes to another member"))
            if r["on"] not in (op.get("outcomes") or []):
                found.append(("references", "O-1", f"{name!r} requests {r['service']!r} on {r['on']!r}, which is none of its outcomes"))
            if r["about"] not in (op.get("affects") or {}):
                found.append(("references", "O-1", f"{name!r} requests {r['service']!r} about {r['about']!r}, a state it does not affect"))
            for f, src in (r["takes"] or {}).items():
                if src != "reference" and src not in (op.get("inputs") or {}):
                    found.append(("references", "O-1", f"{name!r} gives {r['service']!r} its {f!r} from {src!r}, which is no input and not `reference`"))
    # interactive requests (O-1 `asks`): another member's service, asked before the operation acts;
    # each reply outcome and `no reply` goes on or ends the operation, and each reply field fills an input of the action
    for name, op in operations.items():
        ask = op.get("asks")
        if ask is None:
            continue
        if not isinstance(ask, dict) or set(ask) != {"from", "service", "takes", "gives", "ends"}:
            found.append(("shape", "O-1", f"{name!r}: `asks` names `from`, `service`, `takes`, `gives` and `ends`"))
            continue
        if ask["from"] == own_name:
            found.append(("references", "O-1", f"{name!r} asks {ask['service']!r} of its own domain; a request goes to another member"))
        if op.get("works_out"):
            found.append(("references", "O-1", f"{name!r} both asks and works out a value; an operation does one before it acts"))
        for f, src in (ask["takes"] or {}).items():
            if src not in (op.get("inputs") or {}):
                found.append(("references", "O-1", f"{name!r} gives {ask['service']!r} its {f!r} from {src!r}, which is no input"))
        if not isinstance(ask["gives"], dict) or not all(isinstance(g, dict) and g.get("type") == "text" and isinstance(g.get("as"), str) for g in ask["gives"].values()):
            found.append(("shape", "O-1", f"{name!r}: each field `asks` gives names its `type`, text, and `as`, the action's input it fills"))
        ends = ask["ends"] if isinstance(ask["ends"], dict) else {}
        if "no reply" not in ends:
            found.append(("references", "O-1", f"{name!r} asks {ask['service']!r}, and says nothing of `no reply`"))
        if not any(to == "goes on" for to in ends.values()):
            found.append(("references", "O-1", f"{name!r} asks {ask['service']!r}, and no reply lets it go on"))
        for o, to in ends.items():
            if to != "goes on" and to not in (op.get("outcomes") or []):
                found.append(("references", "O-1", f"{name!r} ends {o!r} of {ask['service']!r} with {to!r}, which is none of its outcomes"))
    for i in answer("O-6"):
        if not isinstance(i, dict):
            continue
        name, ev_name = i.get("operation"), i.get("event")
        operation("O-6", "operation", name)
        ins = (operations.get(name) or {}).get("inputs") or {}
        if "request" in i or "reply" in i:
            # a request the domain serves, or a reply to one it made, starts the operation
            kind = "request" if "request" in i else "reply"
            if ("request" in i) == ("reply" in i) or "event" in i or not isinstance(i.get("from"), str) or i["from"] == own_name:
                found.append(("shape", "O-6", f"{name!r}: an answer names one of `event`, `request` or `reply`, and a request or a reply names another member in `from`"))
                continue
            if kind == "request" and kinds.get(i["from"]) != "member":
                found.append(("references", "O-6", f"{name!r} serves a request from {i['from']!r}, which is no member B-4 declares"))
            if kind == "request" and i["request"] not in services:
                found.append(("references", "O-6", f"{name!r} serves {i['request']!r}, which is no service C-7 names"))
            if kind == "reply" and not i.get("outcome"):
                found.append(("shape", "O-6", f"{name!r}: a reply answer names the reply's `outcome`"))
            takes = (services.get(i.get("request")) or {}).get("takes") or {}
            mapped = []
            for m in i.get("inputs") or []:
                ok = isinstance(m, dict) and "input" in m and (set(m) == {"input", "field"} or (kind == "reply" and set(m) == {"input", "about"} and m["about"] is True)
                                                              or (kind == "request" and set(m) == {"input", "value"} and isinstance(m["value"], str)))
                if not ok:
                    found.append(("shape", "O-6", f"{name!r}: each input names `input`, and `field`, or for a request a fixed text `value`, or for a reply `about: true`"))
                    continue
                mapped.append(m["input"])
                if m["input"] not in ins:
                    found.append(("references", "O-6", f"{name!r} fills {m['input']!r}, which is no input O-1 gives it"))
                if kind == "request" and "field" in m and m["field"] not in takes:
                    found.append(("references", "O-6", f"{name!r} fills {m['input']!r} from {m['field']!r}, which {i['request']!r} does not take"))
            for k, v in ins.items():
                if isinstance(v, dict) and v.get("required") and k not in mapped:
                    found.append(("references", "O-6", f"{name!r} leaves its required input {k!r} unfilled when a {kind} starts it"))
            when = i.get("when")
            if "when" in i and (kind == "request" or not isinstance(when, dict) or set(when) - {"otherwise"} != {"in"}):
                found.append(("shape", "O-6", f"{name!r}: only a reply joins, and its `when` names `in`, and `otherwise` for the states it leaves out"))
            for o in when.get("otherwise") or [] if isinstance(when, dict) else []:
                if not isinstance(o, dict) or set(o) != {"in", "answer", "reason"} or not isinstance(o["in"], list) or not o["in"] or o["answer"] not in LATE or not o["reason"]:
                    found.append(("shape", "O-6", f"{name!r}: each `otherwise` names the states `in`, the `answer`, {' or '.join(LATE)}, and the `reason` (W2)"))
            if not i.get("reason"):
                found.append(("shape", "O-6", f"{name!r}: the answer gives the `reason` the domain lets the {kind} start it"))
            continue
        if (name, ev_name) in seen_listeners:
            found.append(("references", "O-6", f"{name!r} starts on {ev_name!r} twice"))
        seen_listeners.add((name, ev_name))
        if i.get("from") is not None:
            # an event another member publishes: its member's manifest checks what it carries (S1),
            # so the ledger checks the operation's side: each input from a carried value or a fixed one
            own = ((l.get("P-1") or {}).get("answer") or {}).get("name") if isinstance((l.get("P-1") or {}).get("answer"), dict) else None
            if not isinstance(i["from"], str) or i["from"] == own:
                found.append(("references", "O-6", f"{name!r}: `from` names another member's domain, not this one"))
            if not isinstance(i.get("by"), str):
                found.append(("shape", "O-6", f"{name!r}: `by` names the operation of {i['from']!r} that announces {ev_name!r}, since the event is a part of it"))
            mapped = []
            for m in i.get("inputs") or []:
                if not isinstance(m, dict) or set(m) - {"input", "carried", "field", "value"} or "input" not in m or (("carried" in m) == ("value" in m)) or ("field" in m and "carried" not in m):
                    found.append(("shape", "O-6", f"{name!r}: each input names `input`, and either `carried`, optionally with `field`, or a fixed `value`"))
                    continue
                mapped.append(m["input"])
                if m["input"] not in ins:
                    found.append(("references", "O-6", f"{name!r} fills {m['input']!r}, which is no input O-1 gives it"))
            for k, v in ins.items():
                if isinstance(v, dict) and v.get("required") and k not in mapped:
                    found.append(("references", "O-6", f"{name!r} leaves its required input {k!r} unfilled when {ev_name!r} starts it"))
            if "when" in i:
                found.append(("references", "O-6", f"{name!r} joins on an event from {i['from']!r}; a join reads only its own store"))
            if not i.get("reason"):
                found.append(("shape", "O-6", f"{name!r}: the answer gives the `reason` the domain lets {ev_name!r} start it"))
            continue
        ev = events_by.get(ev_name)
        if ev is None:
            found.append(("references", "O-6", f"{name!r} starts on {ev_name!r}, which is no event O-4 names"))
            continue
        if ev.get("operation") == name:
            found.append(("references", "O-6", f"{name!r} starts on {ev_name!r}, the event it announces itself"))
        mapped = []
        for m in i.get("inputs") or []:
            if not isinstance(m, dict) or set(m) - {"input", "carried", "field"} or "input" not in m or "carried" not in m:
                found.append(("shape", "O-6", f"{name!r}: each input names `input` and `carried`, and optionally `field`"))
                continue
            mapped.append(m["input"])
            if m["input"] not in ins:
                found.append(("references", "O-6", f"{name!r} fills {m['input']!r}, which is no input O-1 gives it"))
            if m["carried"] not in (ev.get("carries") or []):
                found.append(("references", "O-6", f"{name!r} takes {m['input']!r} from {m['carried']!r}, which {ev_name!r} does not carry"))
            elif m.get("field") is not None and m["field"] not in ((ev.get("fields") or {}).get(m["carried"]) or []):
                found.append(("references", "O-6", f"{name!r} takes {m['input']!r} from the field {m['field']!r}, which {ev_name!r} does not carry with {m['carried']!r}"))
        if len(mapped) != len(set(mapped)):
            found.append(("references", "O-6", f"{name!r} fills an input twice from {ev_name!r}"))
        for k, v in ins.items():
            if isinstance(v, dict) and v.get("required") and k not in mapped:
                found.append(("references", "O-6", f"{name!r} leaves its required input {k!r} unfilled when {ev_name!r} starts it"))
        key = key_of(operations.get(name) or {}, states_of)
        if key is not None and not any(isinstance(m, dict) and m.get("input") == key and m.get("carried") == key
                                       and m.get("field") is None for m in i.get("inputs") or []):
            found.append(("references", "O-6", f"{name!r} changes an existing {key!r}, and {ev_name!r} fills its input "
                                               f"{key!r} from no {key!r} it carries (C1)"))
        when = i.get("when")
        if when is not None:
            if not isinstance(when, dict) or set(when) - {"otherwise"} != {"carried", "in"} or not isinstance(when["in"], list) or not when["in"]:
                found.append(("shape", "O-6", f"{name!r}: `when` names `carried` and the states it must stand `in`"))
            elif when["carried"] not in (ev.get("carries") or []):
                found.append(("references", "O-6", f"{name!r} joins on {when['carried']!r}, which {ev_name!r} does not carry (W1)"))
            else:
                life = (states_of.get(when["carried"], {}).get("lifecycle") or {}).get("states") or []
                for s_ in when["in"]:
                    if s_ not in life:
                        found.append(("references", "O-6", f"{name!r} joins on {when['carried']!r} in {s_!r}, which is no lifecycle state of it (W1)"))
                if when["carried"] not in touched(operations.get(name) or {}):
                    found.append(("references", "O-6", f"{name!r} joins on {when['carried']!r}, which it neither reads nor changes (W1)"))
        for o in when.get("otherwise") or [] if isinstance(when, dict) else []:
            if not isinstance(o, dict) or set(o) != {"in", "answer", "reason"} or not isinstance(o["in"], list) or not o["in"] or o["answer"] not in LATE or not o["reason"]:
                found.append(("shape", "O-6", f"{name!r}: each `otherwise` names the states `in`, the `answer`, {' or '.join(LATE)}, and the `reason` (W2)"))
        if ("holds" in i) != ("refuses_with" in i):
            found.append(("shape", "O-6", f"{name!r}: `holds` and `refuses_with` come together"))
        if "holds" in i:
            reads("O-6", f"{name!r}: the condition", i["holds"], {"event"}, "the event")
        if not i.get("reason"):
            found.append(("shape", "O-6", f"{name!r}: the answer gives the `reason` the domain lets {ev_name!r} start it"))
        if any(a_.get("operation") == name and a_.get("account") is True for a_ in answer("B-5")):
            found.append(("references", "O-6", f"{name!r} finds the caller's account, since B-5 names it, and a run an event starts acts for no caller"))
    # deadlines (O-7): time starts an operation on a record that has stood in one state too long. The
    # run takes only the record that waited, which the operation changes (D1)
    seen_waits = set()
    for i in answer("O-7"):
        if not isinstance(i, dict):
            continue
        name, rec, st_ = i.get("operation"), i.get("record"), i.get("state")
        if set(i) != {"operation", "record", "state", "after", "reason"}:
            found.append(("shape", "O-7", f"{name!r}: the answer names `operation`, `record`, `state`, `after` and `reason`"))
            continue
        operation("O-7", "operation", name)
        if (name, rec, st_) in seen_waits:
            found.append(("references", "O-7", f"{name!r} starts on {rec!r} in {st_!r} twice"))
        seen_waits.add((name, rec, st_))
        if rec not in states_of:
            found.append(("references", "O-7", f"{name!r} waits on {rec!r}, which is no C-1 state"))
            continue
        life = states_of[rec].get("lifecycle") or {}
        if st_ not in (life.get("states") or []) or st_ in (life.get("final") or []):
            found.append(("references", "O-7", f"{name!r} waits on {rec!r} in {st_!r}, which is no lifecycle state of it that a record can leave (D1)"))
        if isinstance(i["after"], bool) or not isinstance(i["after"], int) or i["after"] <= 0:
            found.append(("shape", "O-7", f"{name!r}: `after` is a whole number of seconds, more than none (D1)"))
        op = operations.get(name) or {}
        if key_of(op, states_of) != rec:
            found.append(("references", "O-7", f"{name!r} changes no existing {rec!r}, so time cannot hand it the record that waited (D1)"))
        for k, v in (op.get("inputs") or {}).items():
            if isinstance(v, dict) and v.get("required") and k != rec:
                found.append(("references", "O-7", f"{name!r} requires {k!r}, and a run time starts takes only the {rec!r} that waited"))
        if not i.get("reason"):
            found.append(("shape", "O-7", f"{name!r}: the answer gives the `reason` the domain lets time start it"))
        if any(a_.get("operation") == name and a_.get("account") is True for a_ in answer("B-5")):
            found.append(("references", "O-7", f"{name!r} finds the caller's account, since B-5 names it, and a run time starts acts for no caller"))
    # subdomains (B-7): when the ledger names subdomains, each state, link and operation names one of
    # them; when it names none, nothing names one
    subdomains = [s.get("subdomain") for s in answer("B-7") if isinstance(s, dict)]
    if len(set(subdomains)) != len(subdomains):
        found.append(("references", "B-7", "a subdomain is named twice"))
    for qid, key in (("C-1", "state"), ("C-4", "link"), ("O-1", "operation")):
        for i in answer(qid):
            if not isinstance(i, dict):
                continue
            named = i.get("subdomain")
            if subdomains and named not in subdomains:
                found.append(("references", qid, f"{i.get(key)!r} names the subdomain {named!r}, and B-7 names {subdomains}"))
            if not subdomains and named is not None:
                found.append(("references", qid, f"{i.get(key)!r} names the subdomain {named!r}, and B-7 names none"))
    for st in answer("C-1"):
        if isinstance(st, dict) and st.get("same_when", "exactly") not in SAME_WHEN:
            found.append(("references", "C-1", f"{st.get('state')!r}: same_when is one of {', '.join(SAME_WHEN)}"))
    for i in answer("C-6"):
        if not isinstance(i, dict):
            continue
        operation("C-6", "operation", i.get("operation"))
        if i.get("reaches") not in REACHES:
            found.append(("references", "C-6", f"reaches {i.get('reaches')!r}, and the outside systems are {sorted(REACHES)}"))
        if not isinstance(i.get("asks"), str) or not i["asks"]:
            found.append(("references", "C-6", f"asks {i.get('asks')!r}, which names no request; a platform door's `asks` lists each request it answers"))
        mine = set((operations.get(i.get("operation"), {}).get("outcomes") or []))
        for answer_word, o in (i.get("answers") or {}).items():
            if o not in mine:
                found.append(("references", "C-6", f"{i.get('operation')!r} ends {answer_word!r} with {o!r}, which is not an outcome of that operation"))

    # references among the states and actions (template V1). The laws of the kind definitions judge
    # every other relation among states, links and intents (`--laws`).
    for st in answer("C-1"):
        if not isinstance(st, dict):
            continue
        for w in st.get("written_by") or []:
            operation("C-1", f"{st.get('state')}: written_by", w)
        life = st.get("lifecycle")
        for tr in (life.get("transitions") or []) if isinstance(life, dict) else []:
            operation("C-1", f"{st.get('state')}: transition by", tr.get("by"))
    for i in answer("B-5"):
        inputs = set(operations.get(i.get("operation"), {}).get("inputs") or {})
        for n in i.get("on_record") or []:
            if n not in inputs:
                found.append(("references", "B-5", f"{i.get('operation')}: on_record {n!r} is not an input of the operation"))
    for i in answer("C-5"):
        for w in i.get("atomic_with") or []:
            operation("C-5", "atomic_with", w)

    # laws: the declared ledger laws, and the laws of the kind definitions applied to the model view
    contracts, ledger_laws = split_laws(laws or [])
    answers = {qid: q.get("answer") for qid, q in l.items()}
    found += law_findings(answers, ledger_laws)
    if contracts and "C-4" in l:
        found += model_findings(answers, header(ledger).get("identity", ""), contracts)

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
    for kind in ("template", "shape", "requires", "terms", "references", "types", "laws", "model", "decisions", *(["undecided"] if complete else [])):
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


def decisions_at(dec: Path, n: int) -> str:
    """The decision log as it stood at change request `n`. The log only grows, so it then ended with
    its last entry of change request `n` or before. A restated ledger restarts the numbering, and
    its entries follow the earlier ones, so the rule holds there too."""
    text = dec.read_text()
    starts = [m.start() for m in re.finditer(r"^- question: ", text, re.M)]
    crs = [int(m.group(1)) if m else 0 for m in (re.match(r"- question: [^\n]*\n  cr: (\d+)", text[s:]) for s in starts)]
    kept = [i for i, c in enumerate(crs) if c <= n]
    if not kept or kept[-1] == len(starts) - 1:
        return text
    return text[:starts[kept[-1] + 1]] + text[text.rindex("```"):]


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


# The roles a domain's generated artifacts name (`doc/PROJECT_ROLES.md`). The forward-deployed business architect
# proposes each artifact, and the domain owner accepts it. The owner's role word is always
# `<domain>_domain_owner`, whatever words B-1 uses to name the owner.
DOMAIN_PROPOSER = "forward_deployed_business_architect"


def domain_owner(domain: str) -> str:
    """The role word of a domain's owner, as every generated artifact names it."""
    return f"{domain}_domain_owner"


def authority_of(claim, domain: str) -> str:
    """The authority every artifact a domain's ledger generates answers to (B-2): the authority the
    domain is a concern of, or, for a domain that claims authority, its own domain authority."""
    if isinstance(claim, dict) and isinstance(claim.get("concern"), dict) and claim["concern"].get("of"):
        return str(claim["concern"]["of"])
    if isinstance(claim, dict) and isinstance(claim.get("authority"), dict) and claim["authority"].get("basis"):
        return f"{domain}::DPAU_{domain.upper()}"
    raise SystemExit("refused: B-2 claims neither authority, with its basis, nor a concern of a named authority")


def rebase(change: Path, before: Path, release: Path) -> int:
    """Point a change request at the full ledger before it and at the head of its predecessor
    release, or, for a federation, at the identity of the manifest version before it. A platform
    change re-identifies every snapshot, so a change request drafted before it names a baseline that
    no longer exists. Only the header line changes."""
    import json
    d = diff_of(change)
    head = str(release) if re.fullmatch(r"[0-9a-f]{64}", str(release)) else json.loads((release / "release.json").read_text())["head"]
    digest = hashlib.sha256(before.read_bytes()).hexdigest()
    if (d["predecessor"], d["baseline"]) == (digest, head):
        print(f"{change.name} already builds on {head}")
        return 0
    change.write_text(DIFF.sub(f"predecessor: `{digest}` · baseline `{head}`", change.read_text(), count=1))
    print(f"{change.name} now applies to {before.name} {digest[:12]}… and builds on {head}")
    return 0
