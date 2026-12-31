"""The ten categories of rule, the sentence that each rule makes, and the words that a field may hold.

`catalogs/RULE_CATEGORIES.md` defines them for people, and `check_catalog.py` holds the two to one another. A pattern gives the
fields of a rule and the sentence that says them. {slot} holds a field, [ ] stands only when its fields do, and a pattern may have
several shapes. No pattern names a business.
"""
import json
import re


class Stop(Exception):
    """The change requests say something that the generator cannot read in exactly one way, or cannot build."""


# each category: its code, what its headings start with, and its patterns. The first five belong to one workflow, the others are shared
CHILD = {
    "Grant": ("RGNT", ("Who may", "Who may learn"), {
        "may": ['{who} may {workflow}[ for {for}][ only as {as:a} at "{at}"][ only when they signed in with its {signed in with}]'],
        "may learn": ["{who} may learn that another {another} holds the same {same:any}", "{who} may learn the {what:and} of {of}"]}),
    "Trigger": ("RTRG", ("On its own",), {
        "starts when": ['it starts when "{event}" is announced',
                        'it starts when {member} asks for "{request}"[, giving {fields:the}][, and we answer within {answer within}, while the asker {the asker}]',
                        'it starts when the answer to {service} is "{answer}"',
                        'it starts when {record:a} has stood at "{stage}" for {time}']}),
    "Guard": ("RGUA", ("We check",), {
        "must be at": ["the {record} must be at {stages:quoted}", "the {record} must be at any stage but {any stage but:quoted}"],
        "must be": ["the {entry} must be {value}"],
        "must exist": ["there must be such {record:a}[, at {stages:quoted}]"],
        "must answer": ['{service} must answer "{answer}", for {fields:the}.\nIt gives {gives:the}']}),
    "Action": ("RACT", ("Then, all or nothing",), {
        "worked out": ["{what:the} is worked out, and the rest happens only when {when}"],
        "saved": ['a new {record} is saved, at "{stage}"[, with {fields:the}]'],
        "moves": ['the {record} moves to "{stage}"[, and keeps {keeps:the}]', 'every {every} of the {of} moves to "{stage}"'],
        "becomes": ["the {record}'s {field} becomes {value}"],
        "erased": ["the {record}'s {fields:and} is erased", "{what} is erased"],
        "announced": ['"{event}" is announced[, with {fields:the}]'],
        "asked": ["{service} is asked for[, with {fields:the}]", "{who} is asked to {to}[, with {fields:the}]"]}),
    "Response": ("RRSP", ("They see",), {
        "says": ['they see "{words}"', 'when we keep no such {no such}, they see "{words}"', 'when {when}, they see "{words}"[ and the {card}]',
                 'when {who} gives "{answer}", {so}, and they see "{words}"'],
        "adds": ['when {when}, they also see "{words}"', 'when {who} gives "{answer}", {so}, and they also see "{words}"'],
        "sees": ["they see the {card}[ of each {of each}][ that belongs to {belonging to}][, at {stages:quoted}][, at any stage but {any stage but:quoted}]"
                 "[, narrowed by the {narrowed by:and} they give][, {order}][, and whether {and whether}]"],
        "answers": ['the answer is "{words}"[ when {when}]', "the answer is {value}[ when {when}]"]}),
}
SHARED = {
    "Definition": ("RDEF", (), {
        "one of": ["{word:a} is one of: {values:list}"],
        "true when": ["{thing} is {word} when {condition}"],
        "has": ["{word:a} has {tests:and}"],
        "shows": ["the {card} shows: {fields:list}"],
        "computed": ["{word:the} is worked out from {from:the}.\nIt gives {gives:the}.\nIt ends in one of these ways: {ends when:list}.\n"
                     "The machine cannot read how, and the cases judge it: {how}"],
        "means": ['to {verb} {record:a} is to bring it to "{stage}"'],
        "stands for": ["{word:a} stands for one {record}.\nEach other domain gets its own, and only we can tell which {record} it names"],
        "kept": ["we keep each {record} under {under:a}, which we give and which never changes.[ It belongs to its {belongs to}.]\nIt is at {stages:quoted}, and "
                 '{final:quoted} is final.\nIt starts at "{starts at}"[, and may move {moves:moves}][{fields:hidden}]'],
        "known": ["{who} is {as}.\nWe know {who} by {by}.\nThat lasts {lasts}"],
        "subdomain": ["the {subdomain} subdomain keeps each {keeps:and}.\nIt holds {holds}", "the {subdomain} subdomain keeps no record.\nIt holds {holds}"],
        "reached": ["{who} is {as}, which no domain runs.\nWe reach it through {through}[, and wait at most {wait} for an answer]"],
        "comes from": ["each {word} comes from {from}, and we keep none of it[{fields:hidden}]"],
        "reads": ['{word:a} reads "{text}", under the subject "{subject}"']}),
    "Constraint": ("RCON", (), {
        "unique": ["two {record}s must never hold the same {field:any}[, while both are at {while at:quoted}]"],
        "never changed": ["we must never change {record:a}'s {field}"],
        "proved first": ["{who} must prove {record:a}'s {field:any} before we keep it"],
        "list limit": ["a list must never show more than {number} {record}s"],
        "never announced": ["an announcement must never carry {record:a}'s {field:any}"],
        "never deleted": ["we must never delete {what}"]}),
    "Ban": ("RBAN", (), {
        "nobody may": ["nobody may {acts:any} for {for}"],
        "nobody may ask": ["nobody may ask for {what} unless {unless}"],
        "nobody may see": ["nobody may see {record:a}'s {field:any}"],
        "nobody may hold": ["nobody may hold the roles {roles:and} together"]}),
    "Duty": ("RDTY", (), {
        "when": ['when "{event}" is announced, {who} must {action}[ for each {for each}] within {time}',
                 'when {at} announces "{event}", {who:and} must {action} within {time}']}),
    "Trust": ("RTRT", (), {
        "trust": ["to know {to know:and}, we trust that {what}.\nWe look again when {moment}"]}),
}
CATEGORIES = {**CHILD, **SHARED}
# where a shared rule stands in the parent: its block, its section, and the patterns or the category that belong there. The first that fits holds it
MODEL, REST = "Information model", "Shared rules"
SECTIONS = [(MODEL, "What values are valid", {"has", "one of", "true when"}), (MODEL, "What we keep, and how it may change", {"subdomain", "kept", "means"}),
            (MODEL, "What is always true of it", {"unique", "never changed", "never deleted"}),
            (REST, "What other words mean, and who is who", "Definition"), (REST, "What is always true", "Constraint"), (REST, "What nobody may do or see", "Ban"),
            (REST, "What must follow", "Duty"), (REST, "What we trust", "Trust")]
