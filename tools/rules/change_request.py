"""Read the rules and the cases of a change request, and write each rule's sentence above it.

A change request is a parent and a child for each workflow, in one folder. Above `## Authoritative` stand questions and answers,
which this reader never changes, and holds to their template (`template.py`). Below it stand blocks of YAML:

| File | Its blocks |
|---|---|
| Parent | `### Domain`, `### Information model`, `### Shared rules`, `### Where test cases start` |
| Child | `### Rules`, `### Test cases` |

Beside them may stand `CR_<n>_WORK_<WORD>.rs`, the source that somebody wrote for a computation of the parent.

**A child may work as another one does.** `works as` names the other workflow, and the two values that change places in all of its rules and
cases. The child adds only what is its own. A rule or a case under a name that the other one uses takes its place. Each of its rules
rests on the answer that stands in the same place in its own file.

**A later change stands on the ones before it.** Its folder holds only what it changes. A rule under a heading that an earlier change
used takes the place of that rule, and so does a case or a start under an earlier name. Everything else stays. An answer number
belongs to one change, so `from` names answers of its own change.

The fields are the rules. The comments are the machine's: each rule as a sentence, how far a shared rule reaches (its moat), and the
shared rules that also apply to a workflow. Every value is text, a list, or names and values of its own.
"""
import json
import re
from pathlib import Path
from types import SimpleNamespace

from catalog import CATEGORIES, CHILD, MODEL, REST, SHARED, Stop, address, an, patterns_of, place, rules, say
from template import fits, meant

LINE, WIDTH = "## Authoritative", 118
BLOCKS = {"parent": ("Domain", MODEL, REST, "Where test cases start"), "child": ("Rules", "Test cases")}
FRONT = {"parent": ("domain", "why", "owner", "owner decides because", "federation", "trail read by"), "child": ("workflow", "why")}
GIVE, LIKE = "They give", "works as"
ROWS = {GIVE: ({"is", "if left out"}, {"by", "means"}), "fields": ({"is", "always there"}, {"personal", "names"}), "comes": ({"is"}, set()), "gives": ({"is", "always there"}, set())}  # what each row holds, and what it may hold


# ---------- YAML as text


def flow(text):
    """[a, b], {a: b}, "quoted" or plain."""
    text = text.strip()
    if text[:1] in ("[", "{"):
        if text[-1] != {"[": "]", "{": "}"}[text[0]]:
            raise Stop(f"this opens and never closes: {text}")
        parts, depth, quoted, now = [], 0, False, ""
        for c in text[1:-1]:
            quoted ^= c == '"'
            depth += 0 if quoted else (c in "[{") - (c in "]}")
            if c == "," and not depth and not quoted:
                parts, now = [*parts, now], ""
            else:
                now += c
        parts += [now] if now.strip() else []
        return [flow(p) for p in parts] if text[0] == "[" else pairs(split(p.strip()) for p in parts)
    if text[:1] != '"':
        return text
    try:
        return json.loads(text)
    except ValueError:
        raise Stop(f"these quotes do not hold one text: {text}") from None


def split(line):
    """A name and what stands after its colon."""
    if m := re.match(r'("(?:[^"\\]|\\.)*"|.+?):(?: +(.*)|$)', line):
        return flow(m[1]) if m[1][0] == '"' else m[1], m[2] or ""
    raise Stop(f'this line has no "name: value": {line}')


def pairs(found):
    out = {}
    for k, v in found:
        if k in out:
            raise Stop(f'"{k}" stands twice')
        out[k] = flow(v) if isinstance(v, str) else v
    return out


def load(text):
    """A block as names and values."""
    lines = [(len(l) - len(l.lstrip(" ")), l.strip()) for l in text.splitlines() if l.strip() and not l.lstrip().startswith("#")]

    def block(i, depth):
        found = []
        while i < len(lines) and lines[i][0] == depth:
            name, rest = split(lines[i][1])
            i += 1
            deeper = i < len(lines) and lines[i][0] > depth
            if rest == ">-":
                words = []
                while i < len(lines) and lines[i][0] > depth:
                    words.append(lines[i][1])
                    i += 1
                found.append((name, json.dumps(" ".join(words))))
            elif not rest and deeper:
                value, i = block(i, lines[i][0])
                found.append((name, value))
            else:
                found.append((name, rest))
        if i < len(lines) and lines[i][0] > depth:
            raise Stop(f"this line stands too far in: {lines[i][1]}")
        return pairs(found), i

    if not lines:
        return {}
    out, end = block(0, 0)
    if end < len(lines):
        raise Stop(f"this line stands too far out: {lines[end][1]}")
    return out


