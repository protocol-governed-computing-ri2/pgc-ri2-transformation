"""See that the code and `catalogs/RULE_CATEGORIES.md` say the same: the codes, the patterns and the headings.

    python3 -I check_catalog.py
"""
import re
import sys
from itertools import product
from pathlib import Path

here = Path(__file__).resolve()
sys.path.insert(0, str(here.parent.parent))
sys.dont_write_bytecode = True
from catalog import ALIKE, CATEGORIES, CHILD, ENDINGS, KINDS, OVER, SAME, STEPS, TESTS, tests  # noqa: E402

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
numbers = ["an even number into half of it", "an odd number into ‹› times it plus ‹›"]  # each fits one of the shapes
if odd := [w for w in numbers if not any(re.fullmatch(s, w.replace("‹›", "3")) for s in STEPS)] or len(numbers) != len(STEPS):
    wrong.append(f"the code takes other steps than the catalog: {odd}")
for w in [*map(plain, TESTS), *numbers, *map(said_so, [*ENDINGS, OVER]), *SAME, *ALIKE, *KINDS]:
    if not words or w not in re.sub(r"‹[^›]+›", "‹›", words[0]):
        wrong.append(f'the catalog\'s words do not hold "{w}"')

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
print("\n".join(wrong[:20] or [f"the code and the catalog agree on {len(CATEGORIES)} categories and {sum(len(p) for _, _, p in CATEGORIES.values())} patterns, and {count} short texts test alike"]))
sys.exit(bool(wrong))