ANY_OTHER = "any other stage"  # the row of a record's moves that speaks for every stage but the one it leads to
LINES = ("category", None, "otherwise", "question", "because", "examples", "from")  # the order of the lines in a rule. None stands for its pattern


# ---------- names and addresses


def snake(text):
    """A name as the machine writes it."""
    return re.sub(r"\W+", "_", text.strip()).strip("_").lower()


def address(category, heading):
    """The code and the name of a rule, such as RGNT/person. A heading without a name of its own ends at the code."""
    code, starts, _ = CATEGORIES[category]
    part, dot, rest = heading.partition(" · ")
    name = snake(heading) if not starts else ("learn_" if part == "Who may learn" else "") + snake(rest) if dot else ""
    return f"{code}/{name}" if name else code


# ---------- how a record may move


def ways(kept):
    """The stages that a record may move to, from each stage. One row may speak for any other stage."""
    rows = dict(kept.get("moves", {}))
    everywhere = rows.pop(ANY_OTHER, [])
    return {s: [*rows.get(s, []), *(x for x in everywhere if x != s and x not in rows.get(s, []))] for s in kept["stages"]}


def last(kept):
    """The stages that no move leaves."""
    return [s for s, to in ways(kept).items() if not to]


# ---------- the sentence of a rule


def an(noun):
    return ("an " if re.match(r"[aeio]|hour|u(?!s|ni)", noun, re.I) and not noun.startswith("one") else "a ") + noun


