"""A domain as its rules state it: every name tied to the rule that declares it.

A change request speaks to people, and this model to the machine. It holds the domain's words, records, parties and workflows as
things with names. It says which shared rules reach which workflows, and finds what does not hold together. It compares names, and
never the words of a sentence. A name that no rule declares stops it.
"""
import re

from catalog import (A_NUMBER, ALIKE, ANYONE, ENDINGS, FREE, GIVEN, KINDS, LARGEST_NUMBER, OF_ANY, OLDEST_FIRST, OVER, PICKS, PROOFS, SAME, SIGNED_IN, SO, WITHOUT_GRANT, STEPS, TEXTS, THE_WORDS, THEIRS, THEMSELVES_TOO, WHAT_THEY_GIVE, EVERYTHING, Stop, an, answer, asked_of, bare, equals, its, pattern,
                     patterns_of, phrase, rules, say, seconds, show, tests)
from change_request import GIVE, LIKE

listed = lambda x: x if isinstance(x, list) else [x]


class Workflow:
    """One workflow, by the parts of its child."""
    def __init__(self, f):
        self.name, self.op, self.why, self.entries, self.rules = f.block["workflow"], f.op, f.block["why"], f.block.get(GIVE) or {}, rules(f.block)
        of = lambda p: [(n, r[p], r) for n, r in self.rules.items() if p in r]
        self.grants, self.learns, self.triggers = of("may"), of("may learn"), of("starts when")
        self.stages, self.values, self.exists = of("must be at"), of("must be"), of("must exist")
        self.needs = of("must answer")
        self.says, self.adds, self.sees, self.answers = of("says"), of("adds"), of("sees"), of("answers")
        actions = [r for r in self.rules.values() if r["category"] == "Action"]
        if len(actions) != 1 or "announced" not in actions[0]:
            raise Stop(f"{self.name}: a workflow has one action, and the action announces one event")
        self.saved, self.moves, self.becomes, self.erased, self.announced, self.asked = (actions[0].get(p) for p in ("saved", "moves", "becomes", "erased", "announced", "asked"))
        self.action, self.event, self.worked = actions[0], self.announced["event"], actions[0].get("worked out")
        self.outside = None
        if "who" in (self.asked or {}):  # an outside system does the work
            self.outside, self.asked = self.asked, None
            if self.made:
                raise Stop(f"{self.name}: it changes a record and asks {self.outside['who']}, and an outside system cannot take back what it did")
        self.told = [(n, f, r) for n, f, r in self.says if "answer" in f]  # what each other answer of the outside system means
        self.says = [(n, f, r) for n, f, r in self.says if "answer" not in f]
        self.notes = [(n, f, r) for n, f, r in self.adds if "answer" in f]  # what they also see when the outside system gives another answer
        self.adds = [(n, f, r) for n, f, r in self.adds if "answer" not in f]
        self.stops = [(n, f, r) for n, f, r in self.says if self.worked and "when" in f]  # what they see when what is worked out ends another way
        if self.notes and not self.worked:
            raise Stop(f"{self.name}: {self.notes[0][0]}: only a workflow that works something out goes on after such an answer. Say what they see instead")
        if self.worked and not self.outside:
            raise Stop(f"{self.name}: it works out the {self.worked['what']}, and this generator needs an outside system that takes the result")
        self.replies = [(n, f, r) for n, f, r in self.triggers if "service" in f]
        self.members = [(n, f, r) for n, f, r in self.triggers if "member" in f]
        self.asks = bool(self.grants or self.members)  # somebody asks for it, and waits for a response

    @property
    def made(self):
        """The record that the action saves or changes."""
        return next((x[k] for x, k in ((self.saved, "record"), (self.moves, "record"), (self.moves, "every"), (self.becomes, "record"), (self.erased, "record")) if x and k in x), None)

    @property
    def many(self):
        return bool(self.moves and "every" in self.moves)

    def naming(self, record):
        """The entry that names a record."""
        return next((e for e, x in self.entries.items() if bare(x["is"]) == record), None)

    def touches(self):
        """Every record that this workflow saves, changes, checks, shows or takes."""
        return {x for x in [self.made, *(f["record"] for _, f, _ in self.stages + self.exists), *(f.get("as") for _, f, _ in self.grants), *(bare(e["is"]) for e in self.entries.values()),
                            *(f.get("of each") for _, f, _ in self.sees), *(f["card"] for _, f, _ in self.sees if self.worked)] if x}


