"""The condition language: a small subset of the Common Expression Language (CEL), and the runner
that applies the conditions constitutions define.

A constitution's `conditions` field states each rule that spans artifacts as data. Each entry names
the condition the checker reports, the point where it runs (`over`), the artifacts it ranges over
(`kind`), and CEL expressions: optional `let` bindings, an optional `when` guard, an optional `each`
list, the `check` test, an optional `blame` list and the `says` message. A finding arises for each
artifact, and each item of `each`, where `check` is false. `pgc-ri2-snapshot/SPECIFICATION.md` §6 defines the
subset. It uses only the Python standard library.

Every rule is valid CEL. The subset pins one rule of its own: `&&` and `||` evaluate left to right
and stop early, and any other error stops the checker as a fault. An error never passes a rule.

`matches` accepts a pattern subset of RE2, which `pattern()` defines. One evaluation runs at most
BUDGET steps. An evaluation that runs out faults.
"""
from __future__ import annotations

import re

IDENT = re.compile(r"^[a-z_]+::[A-Z0-9_]+$")


class Fault(Exception):
    """An expression could not be evaluated. The checker stops: an error never passes a rule."""


# ---------- the evaluation budget ----------

BUDGET = 1_000_000
_steps = [0]


# ---------- the pattern subset of `matches` ----------
#
# A pattern is a search, as in RE2: it matches when it matches anywhere in the text, unless `^` and
# `$` anchor it. The subset holds literal characters, `.`, classes `[...]` with ranges and `[^...]`,
# and the quantifiers `*`, `+` and `?`. Every pattern it accepts is valid RE2 with the same meaning.
# Any other syntax faults.

SPECIAL = set("\\()|{}")


def pattern(p: str):
    anchored_start, anchored_end = p.startswith("^"), p.endswith("$") and not p.endswith("\\$")
    body = p[1 if anchored_start else 0: len(p) - 1 if anchored_end else len(p)]
    items, i = [], 0
    while i < len(body):
        c = body[i]
        if c in SPECIAL or c in "^$":
            raise Fault(f"the pattern {p!r} uses {c!r}, which the pattern subset leaves out")
        if c in "*+?":
            raise Fault(f"the pattern {p!r} has a quantifier with nothing before it")
        if c == "[":
            j = body.find("]", i + 2)
            if j < 0:
                raise Fault(f"the pattern {p!r} leaves a class open")
            inner = body[i + 1:j]
            negate = inner.startswith("^")
            inner = inner[1:] if negate else inner
            ranges, k = [], 0
            while k < len(inner):
                if inner[k] in SPECIAL or inner[k] in "[":
                    raise Fault(f"the pattern {p!r} uses {inner[k]!r} in a class, which the subset leaves out")
                if k + 2 < len(inner) and inner[k + 1] == "-":
                    ranges.append((inner[k], inner[k + 2]))
                    k += 3
                else:
                    ranges.append((inner[k], inner[k]))
                    k += 1
            atom = ("class", negate, ranges)
            i = j + 1
        elif c == ".":
            atom, i = ("any",), i + 1
        else:
            atom, i = ("char", c), i + 1
        quant = ""
        if i < len(body) and body[i] in "*+?":
            quant, i = body[i], i + 1
        items.append((atom, quant))
    return anchored_start, anchored_end, items


def _one(atom, ch: str) -> bool:
    if atom[0] == "any":
        return ch != "\n"
    if atom[0] == "char":
        return ch == atom[1]
    inside = any(lo <= ch <= hi for lo, hi in atom[2])
    return inside != atom[1]


def _match_at(items, k: int, text: str, pos: int, anchored_end: bool) -> bool:
    if k == len(items):
        return pos == len(text) or not anchored_end
    atom, quant = items[k]
    if quant == "":
        return pos < len(text) and _one(atom, text[pos]) and _match_at(items, k + 1, text, pos + 1, anchored_end)
    if quant == "?":
        if pos < len(text) and _one(atom, text[pos]) and _match_at(items, k + 1, text, pos + 1, anchored_end):
            return True
        return _match_at(items, k + 1, text, pos, anchored_end)
    end = pos
    while end < len(text) and _one(atom, text[end]):
        end += 1
    low = pos + (1 if quant == "+" else 0)
    for stop in range(end, low - 1, -1):
        if _match_at(items, k + 1, text, stop, anchored_end):
            return True
    return False