def the(noun):
    return noun if re.fullmatch(r"[a-z]+(?:_[a-z]+)+", noun) or noun.startswith(("only ", "the ", "every ")) else "the " + noun


def bare(noun):
    """A noun without its article."""
    return re.sub(r"^(?:an?|the) ", "", noun)


def joined(items, last):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + f" {last} {items[-1]}"


def show(slot, value):
    items = list(value) if isinstance(value, (list, dict)) else [value]
    return {"": lambda: joined(items, "and"), "a": lambda: an(value), "the": lambda: joined([the(i) for i in items], "and"), "and": lambda: joined(items, "and"),
            "list": lambda: ", ".join(items), "any": lambda: joined(items, "or"), "quoted": lambda: joined([f'"{i}"' for i in items], "or"), "hidden": lambda: "",
            "moves": lambda: "; ".join(f"from {k if k == ANY_OTHER else json.dumps(k, ensure_ascii=False)} to {show('quoted', to)}" for k, to in value.items())}[slot]()


def slots(shape):
    return {m[1] for m in re.finditer(r"\{([\w ]+)(?::\w+)?\}", shape)}


def fill(shape, fields):
    """A shape with its fields in place, or nothing when the fields are not those of the shape."""
    if not slots(re.sub(r"\[[^]]*\]", "", shape)) <= fields.keys() <= slots(shape):
        return None
    if any(slots(part) & fields.keys() and slots(part) - fields.keys() for part in re.findall(r"\[[^]]*\]", shape)):
        return None  # half of an optional part
    text = re.sub(r"\[([^]]*)\]", lambda m: m[1] if slots(m[1]) <= fields.keys() else "", shape)
    text = re.sub(r"\{([\w ]+)(?::(\w+))?\}", lambda m: show(m[2] or "", fields[m[1]]), text)
    if text.endswith(" is erased") and isinstance(fields.get("fields"), list) and len(fields["fields"]) > 1:
        text = text[:-len("is erased")] + "are erased"
    text = text if re.match(r"\w+_", text) else text[0].upper() + text[1:]
    return text if text.endswith('."') else text + "."


def one_line(sentences):
    return " ".join(sentences).replace("\n", " ")


def patterns_of(rule):
    """The patterns that a rule uses, each with its fields. An action may use several, any other rule one."""
    return {k: v for k, v in rule.items() if k in CATEGORIES[rule["category"]][2]}


def place(rule):
    """The block and the section of the parent that hold a shared rule."""
    return next((block, title) for block, title, holds in SECTIONS if rule["category"] == holds or not isinstance(holds, str) and holds & rule.keys())


def pattern(rule):
    (p, fields), = patterns_of(rule).items()
    return p, fields


def rules(block):
    """The rules among everything that a block of YAML holds."""
    return {k: v for k, v in block.items() if isinstance(v, dict) and "category" in v}