class Domain:
    def __init__(self, change):
        self.change, self.shared, self.front = change, rules(change.whole_parent.block), {k: v for k, v in change.whole_parent.block.items() if isinstance(v, str)}
        self.name, self.concerns = self.front["domain"], []
        of = lambda p: [(n, r[p], r) for n, r in self.shared.items() if p in r]
        self.words = {f["word"]: (n, f, r) for p in ("one of", "has") for n, f, r in of(p)}
        self.records = {f["record"]: ({"fields": {}, **f}, r) for _, f, r in of("kept")}
        self.passing = {f["word"]: ({"under": None, **f}, r) for _, f, r in of("comes from")}  # what an outside system shows us, and we never keep
        self.reached = {f["who"]: f for _, f, _ in of("reached")}
        self.letters = {f["word"]: f for _, f, _ in of("reads")}
        self.cards = {f["card"]: f["fields"] for _, f, _ in of("shows")}
        self.acts = {f"{f['verb']} {an(f['record'])}": (f["record"], f["stage"]) for _, f, _ in of("means")}
        self.stand_ins = {f["word"]: f["record"] for _, f, _ in of("stands for")}
        self.turns, self.grown, self.picked = ({f["word"]: f for _, f, _ in of(p)} for p in ("turns", "grows", "is"))
        self.over = {f["word"]: f["condition"] for _, f, _ in of("true when") if f["thing"] == A_NUMBER}
        self.results = {c: ({"under": None, "fields": {x: {} for x in fields}}, None) for c, fields in self.cards.items() if self.grown.keys() & set(fields)}  # a card of what we work out, and keep in no record
        self.people = {bare(f["who"]): (f, r) for _, f, r in of("known")}
        self.trusts = {bare(who): (n, f, r) for n, f, r in of("trust") for who in listed(f["to know"])}
        self.unique = [(n, f["record"], listed(f["field"]), r) for n, f, r in of("unique")]
        self.fixed = {(f["record"], f["field"]) for _, f, _ in of("never changed")}
        self.limits = {f["record"]: f["number"] for _, f, _ in of("list limit")}
        self.bans, self.apart, self.duties, self.lasting = of("nobody may"), of("nobody may hold"), of("when"), [n for n, f, _ in of("never deleted") if f["what"] == "a record"]
        self.subdomains = {f["subdomain"]: ({"keeps": [], **f}, (n, r)) for n, f, r in of("subdomain")}
        homes = [x for f, _ in self.subdomains.values() for x in f["keeps"]]
        if odd := sorted(x for x in {*homes, *self.records} if homes.count(x) != 1):
            raise Stop(f"{homes.count(odd[0])} subdomains keep each {odd[0]}, and one must")
        if len(asks := of("nobody may ask")) != 1:
            raise Stop(f"{len(asks)} rules say what a caller reads when no grant lets them start a workflow, and one must")
        self.stranger = asks[0]
        self.workflows = {f.block["workflow"]: Workflow(f) for f in change.whole}
        for f in change.stated:  # a workflow that works as another one stands for another value of one word
            if (x := f.block.get(LIKE)) and not any({x["with"], x["in place of"]} <= set(w.get("values", [])) and x["with"] != x["in place of"] for _, w, _ in self.words.values()):
                raise Stop(f"{f.name}: {LIKE}: {x['with']} and {x['in place of']} are not two values of one word")
        self.events = {w.event: w for w in self.workflows.values()}
        if len(self.events) < len(self.workflows):
            raise Stop("two workflows announce one event")
        self.shared_names(of)
        self.same = {bare(f["thing"]): SAME[f["condition"]] for _, f, _ in of("true when") if f["condition"] in SAME}
        self.alike = {bare(f["thing"]): ALIKE[f["condition"]] for _, f, _ in of("true when") if f["condition"] in ALIKE}
        self.proved = {(f["record"], x): n for n, f, _ in of("proved first") for x in listed(f["field"])}
        self.unannounced = {(f["record"], x): n for n, f, _ in of("never announced") for x in self.meant(n, f["record"], f["field"])}
        self.unseen = {(f["record"], x): n for n, f, _ in of("nobody may see") for x in self.meant(n, f["record"], f["field"], under=True)}
        for w in self.workflows.values():
            if (w.erased or {}).get("record") in self.records:  # a class of personal fields erases each of them
                w.erased = {**w.erased, "fields": self.meant(f"{w.name}: Then, all or nothing", w.erased["record"], w.erased["fields"])}
        for w in self.workflows.values():
            self.own_names(w)
        for w in self.workflows.values():
            self.together(w)
        self.kept_whole()
        self.owed()

    # ---------- what a name means

    def row(self, record, field):
        """What the domain keeps in one field of a record."""
        return self.records[record][0]["fields"][field]

    def meant(self, where, record, items, under=False):
        """The fields that some words name: each word is a field, or a class of personal fields."""
        known = {**self.records, **self.passing, **self.results}[record][0]
        rows, out = known["fields"], []
        for x in listed(items):
            hit = [x] if x in rows or under and x == known["under"] else [k for k, row in rows.items() if row.get("personal") == x]
            if not hit:
                raise Stop(f'{where}: {an(record)} has no field and no class of personal fields called "{x}"')
            out += hit
        return out

    def kind_of(self, w, entry):
        """The kind of value that an entry holds. An entry that finds a record by a field holds a value of that field."""
        x = w.entries[entry]
        return bare(self.row(bare(x["is"]), x["by"])["is"]) if x.get("by") in self.records.get(bare(x["is"]), ({"fields": {}},))[0]["fields"] else bare(x["is"])

    def pointing(self, record, other):
        """The field of a record that holds another record, or nothing."""
        return next((k for k, x in self.records[record][0]["fields"].items() if bare(x["is"]) == other), None)

    def naming_person(self, record, who):
        """The fields of a record that name a party."""
        return [k for k, x in self.records[record][0]["fields"].items() if bare(x.get("names", "")) == who]

    def about_a_person(self, record):
        """Whether a record is about a person: one of its fields names them, or its owner's record does."""
        f = self.records[record][0]
        return any("names" in x for x in f["fields"].values()) or "belongs to" in f and self.about_a_person(bare(f["fields"][f["belongs to"]]["is"]))

    def kind(self, who):
        """Whether a party is a person, a role or a member."""
        return KINDS[self.people[bare(who)][0]["as"]]

    def shown(self, w):
        """The record and the fields that a workflow shows whoever asked. What an outside system shows is no record."""
        if w.outside:
            return None, []
        for n, f, _ in w.sees:
            record = f.get("of each") or next((bare(x["is"]) for x in w.entries.values() if bare(x["is"]) in self.records), None)
            if not record:
                raise Stop(f"{w.name}: {n}: no line and no entry says whose {f['card']} it is")
            return record, self.cards[f["card"]]
        for _, f, _ in w.answers:
            if "value" in f:
                record, _, field = answer(f["value"])
                return record, [field] if field in self.records[record][0]["fields"] else []
        return None, []

    def fills(self, w):
        """Each field that the action sets, and where its value comes from: an entry, another field of the record, or the person who asks."""
        out = {x: ("caller" if x not in w.entries and x in self.from_caller(w) else "entry", x) for x in [*(w.saved or {}).get("fields", []), *(w.moves or {}).get("keeps", [])]}
        if w.becomes:
            other = its(w.becomes["value"])
            out[w.becomes["field"]] = ("field", other) if other else ("entry", w.becomes["field"])
        return out

    def growth(self, w):
        """How a workflow works out its sequence: the rule, the step for an even and an odd number, and each ending in order."""
        f = self.grown[w.worked["what"]]
        return f, dict(phrase(STEPS, x) for x in self.turns[f["by"]]["numbers"]), {x: phrase(ENDINGS, x) for x in f["ends when"]}

    def limit(self, word):
        """The number above which a number is too large."""
        return int(re.fullmatch(OVER, self.over[word])[1])

    def from_caller(self, w):
        """The fields of a new record that the platform fills with whoever asks: the reference that they signed in with, or the record that they are."""
        if not w.saved or w.triggers:
            return set()
        owner = self.records[w.made][0].get("belongs to")
        each = [{f["signed in with"]} if "signed in with" in f else {owner} if owner and f.get("as") == bare(self.row(w.made, owner)["is"]) else set() for _, f, _ in w.grants]
        return set.intersection(*each) if each else set()

    def known(self, w, record):
        """The guard that a record must exist: its heading and the rule."""
        return next(((n, r) for n, f, r in w.exists if f["record"] == record), None)

    def waits(self, w):
        """For each event that starts a workflow, the stages in which its record may stand by then, and the workflow does not act: each with the
        events that start it later, or nothing when the event no longer matters. Empty when no event comes too early."""
        came = {n: self.events[f["event"]] for n, f, _ in w.triggers if "event" in f}
        out, early = {}, False
        for n, at in came.items():
            guard = at.made and not at.many and self.guard(w, at.made)
            if not guard:
                continue
            edges, right = self.moves(at.made), set(guard[1])

            def on(found):
                while more := {b for a, b in edges if a in found} - found:
                    found = found | more
                return found
            first = {self.after(at, s) for s in self.before(at) or [None]}
            early = early or bool(first - right)
            out[n] = {}
            for s in self.records[at.made][0]["stages"]:
                if s in on(first) - right:
                    later = [u for u in self.workflows.values() if u.made == at.made and self.after(u, None) in right] if on({s}) & right else []
                    if deaf := [u.name for u in later if u not in came.values()]:
                        raise Stop(f'{w.name}: {n}: {an(at.made)} at "{s}" waits, and nothing starts this workflow when {deaf[0]} brings it to "{guard[1][0]}"')
                    if s in first and not later:
                        raise Stop(f'{w.name}: {n}: "{at.event}" leaves {an(at.made)} at "{s}", and this workflow never acts on one from there')
                    out[n][s] = [u.event for u in later]
        return out if early else {}

    def waiting(self, workflow, heading):
        """What the record of an event still waits for, as the sentence beside the trigger."""
        w = self.workflows[workflow]
        return [f'{an(self.events[w.rules[heading]["starts when"]["event"]].made).capitalize()} at "{s}" waits for {show("quoted", later)}.' for s, later in self.waits(w).get(heading, {}).items() if later]

    def taken(self, w):
        """The constraint that a run of this workflow can meet, because it sets a field that no two records may share."""
        return next(((n, fields, r) for n, record, fields, r in self.unique if record == w.made and set(fields) & self.fills(w).keys()), None)

    def guard(self, w, record):
        """The guard on the stage of a record: its heading, the stages that pass, and the rule."""
        for n, f, r in w.stages:
            if f["record"] == record:
                return n, f.get("stages") or [s for s in self.records[record][0]["stages"] if s not in f["any stage but"]], r
        return None

    def before(self, w):
        """The stages in which the action may find the record that it changes."""
        if w.saved:
            return []
        f, guard = self.records[w.made][0], self.guard(w, w.made)
        return guard[1] if guard else [s for s in f["stages"] if s not in f["final"] and s != (w.moves or {}).get("stage")]

    def after(self, w, stage):
        """The stage at which the action leaves the record."""
        return (w.saved or w.moves or {}).get("stage", stage)

    def moves(self, record, among=None):
        """Each move that a workflow makes with a record, from one stage to another."""
        return [(s, self.after(w, s)) for w in among or self.workflows.values() if w.made == record for s in ([None] if w.saved else self.before(w))]

    def callers(self, w):
        """Who may ask for a workflow, and whether they reach only what is theirs."""
        return [(f["who"], "signed in with" in f or "as" in f) for _, f, _ in w.grants] + [(f["member"], False) for _, f, _ in w.members]

    def asked_about(self, service):
        """The record that a request to another domain is about. Its answer comes back about the same record."""
        about = {w.made for w in self.workflows.values() if w.asked and w.asked["service"] == service}
        if len(about) != 1:
            raise Stop(f"two workflows ask for {service}, and each is about another record")
        return about.pop()

    def late(self, service):
        """The stages in which an answer to a request can find its record, and no workflow takes it there."""
        asks = [w for w in self.workflows.values() if w.asked and w.asked["service"] == service]
        record = asks[0].made
        only = [w for w in self.workflows.values() if not w.grants and all(f.get("service") == service for _, f, _ in w.triggers)]
        edges = self.moves(record, [w for w in self.workflows.values() if w not in asks and w not in only])
        found = {self.after(w, s) for w in asks for s in self.before(w) or [None]}
        while more := {b for a, b in edges if a in found} - found:
            found |= more
        return lambda reply: [s for s in self.records[record][0]["stages"] if s in found and not any(
            s in (self.guard(w, record) or (0, []))[1] for w in self.workflows.values() for _, f, _ in w.replies if (f["service"], f["answer"]) == (service, reply))]

    # ---------- which shared rules reach which workflows

    def acts_of(self, w):
        """The declared acts that a workflow does: it brings a record to the stage that the act means."""
        return {a for a, (record, stage) in self.acts.items() if record == w.made and stage == (w.saved or w.moves or {}).get("stage")}

    def applies(self, name, w):
        """Whether a shared rule reaches a workflow by what it is about."""
        p, f = pattern(self.shared[name])
        kinds = {self.kind_of(w, e) for e in w.entries}
        parties = {asked_of(x["service"])[1] for _, x, _ in w.needs} | {bare(x["who"]) for _, x, _ in w.grants + w.learns} | {x["member"] for _, x, _ in w.members} | {asked_of(x["service"])[1] for _, x, _ in w.replies}
        fields = {f["record"]: listed(f["field"]) for f in [f] if "field" in f and "record" in f}
        grown = self.grown.get((w.worked or {}).get("what"), {})
        return {"turns": lambda: f["word"] == grown.get("by"), "grows": lambda: f["word"] == grown.get("word"), "is": lambda: f["of"] == grown.get("word"),
                "never announced": lambda: f["record"] in w.touches(), "never deleted": lambda: f["what"] == "a record" or f["what"] == f"an entry of {(w.outside or {}).get('who')}",
                "one of": lambda: f["word"] in kinds, "has": lambda: f["word"] in kinds, "true when": lambda: f["thing"] == A_NUMBER and f"{A_NUMBER} is {f['word']}" in grown.get("ends when", []) or bare(f["thing"]) in kinds or bare(f["thing"]) in self.alike and bare(f["thing"]) in self.fills(w),
                "shows": lambda: any(x["card"] == f["card"] for _, x, _ in w.sees), "means": lambda: f"{f['verb']} {an(f['record'])}" in self.acts_of(w),
                "stands for": lambda: f["word"] in {*(w.asked or {}).get("fields", []), *(x.get("by") for x in w.entries.values())},
                "kept": lambda: f["record"] in w.touches(), "known": lambda: bare(f["who"]) in parties, "nobody may ask": lambda: True, "subdomain": lambda: "keeps" not in f or bool(set(f["keeps"]) & w.touches()),
                "unique": lambda: w.made == f["record"] and (bool(set(fields[w.made]) & self.fills(w).keys()) or "while at" in f and "stage" in (w.moves or {})),
                "proved first": lambda: w.made == f["record"] and bool(set(fields[w.made]) & self.fills(w).keys()),
                "list limit": lambda: any(x.get("of each") == f["record"] for _, x, _ in w.sees), "nobody may hold": lambda: bool(set(f["roles"]) & parties), "nobody may": lambda: bool(w.grants) and bool(self.acts_of(w) & set(f["acts"])),
                "when": lambda: w.event == f["event"] or any(x.get("event") == f["event"] for _, x, _ in w.triggers) and f["action"] in self.acts_of(w) | {w.name},
                "reached": lambda: (w.outside or {}).get("who") == f["who"], "comes from": lambda: any(set(self.cards.get(x["card"], [])) <= f["fields"].keys() for _, x, _ in w.sees if w.outside),
                "reads": lambda: any(x["request"] == f["word"] for _, x, _ in w.members), "trust": lambda: False}.get(p, lambda: f["record"] in w.touches())()

    def uses(self, name, by):
        """Whether one shared rule uses a word that another declares."""
        p, f = pattern(self.shared[name])
        q, g = pattern(self.shared[by])
        fields = [bare(x["is"]) for x in g["fields"].values()] if q == "kept" else []
        if p in ("turns", "grows"):
            return f["word"] == g.get("by" if p == "turns" else "of")
        if p == "true when" and f["thing"] == A_NUMBER:
            return f"{A_NUMBER} is {f['word']}" in g.get("ends when", [])
        if p in ("one of", "has"):
            return g.get("for each") == f["word"] or f["word"] in fields
        if p == "true when":
            return bare(f["thing"]) in fields or bare(f["thing"]) in self.alike and bare(f["thing"]) in listed(g.get("fields" if q == "kept" else "field", []))
        if p == "kept":
            return f["record"] in (g.get("record"), g.get("belongs to")) or any(self.acts[a][0] == f["record"] for a in g.get("acts", [g.get("action")]) if a in self.acts)
        return p == "means" and f"{f['verb']} {an(f['record'])}" in g.get("acts", [g.get("action")])

    def moat(self, name):
        """How far a change of a shared rule can go: the workflows that it reaches, and those that a shared rule reaches which uses its words."""
        if "trust" in self.shared[name]:
            return "Moat: everything that rests on it. No workflow can check it."
        through = [name, *(n for n in self.shared if n != name and self.uses(name, n))]
        hit = [w for w in self.workflows.values() if any(self.applies(n, w) for n in through)]
        far = 'every workflow' if len(hit) == len(self.workflows) else 'no workflow yet' if not hit else hit[0].name if len(hit) == 1 else f'{len(hit)} of the {len(self.workflows)} workflows'
        return f"Moat: {far}." + (f" Its reach beyond them is unknown, because exact words name {', '.join(said)} too." if (said := self.in_words(name)) else "")

    def in_words(self, name):
        """The values of a word that the exact words of other rules name. No field ties those words to its definition, so nobody can follow a change
        into them."""
        texts = [t for _, n, t in self.exact() if n != name]
        return [v for v in self.shared[name].get("one of", {}).get("values", []) if any(re.search(rf"\b{re.escape(v)}\b", t) for t in texts)]

    def reaching(self, workflow):
        """The shared rules that limit one workflow, and those among them that limit every one."""
        w, quiet = self.workflows[workflow], {"trust", "means", "kept", "known", "comes from", "subdomain"}
        known = [n for n, r in self.shared.items() if not quiet & r.keys() and self.applies(n, w)]
        wide = [n for n in known if all(self.applies(n, x) for x in self.workflows.values())]
        return {n: self.shared[n] for n in known if n not in wide}, wide

    # ---------- every name points at a rule

    def tie(self, where, what, name, among):
        if name not in among:
            raise Stop(f'{where}: no rule declares the {what} "{name}"' + (f". There are {', '.join(sorted(x for x in among if x))}" if among else ""))

    def shared_names(self, of):
        """The names in shared rules."""
        tie, kinds = self.tie, {"text", *self.words, *self.records}
        for n, r in self.shared.items():
            p, f = pattern(r)
            if p != "kept" and "record" in f:
                tie(n, "record", f["record"], {**self.records, **(self.passing if p in ("list limit", "never announced") else {}), **(self.results if p == "never announced" else {})})
            if p == "reached" and "wait" in f:
                seconds(f["wait"])
            if p == "turns" and sorted(phrase(STEPS, x)[0] for x in f["numbers"]) != ["even", "odd"]:
                raise Stop(f"{n}: it must say once what becomes of an even number, and once of an odd one")
            if p == "grows":
                self.ends_well(n, f)
            if p == "is":
                tie(n, "sequence", f["of"], self.grown)
                tie(n, "way to pick a number", f["the"], PICKS)
            if p == "comes from":
                tie(n, "outside system", f["from"], self.reached)
                for k, x in f["fields"].items():
                    tie(f"{n}, {k}", "kind of value", bare(x["is"]) if bare(x["is"]) not in TEXTS else "text", kinds)
            if p == "list limit" and not f["number"].isdigit():
                raise Stop(f'{n}: this is no number: "{f["number"]}"')
            if p == "has":
                for x in f["tests"]:
                    tests(x)
            if p == "true when":
                if f["thing"] == A_NUMBER:
                    if not re.fullmatch(OVER, f["condition"]):
                        raise Stop(f'{n}: the machine cannot tell when this holds: "{f["condition"]}"')
                    continue
                if f["condition"] in ALIKE:
                    tie(n, "field that no two records share", bare(f["thing"]), {x for _, _, fields, _ in self.unique for x in fields})
                else:
                    tie(n, "kind of value", bare(f["thing"]), self.words)
                tie(n, "thing that this machine can tell", f["word"], {"the same as another"})
                tie(n, "condition that this machine can tell", f["condition"], {**SAME, **ALIKE})
            if p == "means":
                tie(n, "stage", f["stage"], self.records[f["record"]][0]["stages"])
            if p in ("unique", "never changed", "proved first"):
                for x in listed(f["field"]):
                    tie(n, "field", x, self.records[f["record"]][0]["fields"])
                for s in f.get("while at", []):
                    tie(n, "stage", s, self.records[f["record"]][0]["stages"])
                if "while at" in f and len(listed(f["field"])) > 1:
                    raise Stop(f"{n}: the platform frees one field at a time")
            if p == "nobody may hold":
                for x in f["roles"]:
                    tie(n, "role", x, {who for who in self.people if self.kind(who) == "role"})
                if len(set(f["roles"])) != 2:
                    raise Stop(f"{n}: it must name two roles")
            if p == "proved first":
                tie(n, "person", bare(f["who"]), {w for w in self.people if self.kind(w) == "person"})
                if odd := [x for x in listed(f["field"]) if x not in self.naming_person(f["record"], bare(f["who"]))]:
                    raise Stop(f"{n}: the {odd[0]} of {an(f['record'])} names nobody, so nobody can prove it")
            if p == "kept":
                for k, x in f.get("fields", {}).items():
                    tie(f"{n}, {k}", "kind of value", bare(x["is"]) if bare(x["is"]) not in TEXTS else "text", kinds)
                    tie(f"{n}, {k}, always there", "answer", x["always there"], {"yes", "no", "until it is erased"})
                    if "names" in x:
                        tie(f"{n}, {k}", "person", bare(x["names"]), self.people)
                        if "personal" not in x:
                            raise Stop(f"{n}, {k}: it names a person, and no class of personal fields protects it")
                if "belongs to" in f:
                    tie(n, "field", f["belongs to"], f.get("fields", {}))
                for s in f["final"]:
                    tie(n, "stage", s, f["stages"])
            if p == "known":
                tie(n, "kind of party", f["as"], KINDS)
                if f["by"] not in PROOFS and not re.fullmatch(SIGNED_IN, f["by"]):
                    raise Stop(f"{n}: the platform cannot know somebody by {f['by']}")
                if bare(f["who"]) not in self.trusts:
                    raise Stop(f"{n}: we know {f['who']} by {f['by']}, and no rule says what we trust there")
            if p == "nobody may ask" and f != WITHOUT_GRANT:
                raise Stop(f"{n}: the machine can forbid one thing here: {say(n, {**r, p: WITHOUT_GRANT})[0]}")
            if p == "subdomain":
                for x in f.get("keeps", []):
                    tie(n, "record", x, self.records)
            if p == "never deleted":
                tie(n, "thing", f["what"], {"a record", *(f"an entry of {who}" for who in self.reached)})
            if p == "nobody may":
                for a in f["acts"]:
                    tie(n, "act", a, self.acts)
                tie(n, "person", f["for"], {"themselves"})
            if p == "when":
                tie(n, "event", f["event"], self.events)
                tie(n, "one who must act", f["who"], {"we"})
                tie(n, "act or workflow", f["action"], {*self.acts, *self.workflows})
                if "for each" in f:
                    tie(n, "word", f["for each"], {f["word"] for _, f, _ in of("one of")})
            if p == "trust":
                for who in listed(f["to know"]):
                    tie(n, "party", bare(who), self.people)
        for i, (n, record, fields, _) in enumerate(self.unique):
            for m, other, first, _ in self.unique[:i]:
                if record == other and set(fields) & set(first):
                    raise Stop(f"{n} never answers, because {m} checks the same {show('and', [x for x in fields if x in first])} first")
        if len(self.trusts) < sum(len(listed(f["to know"])) for _, f, _ in of("trust")):
            raise Stop("two rules say what we trust to know one party")

    def ends_well(self, name, f):
        """A sequence always ends, and holds no number that the platform cannot carry."""
        self.tie(name, "step", f["by"], self.turns)
        found = dict(phrase(ENDINGS, x) for x in f["ends when"])
        if len(found) < len(f["ends when"]):
            raise Stop(f"{name}: two of its endings are of one kind")
        if "over" not in found:
            raise Stop(f"{name}: no ending says when a number is too large, and the platform carries none above {LARGEST_NUMBER}")
        self.tie(name, "word for a number that is too large", found["over"], self.over)
        if self.limit(found["over"]) > LARGEST_NUMBER:
            raise Stop(f"{name}: a number may grow to {self.limit(found['over'])}, and the platform carries none above {LARGEST_NUMBER}")
        if not found.keys() & {"twice", "budget"}:
            raise Stop(f"{name}: a sequence could go on forever. It must end when a number comes twice, or when a budget runs out")

    def own_names(self, w):
        """The names in the rules of one workflow."""
        tie, made = self.tie, w.made
        at = lambda n: f"{w.name}: {n}"
        for e, x in w.entries.items():
            tie(at(f"{GIVE}, {e}"), "kind of value", bare(x["is"]) if bare(x["is"]) not in TEXTS else "text", {"text", *self.words, *self.records})
            if "by" in x:
                tie(at(f"{GIVE}, {e}"), "record", bare(x["is"]), self.records)
                tie(at(f"{GIVE}, {e}"), "field", x["by"], {*self.records[bare(x["is"])][0]["fields"], *(k for k, r in self.stand_ins.items() if r == bare(x["is"]))})
                if x["by"] in self.records[bare(x["is"])][0]["fields"] and not any(record == bare(x["is"]) and x["by"] in fields for _, record, fields, _ in self.unique):
                    raise Stop(f"{at(GIVE)}, {e}: two {bare(x['is'])}s may hold the same {x['by']}, so it finds no one record")
        for n, f, r in w.grants:
            tie(at(n), "person or role", bare(f["who"]), {p for p in self.people if self.kind(p) != "member"})
            words = lambda t: re.sub(r"\b(my|their own) ", "own ", re.sub(r"\b(an?|the) ", "", t.lower()))  # "list their own wallets" is List my wallets
            if words(f["workflow"]) != words(w.name):
                raise Stop(f'{at(n)}: it speaks of another workflow: "{f["workflow"]}"')
            tie(at(n), "one for whom somebody may act", f.get("for", ANYONE), {ANYONE, THEMSELVES_TOO})
            if "as" in f:
                tie(at(n), "record", f["as"], self.records)
                tie(at(n), "stage", f["at"], self.records[f["as"]][0]["stages"])
                if not self.naming_person(f["as"], bare(f["who"])):
                    raise Stop(f"{at(n)}: no field of {an(f['as'])} names {f['who']}, so nobody can tell which one is theirs")
            if "signed in with" in f:
                record = made or self.shown(w)[0]
                tie(at(n), "record that this workflow is about, for", f["signed in with"], self.records[record][0]["fields"] if record else {})
        for n, f, _ in w.learns:
            tie(at(n), "party", bare(f["who"]), {bare(x) for x, _ in self.callers(w)})
            if "same" in f:
                tie(at(n), "constraint on", f"{f['another']}'s {show('any', f['same'])}", {f"{record}'s {show('any', fields)}" for _, record, fields, _ in self.unique})
            else:
                record = self.shown(w)[0]
                if not record or f["of"] not in (THEIRS + record, OF_ANY + record):
                    raise Stop(f'{at(n)}: this workflow shows nothing of "{f["of"]}"')
                self.meant(at(n), record, f["what"])
        for n, f, _ in w.triggers:
            if "event" in f:
                tie(at(n), "event", f["event"], self.events)
            if "member" in f:
                tie(at(n), "domain", f["member"], {p for p in self.people if self.kind(p) == "member"})
                for x in f.get("fields", []):
                    tie(at(n), "entry for", x, {*w.entries, *(y["by"] for y in w.entries.values() if "by" in y)})
                seconds(f.get("answer within", "a day"))
            if "service" in f:
                tie(at(n), "domain", asked_of(f["service"])[1], {p for p in self.people if self.kind(p) == "member"})
                tie(at(n), "request for", f["service"], {x.asked["service"] for x in self.workflows.values() if x.asked})
            if "time" in f:
                tie(at(n), "record", f["record"], self.records)
                tie(at(n), "stage", f["stage"], set(self.records[f["record"]][0]["stages"]) - set(self.records[f["record"]][0]["final"]))
                seconds(f["time"])
        for n, f, _ in w.stages + w.exists:
            tie(at(n), "record", f["record"], self.records)
            tie(at(n), "entry of", f["record"], {bare(x["is"]) for x in w.entries.values()})
            for s in f.get("stages", f.get("any stage but", [])):
                tie(at(n), "stage", s, self.records[f["record"]][0]["stages"])
        for n, f, _ in w.values:
            for e in listed(f["entry"]):
                tie(at(n), "entry", e, w.entries)
        T = at("Then, all or nothing")
        if made:
            tie(T, "record", made, self.records)
            rows = self.records[made][0]["fields"]
            if stage := (w.saved or w.moves or {}).get("stage"):
                tie(T, "stage", stage, self.records[made][0]["stages"])
            for part in (w.saved, w.moves, w.becomes, w.erased):
                if part and part.get("record", made) != made:
                    raise Stop(f"{T}: it changes {an(made)} and {an(part['record'])}, and an action changes one record")
            for x in (w.erased or {}).get("fields", []):
                tie(T, "field", x, rows)
            for x, (source, name) in self.fills(w).items():
                tie(T, "field", x, rows)
                tie(T, "entry" if source == "entry" else "field", name, w.entries if source == "entry" else rows)
                given, kept = bare((w.entries if source == "entry" else rows)[name]["is"]), bare(rows[x]["is"])
                fits = any(name in listed(f["entry"]) and f["value"] in self.words.get(kept, ("", {}, {}))[1].get("values", []) for _, f, _ in w.values)
                if given != kept and not fits and (kept != "text" or given not in self.words):
                    raise Stop(f"{T}: the {name} is {an(given)}, {an(made)} keeps {an(kept)} as its {x}, and no guard makes it one")
            if w.becomes and not its(w.becomes["value"]):
                tie(T, "value", w.becomes["value"], {WHAT_THEY_GIVE})
            if w.many:
                tie(T, "entry", w.moves["of"], w.entries)
                tie(T, "field", w.moves["of"], rows)
            elif not w.saved and not w.naming(made):
                raise Stop(f"{T}: nothing says which {made} it changes")
        if "what" in (w.erased or {}):
            tie(T, "thing to erase", w.erased["what"], {EVERYTHING} if w.moves and not w.many else {})
        for x in w.announced.get("fields", []):
            tie(T, "record or field", x, {made, *w.entries, *(self.records[made][0]["fields"] if made else [])} - {None})
        if w.asked:
            asked_of(w.asked["service"])
            for x in w.asked.get("fields", []):
                tie(T, "word that stands for the record", x, {k for k, record in self.stand_ins.items() if record == made or self.pointing(made, record)})
        if w.outside:
            self.outside_names(w, at)
        if w.worked:
            self.worked_names(w, at)
        for n, f, _ in w.sees if not w.outside else ():
            tie(at(n), "card", f["card"], self.cards)
            record = self.shown(w)[0]
            tie(at(n), "record", record, self.records)
            rec = self.records[record][0]
            for x in self.cards[f["card"]]:
                tie(at(n), "field", x, {*rec["fields"], "stage", rec["under"]})
            for s in f.get("stages", []) + f.get("any stage but", []):
                tie(at(n), "stage", s, rec["stages"])
            for x in f.get("narrowed by", []):
                tie(at(n), "entry", x, w.entries)
                tie(at(n), "field", x, {*rec["fields"], "stage"})
            tie(at(n), "owner", f.get("belonging to", "them"), {"them"})
            tie(at(n), "order", f.get("order", OLDEST_FIRST), {OLDEST_FIRST})
        for n, f, _ in w.answers:
            if "value" in f:
                record, stages, field = answer(f["value"])
                tie(at(n), "entry of", record, {bare(x["is"]) for x in w.entries.values()})
                for s in stages or []:
                    tie(at(n), "stage", s, self.records[record][0]["stages"])
                if field:
                    tie(at(n), "word that stands for the record" if stages else "field", field, {k for k, r in self.stand_ins.items() if r == record} if stages else
                        self.records[record][0]["fields"])
        for n, f, _ in w.says:
            if "no such" in f:
                tie(at(n), "record", f["no such"], self.records)
        for n, f, _ in w.adds:
            entry, value = equals(f["when"])
            tie(at(n), "entry", entry, w.entries)
            if bare(w.entries[entry]["is"]) == "yes or no":
                tie(at(n), "value", value, {"yes", "no"})

    def outside_names(self, w, at):
        """The names in a workflow whose work an outside system does."""
        T, gives = at("Then, all or nothing"), {x for _, f, _ in w.needs for x in f["gives"]} | self.numbers(w)
        self.tie(T, "outside system", w.outside["who"], self.reached)
        for x in w.outside.get("fields", []):
            if x == THE_WORDS:
                for n, f, _ in w.members:
                    self.tie(at(n), "text of", f["request"], self.letters)
            else:
                self.tie(T, "entry or answer", x, {*w.entries, *gives})
        for n, f, _ in w.needs:
            self.tie(at(n), "domain", asked_of(f["service"])[1], {p for p in self.people if self.kind(p) == "member"})
            for x in f["fields"]:
                self.tie(at(n), "entry", x, w.entries)
            if idle := [x for x in f["gives"] if x not in w.outside.get("fields", [])]:
                raise Stop(f"{at(n)}: nobody uses the {idle[0]} that it gives")
        for n, f, _ in w.told:
            self.tie(at(n), "outside system", f["who"], {w.outside["who"]})
            self.tie(at(n), "meaning of an answer", f["so"], SO)
        if twice := [f["answer"] for i, (_, f, _) in enumerate(w.told) if f["answer"] in [w.event, *(g["answer"] for _, g, _ in w.told[:i])]]:
            raise Stop(f'{w.name}: two rules say what "{twice[0]}" means')
        for n, f, _ in w.sees if not w.worked else ():
            self.tie(at(n), "card", f["card"], self.cards)
            thing = next((t for t, (x, _) in self.passing.items() if x["from"] == w.outside["who"] and set(self.cards[f["card"]]) <= x["fields"].keys()), None)
            if not thing or f.get("of each", thing) != thing:
                raise Stop(f"{at(n)}: {w.outside['who']} shows nothing that the {f['card']} fits")
            if "of each" in f and thing not in self.limits:
                raise Stop(f"{at(n)}: no rule gives the longest list of {thing}s")

    def numbers(self, w):
        """The words for what a workflow works out: its sequence, and each number that a rule picks from it."""
        what = (w.worked or {}).get("what")
        return {what, *(k for k, f in self.picked.items() if f["of"] == what)} if what else set()

    def worked_names(self, w, at):
        """The names in a workflow that works out a sequence. Each way in which the sequence ends has one response."""
        T = at("Then, all or nothing")
        self.tie(T, "sequence", w.worked["what"], self.grown)
        f, _, ends = self.growth(w)
        for x in (f["from"], *(y for kind, y in ends.values() if kind == "budget")):
            self.tie(T, "entry", x, w.entries)
            if "0 at the start" not in " ".join(self.words.get(bare(w.entries[x]["is"]), (0, {}))[1].get("tests", [])):
                raise Stop(f"{T}: the {w.worked['what']} needs a whole number from 1 as the {x}")
        said = [w.worked["when"], *(s["when"] for _, s, _ in w.stops)]
        for x in said:
            self.tie(T, f"ending of the {w.worked['what']}", x, ends)
        if odd := [x for x in ends if said.count(x) != 1]:
            raise Stop(f"{w.name}: the {w.worked['what']} may end because {odd[0]}, and {said.count(odd[0]) or 'no'} rules say what they see then")
        for n, s, _ in w.stops + w.sees:
            if "card" in s:
                self.tie(at(n), "card", s["card"], self.results)
                for x in self.cards[s["card"]]:
                    self.tie(at(n), "entry or number", x, {*w.entries, *self.numbers(w)})
        for n, s, _ in w.stops:
            for x in re.findall(r"\{(.+?)\}", s["words"]):
                self.tie(at(n), "entry in the words", x, w.entries)
        for n, s, _ in w.notes:
            self.tie(at(n), "outside system", s["who"], {w.outside["who"]})
            self.tie(at(n), "meaning of an answer", s["so"], SO)
        if idle := [x for n, s, _ in w.sees for x in self.cards[s["card"]] if x not in w.outside["fields"]]:
            raise Stop(f"{T}: they see the {idle[0]}, and {w.outside['who']} never gets it, so the platform has lost it by then")

    # ---------- what the rules say together. A contradiction stops. What only the owner can judge becomes a concern

    def together(self, w):
        made, (record, shown) = w.made, self.shown(w)
        if not w.grants and not w.triggers:
            raise Stop(f"{w.name}: nobody and nothing can start it")
        if not w.outside and (w.needs or w.told):
            raise Stop(f"{w.name}: it takes an answer from outside, and asks no outside system to do anything")
        # exactly one main response reaches whoever asks
        main = [n for n, f, _ in w.says + w.sees + w.answers if not {"when", "no such"} & f.keys()]
        if len(main) != (1 if w.asks else 0) or not w.asks and w.says + w.adds:
            raise Stop(f"{w.name}: " + (f"{len(main)} rules say what they see at the end, and one must" if w.asks else "nobody asks for it, so nobody sees a response"))
        # each guard can answer
        seen = {}
        for n, about in [*((n, ("stage", f["record"])) for n, f, _ in w.stages), *((n, ("record", f["record"])) for n, f, _ in w.exists), *((n, (f["value"], e)) for n, f, _ in w.values for e in listed(f["entry"]))]:
            if about in seen:
                raise Stop(f"{w.name}: {n} never answers, because {seen[about]} checks the same {about[1]} first")
            seen[about] = n
        # every entry serves something
        used = {*(x for s, x in self.fills(w).values() if s == "entry"), *(x for _, f, _ in w.sees for x in f.get("narrowed by", [])), *(e for _, f, _ in w.values for e in listed(f["entry"])),
                (w.moves or {}).get("of"), *(w.outside or {}).get("fields", []), *(x for _, f, _ in w.needs for x in f["fields"]), *([self.grown[w.worked["what"]]["from"]] if w.worked else [])}
        records = {made, record, *(f["record"] for _, f, _ in w.stages + w.exists)}
        for e, x in w.entries.items():
            if e not in used and bare(x["is"]) not in records:
                raise Stop(f"{w.name}: no rule uses the {e} that they give")
        for e, x in w.entries.items():  # the platform takes a blank entry for one that they left out, and refuses neither by itself
            if x["if left out"] == "we refuse" and self.takes_blank(w, e):
                raise Stop(f"{w.name}: {GIVE} says that we refuse a request without the {e}, and no guard does. Say that it must be given")
        for n, f, _ in w.values:
            for e in listed(f["entry"]):
                if f["value"] == GIVEN and w.entries[e]["if left out"] != "we refuse":
                    raise Stop(f"{w.name}: {n}: the {e} must be given, and {GIVE} says what happens without it")
                if f["value"] == FREE and not (self.taken(w) and e in self.taken(w)[1]):
                    raise Stop(f"{w.name}: {n}: no rule says that two records may not share the {e}")
        # a field that never changes, and one that somebody must prove first
        for x, (source, name) in self.fills(w).items():
            if (made, x) in self.fixed and not w.saved:
                raise Stop(f"{w.name}: it changes the {x} of {an(made)}, and a shared rule forbids it")
            if (made, x) in self.proved:
                first = self.fills(w).get(name, (source, name))[1] if source == "field" else name
                if open_to := [f["who"] for _, f, _ in w.grants if f.get("signed in with") not in (x, name, first)] + [f["member"] for _, f, _ in w.members]:
                    raise Stop(f"{w.name}: {open_to[0]} could give {an(made)} {an(x)} that nobody proved, and {self.proved[made, x]} forbids it")
        if "what" in (w.erased or {}) and self.lasting:
            raise Stop(f"{w.name}: it deletes {an(made)}, and {self.lasting[0]} forbids it")
        # nobody hears or sees what a shared rule hides
        for x in w.announced.get("fields", []):
            if name := self.unannounced.get((made, x)) or next((self.unannounced[t, x] for t in {**self.passing, **self.results} if w.outside and (t, x) in self.unannounced), None):
                raise Stop(f"{w.name}: it announces {x}, and {name} forbids it")
        listing = not w.outside and any("of each" in f for _, f, _ in w.sees)
        if bad := [x for x in [*shown, *([self.records[record][0]["under"]] if listing else [])] if (record, x) in self.unseen]:
            raise Stop(f"{w.name}: it shows {', '.join(bad)}, and {self.unseen[record, bad[0]]} forbids it")
        self.learned(w, record, shown)
        self.theirs(w, record)
        # a workflow that only takes answers says what happens to one that comes late
        for n, f, _ in w.replies:
            if not self.guard(w, about := self.asked_about(f["service"])):
                raise Stop(f"{w.name}: no guard says at which stage {an(about)} may be when the answer comes")
            if not w.naming(about):
                raise Stop(f"{w.name}: {n}: the answer is about {an(about)}, and no entry holds one")
        if self.guard(w, made) and set(self.guard(w, made)[1]) & set(self.records[made][0]["final"]):
            raise Stop(f"{w.name}: it changes {an(made)} at its last stage")
        if made and not w.saved and not w.moves and len(self.before(w)) != 1:
            raise Stop(f"{w.name}: it changes {an(made)} and leaves its stage, so a guard must name that one stage")
        for x, (source, name) in self.fills(w).items() if w.saved else ():  # a new record for one that may be at its last stage
            of = bare(self.row(made, x)["is"])
            if source != "caller" and of in self.records and self.records[of][0]["final"] and not self.guard(w, of) and not (self.known(w, of) and len(self.records[of][0]["stages"]) == 1):
                self.concerns.append(f'{w.name}: it saves {an(made)} for {an(of)}, and never checks the {of}. One at "{self.records[of][0]["final"][0]}" could get it')

    def takes_blank(self, w, entry):
        """Whether an entry that holds nothing passes every check on what they give. One that finds a record never does, here or in another domain:
        it finds none."""
        kind, word = bare(w.entries[entry]["is"]), self.words.get(self.kind_of(w, entry), (None, {}, None))[1]
        if kind in self.records or kind == "yes or no" or "values" in word or any(entry in listed(f["entry"]) for _, f, _ in w.values) or any(entry in f["fields"] for _, f, _ in w.needs):
            return False
        return all(tests(t)[1]("") for t in word.get("tests", []))

    def learned(self, w, record, shown):
        """Whoever asks sees only what a grant lets them learn, and each such grant opens something."""
        personal = [x for x in shown if x in self.records[record][0]["fields"] and "personal" in self.row(record, x)] if record else []
        for who, own in self.callers(w):
            may = [x for n, f, _ in w.learns if "what" in f and bare(f["who"]) == bare(who) and (own or f["of"].startswith(OF_ANY)) for x in self.meant(n, record, f["what"])]
            if bad := [x for x in personal if x not in may]:
                raise Stop(f"{w.name}: it shows {who} the {bad[0]} of {an(record)}, and no grant lets them learn it")
            if (taken := self.taken(w)) and any("personal" in self.row(w.made, x) for x in taken[1]) and not any("same" in f and bare(f["who"]) == bare(who) for _, f, _ in w.learns):
                raise Stop(f"{w.name}: it tells {who} that another {w.made} holds the same {show('any', taken[1])}, and no grant lets them learn it")
        for n, f, _ in w.learns:
            if "what" in f and (idle := [x for x in f["what"] if not set(self.meant(n, record, x)) & set(personal)]):
                raise Stop(f"{w.name}: {n}: this workflow shows no {idle[0]}")
            if "same" in f and not self.taken(w):
                raise Stop(f"{w.name}: {n}: this workflow never tells them")

    def theirs(self, w, record):
        """Whose record it is: a person reaches only their own, and the rules say whether a role may act on the record of its holder."""
        one = w.made or record
        for n, f, _ in w.grants:
            own = "signed in with" in f or "as" in f
            if self.kind(f["who"]) == "person" and not own and one and self.about_a_person(one) and f.get("for") != ANYONE:
                raise Stop(f"{w.name}: {n}: {f['who']} could reach every {one}, whoever it is about. Say what they signed in with, or as which record they may")
            if own and "for" in f:
                raise Stop(f"{w.name}: {n}: it is for {f['for']}, and only for whoever it is about")
            mine = one and self.records[one][0].get("belongs to")
            if "as" in f and one and not any("belonging to" in x for _, x, _ in w.sees):
                if not mine or bare(self.row(one, mine)["is"]) != f["as"]:
                    raise Stop(f"{w.name}: {n}: {an(one)} belongs to no {f['as']}, so nobody can tell which ones are theirs")
                if w.saved and self.fills(w).get(mine, ("",))[0] == "entry":
                    raise Stop(f"{w.name}: {n}: they could give the {one} to another {f['as']}, because they name the {mine} themselves")
            banned = any(self.acts_of(w) & set(b["acts"]) for _, b, _ in self.bans)
            if self.kind(f["who"]) == "role" and w.made and self.about_a_person(w.made) and (f.get("for") == THEMSELVES_TOO) == banned:
                raise Stop(f"{w.name}: {n}: " + (f"it lets {f['who']} act on their own {w.made}, and a ban forbids it" if banned else
                           f'no rule says whether {f["who"]} may act on their own {w.made}. Say "for: {THEMSELVES_TOO}", or ban it'))
        for _, f, _ in w.sees:
            if "of each" not in f or w.outside:
                continue
            rec, own = self.records[f["of each"]][0], "belonging to" in f
            wide = [x for _, x, _ in w.grants if x.get("for") != ANYONE]
            if self.about_a_person(f["of each"]) and wide and not own:
                raise Stop(f"{w.name}: {wide[0]['who']} would see every {f['of each']}, whoever it belongs to. Say whose they see, or grant it for {ANYONE}")
            if own and not any(x.get("as") == rec.get("belongs to") for _, x, _ in w.grants):
                raise Stop(f"{w.name}: it shows what belongs to them, and no grant says which {rec.get('belongs to', 'record')} they are")
            if f["of each"] not in self.limits:
                raise Stop(f"{w.name}: no rule gives the longest list of {f['of each']}s")

    def kept_whole(self):
        """What the workflows together do to each record."""
        for record, (f, _) in self.records.items():
            mine = [w for w in self.workflows.values() if w.made == record]
            for k, x in f["fields"].items():
                gone = [w.name for w in mine if k in (w.erased or {}).get("fields", [])]
                if bool(gone) != (x["always there"] == "until it is erased") and (x["always there"] != "no"):
                    raise Stop(f"{record}, {k}: it is always there: {x['always there']}, and {'no workflow erases it' if not gone else gone[0] + ' erases it'}")
                for w in mine:
                    if w.saved and x["always there"] != "no" and k not in self.fills(w):
                        raise Stop(f"{w.name}: {an(record)} always has {an(k)}, and it saves one without")
                    source, name = self.fills(w).get(k, ("", ""))
                    if source == "entry" and x["always there"] != "no" and w.entries[name]["if left out"] == "nothing":
                        raise Stop(f"{w.name}: {an(record)} always has {an(k)}, and they may leave out the {name}")
            if idle := [k for k in f["fields"] if not any(k in self.fills(w) for w in mine)]:
                self.concerns.append(f"{record}: no workflow fills {show('and', idle)} yet")
            reached = {b for _, b in self.moves(record)}
            if missing := [s for s in f["stages"] if s not in reached]:
                raise Stop(f'{record}: no workflow brings one to "{missing[0]}"')
            if stuck := [s for s in f["stages"] if s not in f["final"] and not any(a == s and b != s for a, b in self.moves(record))]:
                raise Stop(f'{record}: no workflow takes one from "{stuck[0]}", and no rule calls that final')
            if dead := [s for s in f["final"] if any(a == s for a, _ in self.moves(record))]:
                raise Stop(f'{record}: "{dead[0]}" is final, and a workflow takes one from it')
        asked = {w.asked["service"] for w in self.workflows.values() if w.asked}
        if deaf := asked - {f["service"] for w in self.workflows.values() for _, f, _ in w.replies}:
            self.concerns.append(f"we ask for {sorted(deaf)[0]}, and no workflow takes the answer")
        for word, (_, f, _) in self.words.items():
            for file, rule, text in self.exact() if "values" in f else ():
                said = [v for v in f["values"] if re.search(rf"\b{re.escape(v)}\b", text)]
                if len(said) > 1 and len(said) < len(f["values"]):
                    self.concerns.append(f'{file}, {rule}: these words name {", ".join(said)}, and not {", ".join(v for v in f["values"] if v not in said)}: "{text}"')

    def exact(self):
        """Every text that people see: its file, its rule and its words."""
        for f in (self.change.whole_parent, *self.change.whole):
            for n, r in rules(f.block).items():
                yield from ((f.name, n, t) for t in [r.get("otherwise", ""), *(x["words"] for x in patterns_of(r).values() if "words" in x)] if t)

    # ---------- what must follow

    def owed(self):
        """The workflow that carries out each duty, for each value that the duty names. A value without one stops."""
        self.carriers = {}
        for n, f, r in self.duties:
            doing = [w for w in self.workflows.values() if any(x.get("event") == f["event"] for _, x, _ in w.triggers) and f["action"] in self.acts_of(w) | {w.name}]
            out = self.carriers[n] = {}
            for v in self.words[f["for each"]][1]["values"] if "for each" in f else [None]:
                out[v] = next((w for w in doing if v is None or v in self.given(w, f["for each"])), None)
                if not out[v]:
                    raise Stop(f'{n}: when "{f["event"]}" is announced, no workflow does this' + (f" for {v}" if v else "") + ". Add one, or change the duty")
            if len(out) > 1:
                about, lasts = self.events[f["event"]].made, self.lasts(n, f)
                ends = f" The duty ends when the {about} is no longer at {show('quoted', lasts)}, because each of them checks that." if lasts else ""
                self.concerns.append(f"{n}: {len(out)} workflows carry it out, each by itself. When one fails, the others stand, and somebody answers for it after {f['time']}.{ends}")

    def lasts(self, name, f):
        """The stages in which each workflow that carries out a duty still acts, or nothing when one of them never looks."""
        looks = [self.guard(w, self.events[f["event"]].made) for w in self.carriers[name].values()]
        return None if None in looks else [s for s in looks[0][1] if all(s in x[1] for x in looks)]

    def given(self, w, word):
        """The values that a workflow gives a record's field when an event starts it, and nobody fills the entry."""
        return {w.entries[k]["if left out"] for k, x in self.records[w.made][0]["fields"].items() if bare(x["is"]) == word and k in w.entries}