def matches(text, p) -> bool:
    if not isinstance(text, str):
        raise Fault(f"matches() needs text, found {text_of(text)[:40]}")
    if not isinstance(p, str):
        raise Fault(f"matches() needs a text pattern, found {text_of(p)[:40]}")
    anchored_start, anchored_end, items = pattern(p)
    starts = [0] if anchored_start else range(len(text) + 1)
    return any(_match_at(items, 0, text, s, anchored_end) for s in starts)


# what Unicode's property `White_Space` holds, as the engine's reader knows it
BLANKS = "\t\n\x0b\x0c\r \x85\xa0\u1680\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000"


def blank_inside(text) -> bool:
    """Whether white space stands between two other characters of a text."""
    if not isinstance(text, str):
        raise Fault(f"blank_inside() needs text, found {text_of(text)[:40]}")
    return any(c in BLANKS for c in text.strip(BLANKS))


# ---------- reading an expression ----------

TOKEN = re.compile(r"""\s*(?:(?P<num>\d+)|(?P<str>"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')|(?P<name>[A-Za-z_]\w*)|(?P<op>&&|\|\||==|!=|<=|>=|[-+*/%<>!?:.,()\[\]{}]))""", re.ASCII | re.DOTALL)
ESCAPE = {"n": "\n", "t": "\t", "r": "\r"}


def unescaped(raw: str) -> str:
    """The text between a string's quotes, as the engine reads it: `\\n`, `\\t` and `\\r` are a new line, a
    tab and a return, and any other character after a backslash stands for itself."""
    return re.sub(r"\\(.)", lambda m: ESCAPE.get(m.group(1), m.group(1)), raw, flags=re.DOTALL)


def tokens(text: str) -> list:
    out, i = [], 0
    while i < len(text):
        if text[i:].strip(" \t\n\r\x0b\x0c") == "":
            break
        m = TOKEN.match(text, i)
        if not m:
            raise Fault(f"cannot read {text[i:i + 20]!r}")
        i = m.end()
        if m.group("num"):
            if int(m.group("num")) > 2**63 - 1:
                raise Fault(f"cannot read {m.group('num')}")
            out.append(("num", int(m.group("num"))))
        elif m.group("str"):
            out.append(("str", unescaped(m.group("str")[1:-1])))
        elif m.group("name"):
            out.append(("name", m.group("name")))
        else:
            out.append(("op", m.group("op")))
    out.append(("end", None))
    return out


BINARY = {"||": 1, "&&": 2, "==": 3, "!=": 3, "<": 3, "<=": 3, ">": 3, ">=": 3, "in": 3,
          "+": 4, "-": 4, "*": 5, "/": 5, "%": 5}


class Parser:
    def __init__(self, text: str):
        self.t, self.i = tokens(text), 0

    def peek(self):
        return self.t[self.i]

    def take(self, kind=None, value=None):
        tok = self.t[self.i]
        if (kind and tok[0] != kind) or (value is not None and tok[1] != value):
            raise Fault(f"expected {value or kind}, found {tok[1]!r}")
        self.i += 1
        return tok

    def parse(self):
        node = self.ternary()
        self.take("end")
        return node

    def ternary(self):
        cond = self.binary(1)
        if self.peek() == ("op", "?"):
            self.take()
            a = self.ternary()
            self.take("op", ":")
            return ("?", cond, a, self.ternary())
        return cond

    def binary(self, level):
        left = self.unary()
        while True:
            tok = self.peek()
            op = tok[1] if tok[0] in ("op", "name") else None
            if op not in BINARY or BINARY[op] < level:
                return left
            self.take()
            left = (op, left, self.binary(BINARY[op] + 1))

    def unary(self):
        if self.peek() == ("op", "!"):
            self.take()
            return ("!", self.unary())
        if self.peek() == ("op", "-"):
            self.take()
            return ("neg", self.unary())
        return self.postfix(self.primary())

    def args(self):
        out = []
        self.take("op", "(")
        while self.peek() != ("op", ")"):
            out.append(self.ternary())
            if self.peek() == ("op", ","):
                self.take()
        self.take("op", ")")
        return out

    def postfix(self, node):
        while True:
            tok = self.peek()
            if tok == ("op", "."):
                self.take()
                name = self.take("name")[1]
                node = ("call", name, [node] + self.args()) if self.peek() == ("op", "(") else ("get", node, name)
            elif tok == ("op", "["):
                self.take()
                key = self.ternary()
                self.take("op", "]")
                node = ("index", node, key)
            else:
                return node

    def primary(self):
        kind, value = self.take()
        if kind in ("num", "str"):
            return ("lit", value)
        if kind == "name":
            if value in ("true", "false", "null"):
                return ("lit", {"true": True, "false": False, "null": None}[value])
            if self.peek() == ("op", "("):
                return ("call", value, self.args())
            return ("var", value)
        if value == "(":
            node = self.ternary()
            self.take("op", ")")
            return node
        if value == "[":
            items = []
            while self.peek() != ("op", "]"):
                items.append(self.ternary())
                if self.peek() == ("op", ","):
                    self.take()
            self.take("op", "]")
            return ("list", items)
        if value == "{":
            pairs = []
            while self.peek() != ("op", "}"):
                k = self.ternary()
                self.take("op", ":")
                pairs.append((k, self.ternary()))
                if self.peek() == ("op", ","):
                    self.take()
            self.take("op", "}")
            return ("map", pairs)
        raise Fault(f"unexpected {value!r}")