def say(heading, rule):
    """Each sentence of a rule."""
    if rule["category"] not in CATEGORIES:
        raise Stop(f"{heading}: no category is called {rule['category']}")
    known, found = CATEGORIES[rule["category"]][2], patterns_of(rule)
    if extra := rule.keys() - found.keys() - set(LINES):
        raise Stop(f"{heading}: a {rule['category'].lower()} has no line called {', '.join(sorted(extra))}")
    if not found or len(found) > 1 and rule["category"] != "Action":
        raise Stop(f"{heading}: one pattern of {rule['category']} must fit, and {len(found)} do")
    out = []
    for p, fields in found.items():
        if not isinstance(fields, dict):
            raise Stop(f"{heading}: {p} holds no fields")
        if hollow := [k for k, v in fields.items() if not v]:
            raise Stop(f"{heading}: {hollow[0]} holds nothing")
        if p == "kept":
            if missing := {"stages", "starts at"} - fields.keys():
                raise Stop(f"{heading}: {p} also says: {', '.join(sorted(missing))}")
            if "final" in fields:
                raise Stop(f"{heading}: no rule says which stage is final. It is one that no move leaves")
            fields = {**fields, "final": last(fields) or ["no stage"]}
        said = [s for shape in known[p] if (s := fill(shape, fields))]
        if len(said) != 1:
            raise Stop(f"{heading}: {p} does not take exactly these lines: {', '.join(fields)}")
        out += said
    return out


# ---------- the words that a field may hold. Each test says how the engine makes it, and how we make it ourselves


def _marks(text):
    marks = text.split(" ")
    if odd := [m for m in marks if len(m) != 1 or m in "\\()|{}[]^-"]:
        raise Stop(f'the machine cannot test for "{odd[0]}"')
    return marks


def _mark(word):
    return _marks({"dot": "."}.get(word, word))[0]


TESTS = {  # by its words: the condition over an entry {x}, and the same test in Python
    r"at most (\d+) characters": lambda n: (f"size({{x}}) <= {n}", lambda t: len(t) <= int(n)),
    r"none of (\S(?: \S)*)": lambda m: (f"!{{x}}.matches('[{''.join(_marks(m))}]')", lambda t: not set(_marks(m)) & set(t)),
    r"one (\S+)": lambda m: (f"{{x}}.matches('^[^{_mark(m)}]*[{_mark(m)}][^{_mark(m)}]*$')", lambda t: t.count(_mark(m)) == 1),
    r"text before the (\S+)": lambda m: (f"{{x}}.matches('[^{_mark(m)} ][{_mark(m)}]')", lambda t: any(a not in (" ", _mark(m)) and b == _mark(m) for a, b in zip(t, t[1:]))),
    r"an? (\S+) after the (\S+) with text on both sides": lambda dot, m: (
        f"{{x}}.matches('[{_mark(m)}].*[^{_mark(m)} ][{_mark(dot)}][^{_mark(m)} ]')",
        lambda t: any(b == _mark(dot) and not {a, c} & {" ", _mark(m)} for a, b, c in zip(*(t[t.find(_mark(m)) + 1:][i:] for i in range(3)))) and _mark(m) in t),
    # an entry that passes one of the next two is a whole number from 1
    r"only digits and no 0 at the start": lambda: ("{x}.matches('^[1-9][0-9]*$')", lambda t: re.fullmatch("[1-9][0-9]*", t) is not None),
    r"only digits and no 0 at the start between any spaces": lambda: ("{x}.matches('^ *[1-9][0-9]* *$')", lambda t: re.fullmatch(" *[1-9][0-9]* *", t) is not None),
    r"an email address at the start": lambda: ("{x}.matches('^ *[^@ ,]+@[^@ ,]+')", lambda t: re.match(" *[^@ ,]+@[^@ ,]+", t) is not None),
    r"no blank inside": lambda: ("!blank_inside({x})", lambda t: not any(c.isspace() for c in t.strip())),
}
SAME = {"only letter case or the spaces at either end differ": ("lower_case_trimmed", lambda t: t.strip().lower())}  # how we keep a value, so that two compare
ALIKE = {"only letter case or the spaces at either end differ, and we keep each as given": SAME["only letter case or the spaces at either end differ"][1]}  # how we compare a field that keeps what they gave
RUNS_OUT = r"the (.+) runs out"  # an ending of a computation that takes no more steps than an entry says
VALUES = {"a whole number": {"holds": "number"}, "a list of whole numbers": {"holds": "list", "of": "number"}}  # what a computation gives
ALWAYS, EXCEPT = "yes", r"except when (.+)"  # whether a value is there, however the computation ends
LARGEST_NUMBER = 2 ** 53 - 1  # the largest number that the platform carries
KINDS = {"another domain": "member", "a role": "role", "somebody who signed in": "person"}  # who a party is
PROOFS = {"the email address they prove": "mailed_link", "its key": "member_key"}  # how we know somebody, and the credential that the platform checks
SIGNED_IN = r"the reference that (\w+) gives"  # another domain signs them in
MEANWHILE = {"waits": "interactive", "goes on": "queued"}  # what a domain does while we answer it, and how its request travels
WITHOUT_GRANT = {"what": "a workflow", "unless": "a grant lets them"}  # the one thing that nobody may ask for
TEXTS = ("text", "yes or no")  # text is kept and compared exactly
ANYONE, THEMSELVES_TOO = "anyone", "anyone, themselves included"  # for whom a role may act
GIVEN, FREE = "given", "free"  # an entry that is there, and a value that no other record holds
THEIRS, OF_ANY = "their own ", "any "  # whose record somebody learns about
WHAT_THEY_GIVE, EVERYTHING = "what they give", "everything it holds"
OLDEST_FIRST, NEWEST_FIRST = "the oldest first", "the newest first"
THE_WORDS = "words"  # the subject and the text of what somebody asked us to send
UNSURE = "nobody knows whether it was done"
# what an answer of an outside system means, and the class of outcome that the platform gives it
SO = {"nothing had to change": "accepted", "nothing was done": "refused", "nobody answered": "unavailable", UNSURE: "unavailable"}
SECONDS = {"second": 1, "minute": 60, "hour": 3600, "day": 86400}


