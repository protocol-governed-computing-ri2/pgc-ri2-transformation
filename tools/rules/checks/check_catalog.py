"""See that the code and `catalogs/RULE_CATEGORIES.md` say the same: the codes, the patterns and the headings. No code may know a business.

    python3 -I check_catalog.py
"""
import ast
import re
import sys
from itertools import product
from pathlib import Path

here = Path(__file__).resolve()
sys.path.insert(0, str(here.parent.parent))
sys.dont_write_bytecode = True
from catalog import ALIKE, CATEGORIES, CHILD, EXCEPT, KINDS, RUNS_OUT, SAME, TESTS, VALUES, tests  # noqa: E402

text = (here.parents[3] / "catalogs/RULE_CATEGORIES.md").read_text()
wrong = []


def as_written(shape):
    """A shape as the catalog writes it."""
    shape = re.sub(r"\[\{[\w ]+:hidden\}\]", "", shape).replace("\n", " ")
    return re.sub(r"\{([\w ]+)(?::\w+)?\}", r"‹\1›", shape).rstrip(".")


for category, (code, starts, patterns) in CATEGORIES.items():
    m = re.search(rf"^### [\d.]+ {category} · `{code}`\n(.*?)(?=^##)", text, re.S | re.M)
    if not m:
        wrong.append(f"the catalog has no section for {category} with the code {code}")
        continue
    said, now = {}, None
    for p, sentence in re.findall(r"^\| (?:`([\w ]+)`)? *\| (.+) \|$", m[1], re.M):
        now = p or now
        said.setdefault(now, []).append(sentence)
    here_too = {p: [as_written(s) for s in shapes] for p, shapes in patterns.items()}
    for p in sorted(said.keys() | here_too.keys()):
        for s in sorted(set(said.get(p, [])) ^ set(here_too.get(p, []))):
            wrong.append(f"{category}, {p}: only the {'catalog' if s in said.get(p, []) else 'code'} says: {s}")
    if category in CHILD and f"| {category} | {', '.join(f'`{s}`' for s in starts)} |" not in text:
        wrong.append(f"{category}: the catalog's table of headings differs")
words = re.search(r"^## 9\. .*", text, re.S | re.M)
plain = lambda shape: re.sub(r"\(\\d\+\)|\(\\S(?:\(\?: \\S\)\*|\+)\)", "‹›", shape).replace("an?", "a")
said_so = lambda shape: re.sub(r"\((?:\\d\+|\.\+)\)", "‹›", shape)
for w in [*map(plain, TESTS), *map(said_so, [RUNS_OUT, EXCEPT]), *VALUES, *SAME, *ALIKE, *KINDS]:
    if not words or w not in re.sub(r"‹[^›]+›", "‹›", words[0]):
        wrong.append(f'the catalog\'s words do not hold "{w}"')

# the generator serves every business and knows none: no name and no text in its code speaks of one. Comments and descriptions may give examples
BUSINESS = re.compile(r"collatz|(?<![a-z])(even|sequence|largest value|inbox|mailbox|flagged|wallet|kyc|barcode|shop|contact)s?(?![a-z])", re.I)
for path in sorted(here.parent.parent.glob("*.py")):
    tree = ast.parse(path.read_text())
    about = {id(n.body[0].value) for n in ast.walk(tree) if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef)) and n.body and isinstance(n.body[0], ast.Expr)}
    for n in ast.walk(tree):
        said = [n.value] if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in about else [n.id] if isinstance(n, ast.Name) else [n.attr] if isinstance(n, ast.Attribute) else [n.name] if isinstance(n, ast.FunctionDef) else []
        wrong += [f"{path.name}, line {n.lineno}: the generator knows a business: {m[0]}" for t in said for m in [BUSINESS.search(t.replace("_", " "))] if m]

# the words for an email address test what RI-2's own expression tests, over every short text
address = [tests(t) for t in ("one @", "text before the @", "a dot after the @ with text on both sides", "no blank inside")]
once = re.compile(r"^ *[^@ ]+@[^@ ]+[.][^@ ]+ *$")
expressions = [re.compile(m) for c, _ in address for m in re.findall(r"matches\('(.+?)'\)", c)]
count = 0
for n in range(8):
    for t in map("".join, product("a@. \t", repeat=n)):
        if t.strip() != t.strip(" "):
            continue  # a tab at either end: RI-2's expression takes one after a letter, and none after a space
        inside = any(c.isspace() for c in t.strip())
        by_us, by_engine, by_ri2 = all(holds(t) for _, holds in address), all(e.search(t) for e in expressions) and not inside, bool(once.search(t)) and not inside
        count += 1
        if not by_us == by_engine == by_ri2:
            wrong.append(f"an email address: {t!r} is one for our test: {by_us}, for the condition: {by_engine}, for RI-2: {by_ri2}")
print("\n".join(wrong[:20] or [f"the code and the catalog agree on {len(CATEGORIES)} categories and {sum(len(p) for _, _, p in CATEGORIES.values())} patterns, {count} short texts test alike, and the code knows no business"]))
sys.exit(bool(wrong))
