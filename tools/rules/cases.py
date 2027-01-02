"""Play each case of a change request on its rules, and write the cases that RI-2's engine runs.

This player reads the rules and never the artifacts. So two readings of one rule meet in each case: what the player says must happen,
and what the engine does with the artifacts. The player also checks what the case itself claims, such as who refuses and what is kept.

A case names its caller, the situation it starts from, and what they give:

| Line | Holds |
|---|---|
| `caller` | A person of the cast, another domain, `nobody` for somebody who proves nothing, or `time` when a deadline passes |
| `as` | The role they act in |
| `holds the role` | `never`, or `no longer` once the owner took it back. Without this line they hold it |
| `signed in with` | The address that they proved, when it is not the one the cast gives |
| `known as` | The reference by which another domain names them to this one, where it signs this domain's people in |
| `answer` | Which answer another domain gives, when several start the workflow |
| `start`, `after` | A situation of the parent, or the earlier cases that lead up to this one |
| `then` | The event of a run that succeeds |
| `refused by` | The heading of the rule that refuses, `no grant`, or `no such` and the record |
| `keeps`, `shows`, `learns` | Fields of each record that the run changed, the words they see, and the answer, the card or the list that they get |
| `asks for` | Which request another domain makes, when it may make several |
| `answers` | What each party outside says to the request: `the mail server: password refused`, or `web_contacts: {current email: ...}`. A case without it takes the answer that does the work, and `nothing` is no answer |
| `leaves` | What an outside system that changes something holds afterwards, where it differs from before |
| `follows` | The events of the runs that this one's event starts, in the order of their workflows' names |
"""
import re

from catalog import FREE, GIVEN, SO, UNSURE, Stop, answer, asked_of, bare, equals, seconds, snake, tests
from domain import listed
from worked import NOTE, told

LINES = {"title", "caller", "as", "holds the role", "signed in with", "known as", "answer", "start", "after", "request", "then", "refused by", "keeps", "shows", "learns", "asks for", "answers", "leaves", "follows", "because", "from"}
NEED = {"title", "caller", "request", "because"}
NOBODY, TIME, NO_GRANT, NO_SUCH, NOTHING = "nobody", "time", "no grant", "no such ", "nothing"
NEVER, NO_LONGER = "never", "no longer"
STAKEHOLDER = "stakeholder@example.org"  # who a case's domain answers to, in a store of the case's own


PLACES = {"not_mutated": "refuses", "unknown": "loses_the_answer"}  # how the component's check makes a log answer so


class Result:
    """How one run ends."""
    def __init__(self, outcome, refused=None, stops=None, shows=None):
        self.outcome, self.refused, self.stops, self.shows = outcome, refused, stops, shows
        self.change = self.record = self.learns = self.event = self.path = self.answer = None  # what it did, and the record that its event is about
        self.varies = False  # whether its words depend on the run
        self.changed = []  # each record as the run leaves it, or as it was when the run removes it
        self.kind, self.takes = "refused" if refused else "accepted", None  # the class of the outcome, and what the outside system was given