def tests(phrase):
    """One test of a word: the condition that the engine evaluates, and the same test in Python."""
    for shape, make in TESTS.items():
        if m := re.fullmatch(shape, phrase):
            return make(*m.groups())
    raise Stop(f'the machine knows no test called "{phrase}"')


def seconds(time):
    """A length of time, such as "a day" or "15 minutes"."""
    if m := re.fullmatch(r"(an?|\d+) (second|minute|hour|day)s?", time):
        return (1 if m[1][0] == "a" else int(m[1])) * SECONDS[m[2]]
    raise Stop(f'this is no length of time: "{time}"')


def asked_of(service):
    """The service and the domain behind a phrase such as "a notice from web_mail_client" or "the service enroll from web_wallet"."""
    if m := re.fullmatch(r"(?:an?|the service) (.+) from (\w+)", service):
        return m[1], m[2]
    raise Stop(f'this does not say what we ask of whom: "{service}"')


def its(value):
    """The field behind a phrase such as "its waiting email", or nothing."""
    return value[4:] if value.startswith("its ") else None


def equals(condition):
    """The entry and the value behind a phrase such as "web wallet is yes"."""
    if m := re.fullmatch(r"(.+) is (.+)", condition):
        return m[1], m[2]
    raise Stop(f'the machine cannot tell when this holds: "{condition}"')


def answer(value):
    """What an answer gives: whether a record stands at some stages, a word that stands for a record at some stages, or one of its fields."""
    stages = r'((?:"[^"]+"(?:, | or )?)+)'
    if m := re.fullmatch(rf"whether the (.+?) is at {stages}", value):
        return m[1], re.findall(r'"([^"]+)"', m[2]), None
    if m := re.fullmatch(rf"the (.+?)'s (.+), if it is at {stages}", value):
        return m[1], re.findall(r'"([^"]+)"', m[3]), m[2]
    if m := re.fullmatch(r"the (.+?)'s ([^,]+)", value):
        return m[1], None, m[2]
    raise Stop(f'the machine cannot give this answer: "{value}"')