def scalar(v, exact=False, inside=False):
    """Text as YAML. It takes quotes when it stands for exact words, and when a reader would take it for something else."""
    odd = (not v or v[0] in "-?:,[]{}#&*!|>'\"%@` " or v[-1] in " :" or ": " in v or " #" in v or re.fullmatch(r"(?i)y|n|yes|no|on|off|true|false|null|~|[-+.\d][\d_.:eE+-]*", v)
           or inside and re.search(r"[,\[\]{}]", v) or "\t" in v)
    return json.dumps(v, ensure_ascii=False) if exact or odd else v


def line(v):
    """A list, or a row of a table, on one line."""
    return "[" + ", ".join(scalar(x, inside=True) for x in v) + "]" if isinstance(v, list) else "{" + ", ".join(f"{k}: {scalar(x, inside=True)}" for k, x in v.items()) + "}"


def write(name, value, depth, exact=False):
    pad = "  " * depth
    if isinstance(value, list):
        return [f"{pad}{name}: {line(value)}"]
    if isinstance(value, str):
        text = f"{pad}{scalar(name)}: {scalar(value, exact)}"
        if len(text) <= WIDTH or exact:
            return [text]
        rows = [pad + "  "]
        for w in value.split(" "):
            rows += [pad + "  "] if len(rows[-1]) + len(w) > WIDTH else []
            rows[-1] += w + " "
        return [f"{pad}{name}: >-", *(r.rstrip() for r in rows)]
    return [f"{pad}{scalar(name)}:", *(l for k, v in value.items() for l in write(k, v, depth + 1, k == "words"))]


def table(name, rows, depth=0):
    """Entries, or what we keep: one line for each."""
    pad = "  " * (depth + 1)
    out = [f"{'  ' * depth}{name}:"]
    for k, row in rows.items():
        one = f"{pad}{k}: {line(row)}"
        out += [one] if len(one) <= WIDTH else write(k, row, depth + 1)
    return out


# ---------- a change request


class File:
    """One file of a change request: a parent or a child."""
    def __init__(self, path):
        self.path, self.name, self.text = path, path.name, path.read_text()
        self.kind = "parent" if re.match(r"CR_\d+_PARENT_", path.name) else "child"
        self.number = int(path.name.split("_")[1])
        self.op = re.sub(r"^CR_\d+_|\.md$", "", path.name).lower()
        if self.text.count(f"\n{LINE}\n") != 1:
            raise Stop(f"{self.name}: it must hold one line that says {LINE}")
        above, below = self.text.split(f"\n{LINE}\n")
        if not (title := re.match(r"# CR_\d+ · (.+)\n", above)):
            raise Stop(f"{self.name}: its first line must give the change and its title")
        self.above, self.title, self.answers = above, title[1], re.findall(r"`(Q\d+\.\d+)`", above)
        self.lists = re.findall(r"\| ([^|]+?) \| [^|]+ \| \[[^]]+\]\(([^)]+)\) \|", above)  # a parent's workflows, each with its file
        found = re.findall(r"### ([^\n]+)\n\n```yaml\n(.*?)```\n", below, re.S)
        if tuple(h for h, _ in found) != BLOCKS[self.kind] or re.sub(r"### [^\n]+\n\n```yaml\n.*?```\n", "", below, flags=re.S).strip():
            raise Stop(f"{self.name}: below {LINE}, a {self.kind} holds {' and '.join(BLOCKS[self.kind])}, each as one block of YAML, and nothing else")
        try:
            *blocks, cases = (load(text) for _, text in found)
        except Stop as e:
            raise Stop(f"{self.name}: {e}") from None
        self.block, self.homes = {}, {}  # the names of every block but the last, and the block of each
        for (heading, _), block in zip(found, blocks):
            if twice := self.block.keys() & block.keys():
                raise Stop(f'{self.name}: "{sorted(twice)[0]}" stands in two blocks')
            self.block |= block
            self.homes |= dict.fromkeys(block, heading)
        kind = "starts" if self.kind == "parent" else "cases"
        if cases.keys() != {kind}:
            raise Stop(f"{self.name}: its last block holds {kind}")
        self.cases = cases[kind] or {}

    def rewritten(self, blocks):
        """The file with another text for each block of its rules."""
        text = self.text
        for heading, block in blocks.items():
            head = f"### {heading}\n\n```yaml\n"
            before, rest = text.split(head)
            text = before + head + block + rest[rest.index("```\n"):]
        return text