class Player:
    def __init__(self, writer, cast):
        self.x, self.d, self.used = writer, writer.d, set()
        self.cast = {" ".join(p[k] for k in ("first_name", "middle_name", "last_name") if p[k]): p for p in cast["people"]}
        self.starts = self.d.change.whole_parent.cases
        self.through = any("signs_in_through" in writer.proof(who) for who in self.d.people)  # another domain signs our people in
        self.cases = {f"{f.op}/{n}": (self.d.workflows[f.title], c) for f in self.d.change.whole for n, c in f.cases.items()}
        for n, (_, c) in self.cases.items():
            if c.get("holds the role", NEVER) not in (NEVER, NO_LONGER) or "holds the role" in c and "as" not in c:
                raise Stop(f"{n}: somebody holds a role that they act in, or {NEVER} did, or holds it {NO_LONGER}")
            if NEED - c.keys() or c.keys() - LINES or ("then" in c) == ("refused by" in c) or ("start" in c) == ("after" in c):
                raise Stop(f"{n}: a case holds {', '.join(sorted(NEED))}, then or refused by, and start or after. Look at: {', '.join(sorted(c.keys() - LINES)) or 'what is missing'}")

    # ---------- who asks, and what they give

    def before(self, name):
        """The earlier cases that lead up to a case, in order."""
        _, c = self.cases[name]
        if "start" in c and c["start"] not in self.starts:
            raise Stop(f'{name}: the parent has no start called "{c["start"]}"')
        chain = c["after"] if "after" in c else self.starts[c["start"]].get("after", [])
        for x in chain:
            if x not in self.cases:
                raise Stop(f"{name}: no case is called {x}")
        return chain

    def caller(self, name, c):
        """What the platform knows about a caller: the domain they are, or the name they proved. That is their address, or for a person whom another
        domain signs in, its reference for them."""
        who = c["caller"]
        if who == NOBODY:
            return None, ""
        if who in self.d.people and self.d.kind(who) == "member":
            return who, who
        if who not in self.cast:
            raise Stop(f'{name}: the cast has nobody called "{who}"')
        if self.through and "as" not in c:
            if "known as" not in c:
                raise Stop(f"{name}: say what {who} is known as here, because another domain signs our people in")
            return None, c["known as"]
        return None, c.get("signed in with", self.cast[who]["email_address"])

    def named(self, v):
        """The case behind a phrase such as "the contact of register_contact/case.wants_wallet", or nothing."""
        case = v.split(" of ", 1)[1] if v.startswith("the ") and " of " in v else None
        return case if case in self.cases else None

    def given(self, name, w, c):
        """The value of each entry: what they give, or what it is when they leave it out."""
        if odd := c["request"].keys() - w.entries.keys():
            raise Stop(f"{name}: {w.name} takes no entry called {', '.join(sorted(odd))}")
        out = {}
        for e, x in w.entries.items():
            v = c["request"].get(e)
            v = v and self.named(v) or v
            if v is None and x["if left out"] == "we refuse":
                raise Stop(f"{name}: the platform itself refuses a request without the {e}. Give it as spaces")
            blank = v is None or isinstance(v, str) and not v.strip()
            out[e] = ("" if x["if left out"] in ("nothing", "we refuse") else x["if left out"]) if blank else v
        return out

    def found(self, w, entry, give, state):
        """The record that an entry names, by its identifier or by the field that finds it."""
        x = w.entries[entry]
        record, by = bare(x["is"]), x.get("by")
        same = (lambda r: r["fields"].get(by) == self.kept(record, by, give[entry])) if by in self.d.records[record][0]["fields"] else lambda r: r["id"] == give[entry]
        return next((r for r in state if r["type"] == record and give[entry] and same(r)), None)

    def whose(self, record):
        """Everybody whom a record names."""
        return {record["fields"].get(k) for k, f in self.d.records[record["type"]][0]["fields"].items() if "names" in f} - {None}

    def about_them(self, w, give, state, names):
        """Whether one of the records that their entries name is about somebody with one of these names."""
        there = [self.found(w, e, give, state) for e, x in w.entries.items() if bare(x["is"]) in self.d.records]
        return any(r and names & self.whose(r) for r in there)

    # ---------- one run

    def kept(self, record, field, value):
        """A value in the form in which the record keeps it."""
        kind = bare(self.d.row(record, field)["is"])
        return self.d.same[kind][1](value) if kind in self.d.same and isinstance(value, str) else value

    def play(self, name, state):
        """One run of a case, on the records that are there. It changes them."""
        w, c = self.cases[name]
        if c["caller"] == TIME:
            return self.wait(name, w, c, state)
        result, result.path = self.turn(name, w, c, state)
        return result

    def wait(self, name, w, c, state):
        """Time passes until a deadline of this workflow. Every record that has stood too long by then has its run, and the case is about one of them."""
        due = next((f for _, f, _ in w.triggers if "time" in f), None)
        if not due:
            raise Stop(f"{name}: no deadline starts {w.name}")
        mine = None
        for u in sorted(self.d.workflows.values(), key=lambda u: u.op):
            for n, f, _ in u.triggers:
                if "time" in f and seconds(f["time"]) <= seconds(due["time"]):
                    for record in [r for r in state if r["type"] == f["record"] and r["stage"] == f["stage"]]:
                        entry = u.naming(f["record"])
                        result, _ = self.turn(f"{name} > {u.op}", u, {"request": {entry: record["id"]}}, state, n)
                        self.follow(name, result, state)
                        if u is w and record["id"] == self.named(c["request"][entry]):
                            mine = result
        if not mine:
            raise Stop(f"{name}: no deadline of {w.name} waits for this record")
        return mine

    def follow(self, name, event, state):
        """The runs that an event starts, and those that their events start. A run that announced nothing starts none."""
        out = []
        for op, w in sorted((w.op, w) for w in self.d.workflows.values() if event.event and any(f.get("event") == event.event for _, f, _ in w.triggers)):
            entry = w.naming(event.record["type"])
            by = next(n for n, f, _ in w.triggers if f.get("event") == event.event)
            if any(r["id"] == event.record["id"] and r["type"] == event.record["type"] and r["stage"] in self.d.waits(w).get(by, {}) for r in state):
                self.used.add((w.op, by))  # it comes too early, or no longer matters
                continue
            result, _ = self.turn(f"{name} > {op}", w, {"request": {entry: event.record["id"]} if entry else {}}, state, by)
            out += [result, *self.follow(f"{name} > {op}", result, state)]
        return out

    def turn(self, name, w, c, state, by=None):
        """One run of a workflow, and the path that starts it. When nobody asks, a trigger starts it: an event or a deadline."""
        d, x, dbwf = self.d, self.x, self.x.id("DBWF", w.op)
        member, address = self.caller(name, c) if not by else (None, "")
        use = lambda heading, shared=False: self.used.add(("" if shared else w.op, heading))
        stranger = x.refusal(w)
        # may they start it
        if by:
            use(by)
            grants, path = [], None
        elif member:
            paths = [(n, f, r) for n, f, r in w.triggers if member in (f.get("member"), asked_of(f["service"])[1] if "service" in f else None)]
            if "answer" in c:
                paths = [p for p in paths if p[1].get("answer") == c["answer"]]
            if "asks for" in c:
                paths = [p for p in paths if p[1].get("request") == c["asks for"]]
            if not paths and not {"answer", "asks for"} & c.keys():
                use(d.stranger[0], shared=True)
                return Result("refused", NO_GRANT, f"{dbwf}#GS/command/role", stranger), None
            if len(paths) != 1:
                raise Stop(f"{name}: {len(paths)} triggers fit {member}. Say which answer it gives")
            use(paths[0][0])
            grants, path = [], next(p for n, p, _, _ in x.paths(w) if n == paths[0][0])
        else:
            as_role = bare(c.get("as", ""))
            grants = [(n, f, r) for n, f, r in w.grants if address and (bare(f["who"]) == as_role if as_role else d.kind(f["who"]) == "person")]
            path = None
            if not grants:
                proves = not address and w.grants  # the platform asks what a caller proves first, and then looks for a role
                use(d.stranger[0], shared=True)
                return Result("refused", NO_GRANT, f"{dbwf}#GS/command/{'needs' if proves else 'role'}", stranger), path
            if "holds the role" in c:
                return Result("refused", NO_GRANT, f"{dbwf}#GS/command/role", f"You do not hold the role {as_role}."), path
        give, artifact = self.given(name, w, c), x.workflow(w)[f"DBWF_{w.op.upper()}"]["declaration"]
        step = lambda: f"{dbwf}#GD/{next(g['step'] for g in artifact['GD'] if 'any_of' in g)}"
        own = lambda has: next((g for g in grants if "signed in with" not in g[1] or has(g[1]["signed in with"]) == address), None)
        # which record they are, when they may act only as one
        account = None
        if grants and "as" in grants[0][1]:
            n, f, _ = grants[0]
            account = next((r for r in state if r["type"] == f["as"] and r["stage"] == f["at"] and address in self.whose(r)), None)
            if not account:
                return Result("refused", n, f"{dbwf}#GS/command/account", stranger), path
            use(n)
        # whether a record that they name is their own, where nobody may act for themselves
        for n, _, r in d.bans if grants and "as" in c else ():
            if d.applies(n, w) and self.about_them(w, give, state, {address, c.get("known as")}):
                use(n, True)
                return Result("refused", n, f"{x.id('DPCN', d.name)}#{x.row(n, r)}", r["otherwise"]), path
        # whose record it is
        about = w.made or d.shown(w)[0]
        entry = w.naming(about) if about else None
        record = None
        if not w.saved and entry:
            record = self.found(w, entry, give, state)
            if record and account and record["fields"].get(d.records[about][0]["belongs to"]) != account["id"]:
                record = None  # the words are the same for a record that is not theirs
            whether = x.answers_whether(w)
            if not record and not whether:
                known = next(((n, f["words"]) for n, f, _ in w.says if f.get("no such") == about), None)
                if known:
                    use(known[0])
                    return Result(x.done(w), None, None, known[1]), path
                if there := d.known(w, about):
                    use(there[0])
                    return Result(x.unknown(about), there[0], None, there[1]["otherwise"]), path
                guard = d.guard(w, about)
                if w.members and guard:
                    use(guard[0])
                    return Result(x.wrong_stage(w, guard), guard[0]), path
                return Result("refused", NO_SUCH + about, None, stranger), path
            if record and grants:
                if not own(record["fields"].get):
                    return Result("refused", grants[0][0], step(), stranger), path
                use(own(record["fields"].get)[0])
        # what they give
        for n, r, _, _ in x.checks[w.op]:
            if not self.holds(w, n, r, give):
                use(n, n in d.shared)
                return Result("refused", n, x.refuses(w, n), r["otherwise"]), path
        if w.outside:
            for n, _, _ in grants[:1]:
                use(n)
            return self.work_out(name, w, c, give, use) if w.worked else self.reach(name, w, c, give, use), path
        # at which stage another record stands, which the run only looks at
        for n, f, r in w.stages:
            if f["record"] != about:
                found = self.found(w, w.naming(f["record"]), give, state)
                guard = d.guard(w, f["record"])
                if not found or found["stage"] not in guard[1]:
                    use(n)
                    return Result(x.wrong_stage(w, guard), n, None, r["otherwise"]), path
        for n, f, r in w.exists:
            if f["record"] != about and not self.found(w, w.naming(f["record"]), give, state):
                use(n)
                return Result(x.unknown(f["record"]), n, None, r["otherwise"]), path
        if w.saved:
            record = {"type": about, "id": name, "stage": None, "fields": {}}
            for f, (kind, source) in d.fills(w).items():
                source = d.fills(w)[source][1] if kind == "field" else source
                record["fields"][f] = self.kept(about, f, give[source]) if kind != "caller" else account["id"] if account else address
            if grants:
                if not own(record["fields"].get):
                    return Result("refused", grants[0][0], step(), stranger), path
                use(own(record["fields"].get)[0])
        elif grants and not entry:
            use(grants[0][0])
        # at which stage it stands
        if about and record and not w.saved and (guard := d.guard(w, about)) and not record["stage"] in guard[1]:
            use(guard[0])
            return Result(x.wrong_stage(w, guard), guard[0], None, guard[2]["otherwise"] if w.grants else None), path
        # whether somebody else holds the value
        fields = {**record["fields"]} if record else {}
        if not w.saved:
            for f, (kind, source) in d.fills(w).items():
                fields[f] = self.kept(about, f, give[source]) if kind == "entry" else record["fields"].get(source)
        if d.taken(w):
            n, shared, r = d.taken(w)
            live = r["unique"].get("while at", d.records[about][0]["stages"])
            alike = lambda held: {d.alike.get(f, lambda t: t)(held[f]) for f in shared if held.get(f)}
            if d.after(w, record["stage"]) in live and any(alike(fields) & alike(o["fields"]) for o in state if o["type"] == about and o is not record and o["stage"] in live):
                outcome, words = x.not_free(w)
                own_guard = next((g for g, f, _ in w.values if f["value"] == FREE), None)
                use(own_guard or n, not own_guard)
                return Result(outcome, own_guard or n, None, words), path
        # all or nothing
        done = Result(x.done(w), None, None, " ".join([f["words"] for _, f, _ in w.says if not {"when", "no such"} & f.keys()] +
                                                      [f["words"] for _, f, _ in w.adds if give[equals(f["when"])[0]] == equals(f["when"])[1]]) or None)
        done.event = w.event
        for part in (w.says, w.sees, w.answers):
            for n, _, _ in part:
                use(n)
        for n, f, _ in w.adds:
            if give[equals(f["when"])[0]] == equals(f["when"])[1]:
                use(n)
        self.see(w, done, state, record, give, account)
        if w.saved:
            record["stage"] = w.saved["stage"]
            state.append(record)
            done.change, done.changed = "created", [dict(record, fields=dict(record["fields"]))]
        elif w.made and "what" in (w.erased or {}):
            state.remove(record)
            done.change, done.changed = "removed", [record]
        elif w.made:
            of = (w.moves or {}).get("of")
            done.change, done.changed = "updated", []
            for r in [r for r in state if r["type"] == about and r["fields"].get(of) == give[of] and r["stage"] in d.before(w)] if w.many else [record]:
                was = {**r["fields"], "stage": r["stage"]}
                r["stage"] = d.after(w, r["stage"])
                r["fields"] = {f: v for f, v in ({**r["fields"], **(fields if not w.many else {})}).items() if f not in (w.erased or {}).get("fields", [])}
                now = {**r["fields"], "stage": r["stage"]}
                done.changed.append({"type": about, "id": r["id"], "stage": r["stage"], "fields": dict(r["fields"]), "changed": [k for k in now if now[k] != was.get(k)]})
        done.record = done.changed[0] if done.changed and not w.many else None
        return done, path

    def held(self, name):
        """What the outside system of a case holds before it, by the situation that the case starts from."""
        w, c = self.cases[name]
        return self.starts[c["start"]].get(w.outside["who"]) or {}

    def reach(self, name, w, c, give, use):
        """The end of a run whose work an outside system does. The case says what each party outside answers, and the engine finds out whether that is so."""
        d, x, said = self.d, self.x, c.get("answers", {})
        if odd := said.keys() - {w.outside["who"], *(asked_of(f["service"])[1] for _, f, _ in w.needs)}:
            raise Stop(f"{name}: nobody asks {sorted(odd)[0]} anything here")
        got = dict(give)
        for n, f, r in w.needs:
            who = asked_of(f["service"])[1]
            if who not in said:
                raise Stop(f"{name}: say what {who} answers")
            if said[who] == NOTHING:
                use(n)
                end = Result(x.missing(n), n, None, r["otherwise"])
                end.kind = "unavailable"
                return end
            if said[who].keys() != set(f["gives"]):
                raise Stop(f"{name}: {who} gives {', '.join(f['gives'])}")
            got |= said[who]
        by = next((f for _, f, _ in w.members), None)
        if by:
            asked = next(f for n, f, _ in w.members if c.get("asks for", f["request"]) == f["request"])
            got |= {k: d.letters[asked["request"]][k] for k in ("subject", "text") if asked["request"] in d.letters}
        door = x.carries(w)[2]
        takes = {at: got[y["field"] if y["field"] in got else next(k for k in got if snake(k) == y["field"])] for at, (y, _) in x.passes(w, door).items()}
        answer_ = said.get(w.outside["who"], w.event)
        if answer_ == w.event:
            done = Result(x.done(w), None, None, w.says[0][1]["words"] if w.says else None)
            done.event = w.event
            for part in (w.says, w.sees, w.answers):
                for n, _, _ in part:
                    use(n)
            if w.sees:
                self.seen(name, w, done, give)
        else:
            n, f = next(((n, f) for n, f, _ in w.told if f["answer"] == answer_), (None, None))
            if not n:
                raise Stop(f'{name}: no rule says what "{answer_}" means')
            use(n)
            done = Result(snake(answer_), n if SO[f["so"]] != "accepted" else None, None, f["words"])
            done.kind, done.answer = SO[f["so"]], answer_
        done.takes = takes
        if ("leaves" in c) != (done.event is not None and door["serves"] == "mutate_external"):
            raise Stop(f"{name}: the case {'says' if 'leaves' in c else 'does not say'} what {w.outside['who']} holds afterwards")
        return done

    def work_out(self, name, w, c, give, use):
        """The end of a run that has something computed and hands the result to an outside system, which takes it unless the case says otherwise. The case says
        how the computation ends and what it gives."""
        d, x, said = self.d, self.x, c.get("answers", {})
        ends = x.endings(w)
        end = next((k for k, e in ends.items() if c.get("then") == (w.event if k == w.worked["when"] else e[0].split(" · ")[-1])), None)
        if not end:
            raise Stop(f"{name}: no rule refuses it, so it says how the {w.worked['what']} ends: {w.event}, or a response of its own")
        n, outcome, words, varies, card = ends[end]
        gives = told(name, w, d.computation(w)[0], end, c)
        shown = {k: gives[k] if k in gives else give[k].strip() for k in d.cards[card] if k in gives or k not in d.values(w)}
        use(n)
        full = re.sub(r"\{(.+?)\}", lambda m: give[m[1]].strip(), words) if words else None
        done = Result(outcome, None, None, full)
        done.varies, done.learns = varies, {"card": shown}
        if odd := said.keys() - ({w.outside["who"]} if end == w.worked["when"] else set()):
            raise Stop(f"{name}: nobody asks {sorted(odd)[0]} anything here")
        if end != w.worked["when"]:
            done.answer = n.split(" · ")[1]
            return done
        done.event, done.takes = w.event, shown
        if w.outside["who"] in said:
            note = next(((n, f) for n, f, _ in w.notes if f["answer"] == said[w.outside["who"]]), None)
            if not note:
                raise Stop(f'{name}: no rule says what "{said[w.outside["who"]]}" means')
            use(note[0])
            done.shows, done.varies, done.answer = " ".join(t for t in (full, note[1]["words"]) if t), True, note[1]["answer"]
        return done

    def seen(self, name, w, done, give):
        """The card of what the outside system holds: of the one that they name, or of each, the newest first."""
        f, d = w.sees[0][1], self.d
        x = self.x.stand_in(w)
        rows, holds = d.cards[f["card"]], self.held(name).get(x["holds"]) or {}
        thing = next(t for t, _ in d.passing.values() if set(rows) <= t["fields"].keys())["fields"]
        fill = lambda k, m, i: i if self.x.wire(k) == x["named_by"] else "yes" if m.get(x["worked_out"].get(self.x.wire(k))) else m.get(k, "no" if thing[k]["is"] == "yes or no" else "")
        cards = {i: {k: fill(k, m, i) for k in rows} for i, m in holds.items()}
        if "of each" not in f:
            entry = next(iter(give.values()))
            if entry not in cards:
                raise Stop(f"{name}: {w.outside['who']} holds no {entry}")
            done.learns = {"card": cards[entry]}
            return
        if not next(iter(give.values())).strip().isdigit():
            raise Stop(f"{name}: no guard refuses this, and it says no page: {next(iter(give.values()))}")
        size, page = int(d.limits[f["of each"]]), int(next(iter(give.values())))
        every = [cards[i] for i in sorted(cards, key=int, reverse=True)]
        done.learns = {"cards": [(None, y) for y in every[(page - 1) * size:page * size]]}
        done.more = len(every) > page * size

    def holds(self, w, heading, rule, give):
        """Whether what they give passes one check."""
        if "must be" in rule:
            f = rule["must be"]
            return all(give[e] != "" if f["value"] == GIVEN else give[e] == f["value"] for e in listed(f["entry"]))
        word = rule.get("one of") or rule["has"]
        for e, x in w.entries.items():
            if bare(x["is"]) == word["word"] and not (give[e] == "" and x["if left out"] == "nothing"):
                if not (give[e] in word["values"] if "values" in word else all(tests(t)[1](give[e]) for t in word["tests"])):
                    return False
        return True

    def see(self, w, done, state, record, give, account):
        """The card or the answer that they get."""
        d = self.d
        for _, f, _ in w.answers:
            if "value" in f:
                _, stages, field = answer(f["value"])
                if stages and field:
                    done.learns = {"stands": record["id"] if record and record["stage"] in stages else None}
                    continue
                done.learns = {"yes_no": bool(record and record["stage"] in stages)} if stages else {"value": record["fields"][field]}
        for _, f, _ in w.sees:
            of, fields = d.shown(w)
            card = lambda r: {k: r["stage"] if k == "stage" else r["fields"].get(k) for k in fields}
            if "of each" not in f:
                done.learns = {"card": card(record)}
                continue
            guard = f.get("stages") or [s for s in d.records[of][0]["stages"] if s not in f.get("any stage but", [])]
            theirs = lambda r: "belonging to" not in f or r["fields"].get(d.records[of][0]["belongs to"]) == account["id"]
            narrow = lambda r: all(give[e] in ("", r["stage"] if e == "stage" else r["fields"].get(e)) for e in f.get("narrowed by", []))
            done.learns = {"cards": [(r["id"], card(r)) for r in state if r["type"] == of and r["stage"] in guard and theirs(r) and narrow(r)][:int(d.limits[of])]}

    # ---------- a case, and what it claims

    def check(self, name):
        """The result of a case on the rules, after its earlier cases. It stops when the case claims something else."""
        state, sent = [], []
        for earlier in self.before(name):
            result = self.play(earlier, state)
            if result.refused:
                raise Stop(f"{name}: it starts after {earlier}, and {result.refused} refuses that one")
            sent.append((earlier, result))
            self.follow(earlier, result, state)
        _, c = self.cases[name]
        result = self.play(name, state)
        want, got = c.get("then"), result.event or (result.refused is None and (result.answer or result.outcome))
        if "refused by" in c and result.refused != c["refused by"] or want and (result.refused or want != got):
            raise Stop(f"{name}: the case says {want or 'refused by ' + c['refused by']}, and the rules say {'refused by ' + result.refused if result.refused else got}")
        if "shows" in c and c["shows"] != result.shows:
            raise Stop(f'{name}: the case shows "{c["shows"]}", and the rules show "{result.shows}"')
        acts = {(self.cases[n][1]["caller"], bare(self.cases[n][1]["as"])) for n, _ in [*sent, (name, result)] if "as" in self.cases[n][1] and "holds the role" not in self.cases[n][1]}
        for n, f, _ in self.d.apart:
            if both := {p for p, r in acts if r == f["roles"][0]} & {p for p, r in acts if r == f["roles"][1]}:
                raise Stop(f"{name}: {both.pop()} acts in two roles, and {n} forbids it")
        self.keeps(name, c, result)
        self.learns(name, c, result)
        after = self.follow(name, result, state) if c["caller"] != TIME else []
        if [r.event or r.outcome for r in after] != c.get("follows", []):
            raise Stop(f"{name}: the case says that {c.get('follows', 'nothing')} follows, and the rules say {[r.event or r.outcome for r in after] or 'nothing'}")
        return result, sent, after, state

    def keeps(self, name, c, result):
        if "keeps" not in c:
            if result.changed:
                raise Stop(f"{name}: it changes a record, and the case does not say what we keep")
            return
        if (c["keeps"] == NOTHING) != (result.change == "removed"):
            raise Stop(f"{name}: the case and the rules disagree on whether we keep the record")
        if c["keeps"] == NOTHING:
            return
        if not result.changed:
            raise Stop(f"{name}: the case keeps something, and the rules change nothing")
        for now, (k, v) in [({**r["fields"], "stage": r["stage"]}, claim) for r in result.changed for claim in c["keeps"].items()]:
            if (now.get(k) or NOTHING) != (self.named(v) or v):
                raise Stop(f'{name}: the case keeps "{v}" as the {k}, and the rules keep "{now.get(k) or NOTHING}"')

    def learns(self, name, c, result):
        w = self.cases[name][0]
        if (result.learns is None) != ("learns" not in c):
            raise Stop(f"{name}: the case {'does not say' if result.learns else 'says'} what they learn, and the rules {'show it' if result.learns else 'show nothing'}")
        if not result.learns:
            return
        (kind, found), = result.learns.items()
        said = {"yes_no": lambda: "yes" if found else "no", "stands": lambda: f"the {answer(w.answers[0][1]['value'])[2]} of {found}" if found else NOTHING, "value": lambda: found, "card": lambda: {k: v for k, v in found.items() if (k in c["learns"] if w.outside else v)},
                "cards": lambda: [f"the {self.d.shown(w)[0]} of {n}" for n, _ in found]}[kind]()
        if kind == "cards" and w.outside and not c["learns"]:
            said = found
        elif kind == "cards" and c["learns"] and isinstance(c["learns"][0], dict):  # each by some of its fields, because the runs that made them have no case
            said = [{k: v for k, v in card.items() if k in want} for (_, card), want in zip(found, c["learns"])] + found[len(c["learns"]):]
            if said == [{k: self.named(v) or v for k, v in want.items()} for want in c["learns"]]:
                return
        if kind == "card" and {k: v if isinstance(v, list) else self.named(v) or v for k, v in c["learns"].items()} == said:
            return
        if c["learns"] != said:
            raise Stop(f"{name}: the case says that they learn {c['learns']}, and the rules say {said}")

    # ---------- the run cases

    def value(self, record, field, v):
        kind = bare(self.d.row(record, field)["is"]) if field != "stage" else "stage"
        if kind in self.d.records:
            return "@" + self.mark(v)
        return v == "yes" if kind == "yes or no" else snake(v) if kind == "stage" else v

    def card(self, record, fields):
        return {snake(k): self.value(record, k, v) for k, v in fields.items() if v is not None}

    def request(self, name, path):
        """What the platform receives for a case."""
        w, c = self.cases[name]
        member, address = self.caller(name, c)
        out = {"caller": address, "public_name": self.x.b["workflows"][w.name], "request": {}}
        for e, holds, shape, _ in self.x.inputs(w):
            if e in c["request"]:
                v = c["request"][e]
                made = self.named(v)
                out["request"][holds] = "@" + self.mark(made) if made else v == "yes" if shape["holds"] == "yes_no" else snake(v) if e == "stage" and shape["holds"] == "text" else v
        if path:
            out["path"] = path
        if "as" in c:
            holding, held = [{"principal": address, "role": bare(c["as"])}], c.get("holds the role")
            out |= {"acting_as": bare(c["as"]), **({"known_as": c["known as"]} if "known as" in c else {}), **({} if held == NEVER else {"revoked": holding} if held else {"holds": holding})}
        return out

    @staticmethod
    def mark(name):
        return name.replace("/", "_").replace(".", "_")

    def run_cases(self):
        """Every case, as RI-2's engine runs it."""
        out = []
        for number, name in enumerate((n for n in self.cases if all(self.cases[x][1]["caller"] != TIME for x in [*self.before(n), n]) and not self.elsewhere(n)), 1):  # that runner cannot let time pass
            w, c = self.cases[name]
            result, sent, after, _ = self.check(name)
            if w.outside:
                out.append((self.worked_case if w.worked else self.outside_case)(number, name, result))
                continue
            made, changes = lambda i: "@" + self.mark(i), []
            for r in result.changed:
                of, now = r["type"], {**r["fields"], "stage": r["stage"]}
                held = {} if result.change == "removed" else {"record": self.card(of, now if result.change == "created" else {k: now[k] for k in r["changed"]})}
                # only a case can name a record for the engine, and it learns a new one's name from this run
                changes.append({"type": snake(of), "change": result.change, **({"id": made(r["id"])} if r["id"] in self.cases and result.change != "created" else {}), **held})
            shown, gives = self.d.shown(w)[0], {}
            if result.learns:
                (kind, found), = result.learns.items()
                if kind == "cards" and any(i not in self.cases for i, _ in found):
                    gives = {"gives_each": {"record": [self.card(shown, card) for _, card in found]}}
                else:
                    gives = {"gives": {"yes_no": lambda: found, "value": lambda: found, "card": lambda: self.card(shown, found), "stands": lambda: [{"id": made(found), "record": {}}] if found else [],
                                       "cards": lambda: [{"id": made(i), "record": self.card(shown, card)} for i, card in found]}[kind]()}
            given = [{**{k: v for k, v in self.request(n, r.path).items() if k != "holds"}, "expect": r.outcome, **({"as": self.mark(n)} if r.change == "created" else {})} for n, r in sent]
            holds = [h for n, r in [*sent, (name, result)] for h in self.request(n, r.path).get("holds", [])]
            out.append({"case": number, "name": name, "title": c["title"], "workflow": self.x.id("DBWF", w.op), "from": c.get("from", []), **self.request(name, result.path),
                        **({"holds": [h for i, h in enumerate(holds) if h not in holds[:i]]} if holds else {}), "given": given, "stops_at": result.stops, "expect": {
                            "outcome": result.outcome, "result_class": "refused" if result.refused else "accepted", "shows": {"message": result.shows} if result.shows else None,
                            "changes": changes, "announces": [f"{self.x.id('DBWF', w.op)}#EV/{snake(result.event)}"] if result.event else [], **gives,
                            **({"delivers": [r.outcome for r in after]} if after else {})}})
        return {"domain": self.d.name, "request_log": True, "run_cases": out}

    # ---------- cases that reach an outside system

    def elsewhere(self, name):
        """Whether a case needs an answer that the engine's runner cannot bring about: one from another domain, or a log that takes no entry. The component's
        check runs it, and the federation runs the first."""
        return self.cases[name][0].worked and "answers" in self.cases[name][1] or any(isinstance(v, dict) for v in self.cases[name][1].get("answers", {}).values())

    def wired(self, m):
        """What an outside system holds, in the platform's names. A yes or no becomes true or false."""
        return {self.x.wire(k): {"yes": True, "no": False}.get(v, v) for k, v in m.items()}

    def around(self, name, result):
        """What the stand-in for the outside system holds before a case, and after it. When nobody can tell whether the work was done, no case can either."""
        w, c = self.cases[name]
        held, leaves, x = self.held(name), c.get("leaves", {}), self.x.stand_in(w)
        before = {x["holds"]: [self.wired(m) for _, m in sorted((held.get(x["holds"]) or {}).items(), key=lambda i: int(i[0]))], **{k: v for k, v in held.items() if k == x["behaves_by"]}}
        marks = [{x["named_by"]: str(i), **{k: m.get(k, False) for k in x["marks"]}} for i, m in enumerate(before[x["holds"]], 1)]
        for i, change in leaves.items():
            if i != x["counts"]:
                marks[int(i) - 1] |= self.wired(change)
        unsure = any(f["answer"] == result.answer and f["so"] == UNSURE for _, f, _ in w.told)
        return {"given": before, **({} if unsure else {"after": {x["holds"]: marks, x["counts"]: int(leaves.get(x["counts"], "0"))}})}

    def outside_case(self, number, name, result):
        """A case as the engine runs it against a stand-in for the outside system."""
        w, c = self.cases[name]
        gives = {}
        if result.learns:
            (kind, found), = result.learns.items()
            outputs = self.x.carries(w)[2]["outputs"]
            many, more = (next((k for k, v in outputs.items() if v["holds"] == h), None) for h in ("list", "yes_no"))
            gives = {"gives": self.wired(found) if kind == "card" else {many: [self.wired(y) for _, y in found], more: result.more}}
        return {"case": number, "name": name, "title": c["title"], "workflow": self.x.id("DBWF", w.op), "from": c.get("from", []), **self.request(name, result.path), "given": None, "stops_at": result.stops,
                self.x.stand_in(w)["called"]: {"place": self.x.bound("outside", w.outside["who"])["place"], **self.around(name, result)},
                "expect": {"outcome": result.outcome, "result_class": result.kind, "shows": {"message": result.shows} if result.shows else None,
                           "announces": [f"{self.x.id('DBWF', w.op)}#EV/{snake(result.event)}"] if result.event else [], **gives}}

    def wire_result(self, w, card):
        """A card of what a workflow had computed, as the engine holds it."""
        return {snake(k): [int(n) for n in v] if isinstance(v, list) else int(v) if k in self.d.values(w) else v for k, v in card.items()}

    def worked_case(self, number, name, result):
        """A case as the engine runs it. What the page shows, the last step gives, and the log then holds one entry more or as many as before."""
        w, c = self.cases[name]
        sent = self.request(name, result.path)
        gives = {**self.wire_result(w, result.learns["card"]), **({NOTE: result.shows} if result.varies else {})} if result.learns else None
        return {"case": number, "name": name, "title": c["title"], "workflow": self.x.id("DBWF", w.op), "from": c.get("from", []), **sent, "request": {**{snake(e): "" for e in w.entries}, **sent["request"]}, "given": None, "stops_at": result.stops,
                "expect": {"outcome": result.outcome, "result_class": result.kind, "shows": {"message": result.shows} if result.shows and not result.varies else None,
                           "announces": [f"{self.x.id('DBWF', w.op)}#EV/{snake(result.event)}"] if result.event else [], **({"gives": gives} if gives else {}),
                           "keeps": f"one entry, appended to {w.outside['who']}" if result.event else "only a trail entry"}}

    def input_sets(self, w):
        """The cases of a workflow that reach its outside system, as the component's check runs them."""
        sets = []
        if w.worked:
            words = {a: s for s, a in self.x.bound("asks", w.name)["answers"].items()}
            for name, (v, c) in self.cases.items():
                if v is w and (r := self.check(name)[0]).takes is not None:
                    how = words[r.answer] if r.answer else None
                    sets.append({"name": c["title"], "inputs": self.wire_result(w, r.takes), **({"place": PLACES[how]} if how else {}), "expect": snake(r.answer or self.x.bound("asks", w.name)["answers"]["mutated"])})
            return {"component": self.x.id("DBCS", w.op), "input_sets": sets}
        for name, (v, c) in self.cases.items():
            if v is w and (result := self.check(name)[0]).takes is not None:
                held = self.around(name, result)
                sets.append({"name": c["title"], "inputs": result.takes, self.x.stand_in(w)["called"]: held.pop("given"), "expect": result.outcome, **held})
        return {"component": self.x.id("DBCS", w.op), "input_sets": sets}

    def played(self, names):
        """Each of some cases and its result, one after the other. One that a rule refuses may stand among them."""
        state, out = [], []
        for n in names:
            out.append((n, self.play(n, state)))
            self.follow(n, out[-1][1], state)
        return out

    def story(self, played, stakeholder):
        """Cases in a row as the steps that the engine takes. The stakeholder first gives each role that somebody acts in."""
        steps, held = [], set()
        for n, r in played:
            w, c = self.cases[n]
            if c["caller"] == TIME:
                steps.append({"time": f"+{max(seconds(f['time']) for _, f, _ in w.triggers if 'time' in f) + 1}"})
                continue
            x = self.request(n, r.path)
            if "holds" in x and (x["caller"], x["acting_as"]) not in held:
                held.add((x["caller"], x["acting_as"]))
                steps.append({"assign": x["acting_as"], "by": stakeholder, "principal": x["caller"]})
            steps.append({"caller": x["caller"], "operation": x["public_name"], "request": x["request"], "expect": r.outcome, **({"role": x["acting_as"]} if "acting_as" in x else {}),
                          **{k: x[k] for k in ("known_as", "path") if k in x}, **({"as": self.mark(n)} if r.change == "created" else {})})
        return steps

    def store_cases(self):
        """Every case as a story that leaves its store behind, and everything that the store must then hold. A field that should have gone shows here.
        Each record stands in the order in which the runs made it, and one that names another gives its place."""
        out = []
        for name in self.cases if self.d.records else ():  # a domain that keeps no record leaves nothing behind
            result, sent, _, state = self.check(name)
            steps = self.story([*sent, (name, result)], STAKEHOLDER)
            place = {r["id"]: sum(o["type"] == r["type"] for o in state[:i]) for i, r in enumerate(state)}
            value = lambda t, k, v: f"#{place[v]}" if bare(self.d.row(t, k)["is"]) in self.d.records else self.value(t, k, v)
            leaves = {snake(t): [{**{snake(k): value(t, k, v) for k, v in r["fields"].items()}, "stage": snake(r["stage"])} for r in state if r["type"] == t] for t in self.d.records}
            if self.cases[name][1]["caller"] != NOBODY:
                out.append({"name": name, "steps": steps, "leaves": leaves})
        return {"domain": self.d.name, "store_cases": out}

    def unnoticed(self):
        """The rules that no case meets: a grant or a trigger that starts no run, a check that refuses none, and a response that nobody gets."""
        for w in self.d.workflows.values():
            checked = [n for n, r in w.rules.items() if r["category"] != "Action" and "may learn" not in r]
            yield from (f"{w.name}: {n}" for n in checked if (w.op, n) not in self.used)
        yield from (n for n, r in self.d.shared.items() if {"has", "one of", "unique", "nobody may", "nobody may ask"} & r.keys() and "otherwise" in r and ("", n) not in self.used)