_parsed: dict = {}


def parse(text: str):
    if text not in _parsed:
        _parsed[text] = Parser(text).parse()
    return _parsed[text]


# ---------- what an expression asks for, before anything evaluates it ----------

MACROS = ("all", "exists", "filter", "map")
# the values each function takes. `has` takes a field selection, and a comprehension takes a list, a name
# and an expression
TAKES = {"artifacts": 1, "as_list": 1, "blank_inside": 1, "count": 2, "distinct": 1, "duplicates": 1, "flatten": 1, "get": 2,
         "identity_name": 1, "identity_namespace": 1, "join": 2, "keys": 1, "lookup": 4, "matches": 2, "names_in": 1, "reachable": 2,
         "readable": 1, "references": 2, "size": 1, "sorted": 1, "starts_with": 2, "string": 1, "upper": 1, "values": 1}


def _binds(node) -> str | None:
    """The name a comprehension gives each item of its list."""
    return node[2][1][1] if node[0] == "call" and node[1] in MACROS and len(node[2]) == 3 and node[2][1][0] == "var" else None


def _within(node) -> list:
    """The expressions a node holds, in order. The name a comprehension binds is none of them."""
    op = node[0]
    if op in ("lit", "var"):
        return []
    if op == "list":
        return node[1]
    if op == "map":
        return [x for pair in node[1] for x in pair]
    if op == "get":
        return [node[1]]
    if op == "call":
        return [node[2][0], node[2][2]] if _binds(node) else node[2]
    return list(node[1:])


def check(node) -> None:
    """Fault on an expression no evaluation could run, whatever its names hold: a function nobody defines,
    one with too few or too many values, or a pattern outside the subset."""
    if node[0] == "call":
        name, args = node[1], node[2]
        if name == "has":
            if len(args) != 1 or args[0][0] != "get":
                raise Fault("has() takes a field selection")
        elif name in MACROS:
            if not _binds(node):
                raise Fault(f"{name}() takes a list, a name and an expression")
        elif name not in TAKES:
            raise Fault(f"unknown function {name}")
        elif len(args) != TAKES[name]:
            raise Fault(f"{name}() takes {TAKES[name]} values, and gets {len(args)}")
        elif name == "matches" and args[1][0] == "lit" and isinstance(args[1][1], str):
            pattern(args[1][1])
    for x in _within(node):
        check(x)


def _names(node, bound: frozenset, found: set) -> None:
    if node[0] == "var" and node[1] not in bound:
        found.add(node[1])
    if _binds(node):
        _names(node[2][0], bound, found)
        _names(node[2][2], bound | {_binds(node)}, found)
        return
    for x in _within(node):
        _names(x, bound, found)


def readable(text) -> bool:
    """Whether the evaluator can run a text as an expression."""
    if not isinstance(text, str):
        raise Fault(f"readable() needs text, found {text_of(text)[:40]}")
    try:
        check(parse(text))
    except Fault:
        return False
    return True


def names_in(text) -> list:
    """The names an expression takes from outside, each one once."""
    if not isinstance(text, str):
        raise Fault(f"names_in() needs text, found {text_of(text)[:40]}")
    found: set = set()
    _names(parse(text), frozenset(), found)
    return sorted(found)