def joined_file(old, new):
    """A file of an earlier change with a later one on top of it."""
    base = old or SimpleNamespace(block={}, cases={}, parts=[])
    if old and LIKE in new.block and LIKE not in old.block:
        raise Stop(f"{new.name}: {LIKE}: an earlier change gave this workflow rules of its own")
    if old and new.title != old.title and new.kind == "child":
        raise Stop(f'{new.name}: it calls the workflow "{new.title}", and an earlier change "{old.title}"')
    return SimpleNamespace(name=new.name, kind=new.kind, op=new.op, title=new.title, block={**base.block, **new.block}, cases={**base.cases, **new.cases}, parts=[*base.parts, new])


def swapped(value, words):
    """A rule, or a part of one, with each word in place of its partner. An article follows its word."""
    if isinstance(value, dict):
        return {swapped(k, words): swapped(v, words) for k, v in value.items()}
    if isinstance(value, list):
        return [swapped(v, words) for v in value]
    any_of = "|".join(map(re.escape, words))
    return re.sub(rf"\b(?:([Aa])n? )?({any_of})\b", lambda m: m[1] + an(words[m[2]])[1:] if m[1] else words[m[2]], value)


def in_place(theirs, mine):
    """Each answer of one file, and the answer that stands in the same place in another: the second under Q10 by the second under Q10."""
    by = lambda f: {q: [a for a in f.answers if a.split(".")[0] == q] for q in dict.fromkeys(a.split(".")[0] for a in f.answers)}
    a, b = by(theirs), by(mine)
    if odd := [q for q in {**a, **b} if len(a.get(q, [])) != len(b.get(q, []))]:
        raise Stop(f"{mine.name}: {LIKE}: it gives {len(b.get(odd[0], []))} answers to {odd[0]}, and {theirs.name} gives {len(a.get(odd[0], []))}, so nobody can tell which answer a rule rests on")
    return {x: y for q in a for x, y in zip(a[q], b[q])}


def followed(f, whole):
    """A child with every rule and case that it has: its own, and those of the workflow that it works as."""
    if not (row := f.block.get(LIKE)):
        return f
    model, new, old = next((m for m in whole if m.title == row["workflow"]), None), row["with"], row["in place of"]
    if not model or LIKE in model.block:
        raise Stop(f'{f.name}: {LIKE}: no workflow with rules of its own is called "{row["workflow"]}"')
    if swapped(model.title, {old: new, new: old}) != f.title:
        raise Stop(f'{f.name}: {LIKE}: with {new} in place of {old}, "{model.title}" does not become "{f.title}"')
    block, cases = {}, {}
    for part in model.parts:
        mine = next((p for p in f.parts if p.number == part.number), f.parts[0] if part is model.parts[0] else None)
        places = in_place(part, mine) if mine else {}
        for there, here in ((part.block, block), (part.cases, cases)):
            for name, x in swapped({k: v for k, v in there.items() if not isinstance(v, str)}, {old: new, new: old, model.op: f.op}).items():
                here[name] = {**x, "from": [places.get(a, a) for a in x["from"]]} if "from" in x else x
    front = {k: v for k, v in f.block.items() if isinstance(v, str)}
    return SimpleNamespace(**{**vars(f), "block": {**front, **block, **{k: v for k, v in f.block.items() if k != LIKE}}, "cases": {**cases, **f.cases}})


def odd_name(files, number):
    return [f.name for f in files if not f.name.startswith(f"CR_{number}_")]