# ---------- evaluating an expression ----------


def get(value, path: str):
    """The value at a dotted path, or null when any step is absent. Rules read blocks that may be
    malformed through this, and admitted artifacts directly."""
    for step in path.split("."):
        if not isinstance(value, dict) or step not in value:
            return None
        value = value[step]
    return value


def lookup(items, key: str, value, field: str):
    """The `field` of the last entry in `items` whose `key` equals `value`, or null."""
    found = None
    for e in items if isinstance(items, list) else []:
        if isinstance(e, dict) and e.get(key) == value:
            found = e.get(field)
    return found


def text_of(v) -> str:
    return "None" if v is None else ("true" if v is True else "false" if v is False else str(v))


def references(declaration, skip) -> list:
    """The identities a declaration names, outside the fields in `skip`, sorted."""
    found: set = set()

    def walk(v):
        if isinstance(v, str) and IDENT.match(v):
            found.add(v)
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
    walk({k: v for k, v in declaration.items() if k not in (skip or [])} if isinstance(declaration, dict) else declaration)
    return sorted(found)


def reachable(edges, starts) -> list:
    """Every value reached from `starts` along `edges`, a list of [from, to] pairs: the starts first,
    then each value in the order it is first reached."""
    if not isinstance(edges, list) or not isinstance(starts, list):
        raise Fault("reachable() needs a list of [from, to] pairs and a list of starts")
    out = list(dict.fromkeys(starts))
    i = 0
    while i < len(out):
        for e in edges:
            if not (isinstance(e, list) and len(e) == 2):
                raise Fault("reachable() needs a list of [from, to] pairs")
            if e[0] == out[i] and e[1] not in out:
                out.append(e[1])
        i += 1
    return out


def helpers(env: dict) -> dict:
    return {
        "size": len,
        "string": text_of,
        "get": get,
        "lookup": lookup,
        "keys": lambda v: list(v) if isinstance(v, dict) else [],
        "values": lambda v: list(v.values()) if isinstance(v, dict) else [],
        "as_list": lambda v: v if isinstance(v, list) else [],
        "join": lambda items, sep: sep.join(text_of(x) for x in items),
        "sorted": lambda items: sorted(items, key=text_of),
        "distinct": lambda items: list(dict.fromkeys(items)),
        "duplicates": lambda items: sorted({x for x in items if items.count(x) > 1}, key=text_of),
        "count": lambda items, v: items.count(v),
        "reachable": reachable,
        "flatten": lambda items: [x for v in items for x in (v if isinstance(v, list) else [v])],
        "upper": lambda s: s.upper(),
        "starts_with": lambda s, p: isinstance(s, str) and s.startswith(p),
        "blank_inside": blank_inside,
        "readable": readable,
        "names_in": names_in,
        "matches": matches,
        "identity_name": lambda i: i.split("::", 1)[1].split("_", 1)[1],
        "identity_namespace": lambda i: i[:i.index("::")],
        "references": references,
        "artifacts": lambda kind: [b for b in env["admitted"].values() if b["envelope"]["kind"] == kind],
    }


def evaluate(node, env: dict, fns: dict):
    _steps[0] += 1
    if _steps[0] > BUDGET:
        raise Fault(f"the evaluation ran past its budget of {BUDGET} steps")
    op = node[0]
    if op == "lit":
        return node[1]
    if op == "var":
        if node[1] not in env:
            raise Fault(f"unknown name {node[1]}")
        return env[node[1]]
    if op == "list":
        return [evaluate(x, env, fns) for x in node[1]]
    if op == "map":
        return {evaluate(k, env, fns): evaluate(v, env, fns) for k, v in node[1]}
    if op == "get":
        base = evaluate(node[1], env, fns)
        if not isinstance(base, dict) or node[2] not in base:
            raise Fault(f"no field {node[2]} in {text_of(base)[:60]}")
        return base[node[2]]
    if op == "index":
        base, key = evaluate(node[1], env, fns), evaluate(node[2], env, fns)
        try:
            return base[key]
        except (KeyError, IndexError, TypeError):
            raise Fault(f"no entry {text_of(key)}")
    if op == "?":
        return evaluate(node[2] if truth(evaluate(node[1], env, fns)) else node[3], env, fns)
    if op == "!":
        return not truth(evaluate(node[1], env, fns))
    if op == "neg":
        return -evaluate(node[1], env, fns)
    if op == "&&":
        return truth(evaluate(node[1], env, fns)) and truth(evaluate(node[2], env, fns))
    if op == "||":
        return truth(evaluate(node[1], env, fns)) or truth(evaluate(node[2], env, fns))
    if op == "call":
        name, args = node[1], node[2]
        if name == "has":
            target = args[0]
            if target[0] != "get":
                raise Fault("has() takes a field selection")
            base = evaluate(target[1], env, fns)
            return isinstance(base, dict) and target[2] in base
        if name in MACROS and len(args) == 3:
            items = evaluate(args[0], env, fns)
            if not isinstance(items, list):
                raise Fault(f"{name}() needs a list")
            var = args[1]
            if var[0] != "var":
                raise Fault(f"{name}() needs a variable name")
            out = []
            for item in items:
                v = evaluate(args[2], {**env, var[1]: item}, fns)
                out.append((item, v))
            if name == "all":
                return all(truth(v) for _, v in out)
            if name == "exists":
                return any(truth(v) for _, v in out)
            if name == "filter":
                return [item for item, v in out if truth(v)]
            return [v for _, v in out]
        if name not in fns:
            raise Fault(f"unknown function {name}")
        try:
            return fns[name](*[evaluate(a, env, fns) for a in args])
        except Fault:
            raise
        except Exception as e:
            raise Fault(f"{name}(): {e}")
    a, b = evaluate(node[1], env, fns), evaluate(node[2], env, fns)
    if op == "==":
        return a == b
    if op == "!=":
        return a != b
    if op == "in":
        if isinstance(b, (list, dict)):
            try:
                return a in b
            except TypeError:
                return False
        raise Fault(f"in needs a list or a map, found {text_of(b)[:40]}")
    try:
        return {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b, "/": lambda: a // b,
                "%": lambda: a % b, "<": lambda: a < b, "<=": lambda: a <= b, ">": lambda: a > b,
                ">=": lambda: a >= b}[op]()
    except TypeError:
        raise Fault(f"{op} cannot combine {text_of(a)[:30]} and {text_of(b)[:30]}")


def truth(v) -> bool:
    if not isinstance(v, bool):
        raise Fault(f"expected true or false, found {text_of(v)[:40]}")
    return v


# ---------- applying the conditions ----------

def conditions_in(admitted: dict, over: str) -> list:
    """Every condition the admitted constitutions and kind definitions state for the point `over`, in
    admission order. A kind definition's condition ranges over every kind it defines."""
    out = []
    for b in admitted.values():
        kind = b["envelope"]["kind"]
        if kind not in ("platform_constitution", "kind_definition"):
            continue
        for c in b["declaration"].get("conditions", []):
            if c["over"] == over:
                out.append({**c, "kind": [e["kind"] for e in b["declaration"]["defines"]]} if kind == "kind_definition" else c)
    return out


def apply(rules: list, subjects: list, env: dict) -> list:
    """Run each rule over the subjects. Return (blamed identity, finding) pairs. A rule blames its
    subject unless it says otherwise. A rule that cannot be evaluated stops the checker."""
    fns = helpers(env)
    out = []
    for rule in rules:
        for x in subjects:
            if "kind" in rule and get(x, "envelope.kind") not in (rule["kind"] if isinstance(rule["kind"], list) else [rule["kind"]]):
                continue
            _steps[0] = 0
            scope = {**env, "x": x}
            try:
                for binding in rule.get("let", []):
                    scope[binding["name"]] = evaluate(parse(binding["value"]), scope, fns)
                if "when" in rule and not truth(evaluate(parse(rule["when"]), scope, fns)):
                    continue
                items = evaluate(parse(rule["each"]), scope, fns) if "each" in rule else [None]
                for it in items:
                    s = {**scope, "it": it}
                    if truth(evaluate(parse(rule["check"]), s, fns)):
                        continue
                    says = evaluate(parse(rule["says"]), s, fns)
                    blamed = evaluate(parse(rule["blame"]), s, fns) if "blame" in rule else [get(x, "envelope.identity")]
                    for who in blamed:
                        out.append((who, (rule["condition"], rule["at"], says)))
            except Fault as e:
                raise Fault(f"condition {rule['condition']} on {get(x, 'envelope.identity')}: {e}")
    return out