class ChangeRequest:
    """A parent, and its children in the order in which it lists them."""
    def __init__(self, folder):
        folder = Path(folder)
        files = [File(p) for p in sorted(folder.glob("CR_*.md"))]
        parents = [f for f in files if f.kind == "parent"]
        if len(parents) != 1:
            raise Stop(f"{folder}: it holds {len(parents)} parents, and a change request has one")
        self.folder, self.parent, there = folder, parents[0], {f.name: f for f in files if f.kind == "child"}
        number = re.fullmatch(r"(.*_)(\d+)", folder.resolve().name)
        if not number or odd_name(files, number[2]):
            raise Stop(f"{folder}: its name ends in the number of the change, and each file starts with that number")
        self.number = int(number[2])
        self.before = ChangeRequest(folder.resolve().with_name(f"{number[1]}{self.number - 1}")) if self.number else None
        listed = {name: title for title, name in self.parent.lists if name != self.parent.name}
        if odd := sorted(listed.keys() ^ there.keys()):
            raise Stop(f"{self.parent.name}: {odd[0]} stands {'in its table, and not in the folder' if odd[0] in listed else 'in the folder, and not in its table'}")
        self.children = [there[n] for n in listed]
        for f in self.children:
            if not listed[f.name] == f.title == f.block.get("workflow"):
                raise Stop(f'{f.name}: the parent calls it "{listed[f.name]}", its first line "{f.title}", and its rules "{f.block.get("workflow")}"')
        self.files = [self.parent, *self.children]
        known = {c.op for c in self.before.stated} if self.before else set()
        for f in self.files:
            self.check(f, f.op in known or f.kind == "parent" and self.before)
        homes = {}
        for f in self.files:
            for a in f.answers:
                if homes.setdefault(a, f) is not f:
                    raise Stop(f"{a} stands in {homes[a].name} and in {f.name}, and an answer stands in one file")
        self.answers = homes
        self.works = {re.sub(r"^CR_\d+_WORK_|\.rs$", "", p.name).lower(): p.read_text() for p in sorted(folder.glob("CR_*_WORK_*.rs"))}  # the source that somebody wrote for a computation
        for f in self.files:
            for c, text in fits(f.name, f.kind, f.title, f.above, not self.before):
                if (named := meant(text)) is None or (odd := [a for a in named if a not in homes]):
                    raise Stop(f"{f.name}: {c}: no answer has the number {odd[0] if named else text}")
        for f, name, rule in self.rests():
            if odd := [a for a in rule.get("from", []) if a not in homes]:
                raise Stop(f"{f.name}: {name}: it rests on {odd[0]}, and no answer has that number")
        self.compose()

    def compose(self):
        """The parent and the children as they stand after this change."""
        old, new = self.before, {f.op: f for f in self.children}
        if old and self.parent.block["domain"] != old.whole_parent.block["domain"]:
            raise Stop(f"{self.parent.name}: it changes {self.parent.block['domain']}, and the change before it is about {old.whole_parent.block['domain']}")
        self.whole_parent = joined_file(old and old.whole_parent, self.parent)
        self.stated = [joined_file(c, new[c.op]) if c.op in new else c for c in (old.stated if old else [])]
        self.stated += [joined_file(None, f) for op, f in new.items() if op not in {c.op for c in self.stated}]
        self.whole = [followed(f, self.stated) for f in self.stated]
        self.written = {**(old.written if old else {}), **self.works}
        for f in (self.whole_parent, *self.whole):
            places = {}
            for name, r in rules(f.block).items():
                if places.setdefault(at := address(r["category"], name), name) != name:
                    raise Stop(f"{f.name}: {places[at]} and {name} share the address {at}")

    def check(self, f, again=False):
        """What a pattern cannot see: a front that lacks a line, a rule in the wrong home, or under the wrong heading, and an identity that a
        machine builds. A front that states again what an earlier change said may leave lines out."""
        if built := re.search(r"\w*::[A-Z]{4}_\w+|\b[DPF][PBE][A-Z]{2}_\w+", json.dumps([f.block, f.cases], ensure_ascii=False)):
            raise Stop(f"{f.name}: it names {built[0]}, an identity that a machine builds. A rule speaks in the words of the business")
        front = {k for k, v in f.block.items() if isinstance(v, str)}
        if odd := ({*FRONT[f.kind][:1]} - front | front - {*FRONT[f.kind], "question"} if again else {*FRONT[f.kind]} ^ (front - {"question"})):
            raise Stop(f"{f.name}: its front must hold {', '.join(FRONT[f.kind])}. Look at: {', '.join(sorted(odd))}")
        if loose := [k for k, v in f.block.items() if not isinstance(v, str) and k not in (GIVE, LIKE) and not (isinstance(v, dict) and "category" in v)]:
            raise Stop(f"{f.name}: {loose[0]}: a rule names its category")
        if LIKE in f.block and (f.kind == "parent" or not isinstance(f.block[LIKE], dict) or f.block[LIKE].keys() != {"workflow", "with", "in place of"}):
            raise Stop(f"{f.name}: {LIKE}: it stands in a child, and names the workflow, the value to take, and the one in whose place it stands")
        if f.kind == "parent" and (odd := [k for k, v in f.block.items() if (isinstance(v, str)) != (f.homes[k] == BLOCKS["parent"][0])]):
            raise Stop(f"{f.name}: {odd[0]}: the first block holds the lines about the domain, and the others hold rules")
        places, home = {}, SHARED if f.kind == "parent" else CHILD
        for name, r in rules(f.block).items():
            say(f"{f.name}: {name}", r)
            if r["category"] not in home:
                raise Stop(f"{f.name}: {name}: a {r['category'].lower()} belongs in {'the parent' if r['category'] in SHARED else 'the child of one workflow'}")
            if f.kind == "parent" and f.homes[name] != place(r)[0]:
                raise Stop(f"{f.name}: {name}: it belongs under ### {place(r)[0]}")
            starts = CATEGORIES[r["category"]][1]
            if starts and name.split(" · ")[0] not in starts:
                raise Stop(f"{f.name}: {name}: the heading of a {r['category'].lower()} starts with {' or '.join(starts)}")
            if r["category"] == "Grant" and (name.split(" · ")[0] == "Who may learn") != ("may learn" in r):
                raise Stop(f"{f.name}: {name}: Who may learn heads a grant to learn, and Who may heads any other")
            if (at := address(r["category"], name)) in places:
                raise Stop(f"{f.name}: {places[at]} and {name} share the address {at}")
            places[at] = name
            if r["category"] == "Guard" and "otherwise" not in r:
                raise Stop(f"{f.name}: {name}: a guard says what people see when it fails")
            if r["category"] in ("Grant", "Trigger", "Ban", "Trust") and "because" not in r:
                raise Stop(f"{f.name}: {name}: a {r['category'].lower()} gives its reason")
        kept = [("comes" if p == "comes from" else at, x[at]) for r in rules(f.block).values() for p, x in patterns_of(r).items() for at in ("fields", "gives") if isinstance(x.get(at), dict)]
        for kind, rows in [(GIVE, f.block.get(GIVE) or {}), *kept]:
            for k, row in rows.items():
                need, may = ROWS[kind]
                if not isinstance(row, dict) or need - row.keys() or row.keys() - need - may:
                    raise Stop(f"{f.name}: {kind}, {k}: a row holds {' and '.join(sorted(need))}, and may hold {' and '.join(sorted(may))}")

    def rests(self):
        """Everything that may rest on an answer: each rule and each case."""
        for f in self.files:
            yield from ((f, n, r) for n, r in rules(f.block).items())
            yield from ((f, n, c) for n, c in f.cases.items() if isinstance(c, dict))

    def questions(self):
        """Every open question: the file, the rule, and what to ask."""
        return [(f, n, r["question"]) for f in (self.whole_parent, *self.whole) for n, r in [("the front", f.block), *rules(f.block).items()] if "question" in r]

    def texts(self, domain):
        """Each file with its sentences written again."""
        return {f: f.rewritten(self.dump(f, domain)) for f in self.files}

    def dump(self, f, domain):
        """The blocks of a file's rules as text: their fields, and the comments that the machine writes from them."""
        blocks, section = {h: [] for h in BLOCKS[f.kind][:-1]}, None
        for name, value in f.block.items():
            out = blocks[f.homes[name]]
            if isinstance(value, str):
                out += write(name, value, 0)
            elif name == GIVE:
                out += ["", *table(name, value)]
            elif name == LIKE:
                out += ["", f"# It works as {value['workflow']} does, with {value['with']} in place of {value['in place of']}:"]
                out += [f"#   {l}" for n, r in domain.workflows[f.title].rules.items() if n not in f.block for s in say(n, r) for l in s.split("\n")] + write(name, value, 0)
            else:
                if f.kind == "parent" and section != place(value):
                    section = place(value)
                    out += ["", f"# ---- {section[1]} ----"]
                out += ["", *(f"# {l}" for s in say(name, value) for l in s.split("\n"))]
                out += [f"# {domain.moat(name)}"] if f.kind == "parent" else [f"# {s}" for s in domain.waiting(f.block["workflow"], name)] if "event" in value.get("starts when", {}) else []
                out.append(f"{scalar(name)}:")
                for k, v in value.items():
                    if k in patterns_of(value):
                        out += [f"  {scalar(k)}:", *(l for a, b in v.items() for l in (table(a, b, 2) if isinstance(b, dict) else write(a, b, 2, a == "words")))]
                    else:
                        out += write(k, v, 1, k == "otherwise" and value["category"] != "Duty")
        if f.kind == "child":
            reach, wide = domain.reaching(f.block["workflow"])
            if alike := [x for x in self.stated if x.block.get(LIKE, {}).get("workflow") == f.title]:
                out += ["", "# ---- Workflows that work as this one does ----"] + [f"# {x.title}: {x.block[LIKE]['with']} in place of {x.block[LIKE]['in place of']}." for x in alike]
            out += ["", "# ---- Shared rules that also apply ----"] + [f"# {n}: {' '.join(say(n, r))}".replace("\n", " ") for n, r in reach.items()]
            out += [f"# With every workflow: {' · '.join(wide)}."] if wide else []
        return {h: "\n".join(out).lstrip("\n") + "\n" if out else "" for h, out in blocks.items()}
