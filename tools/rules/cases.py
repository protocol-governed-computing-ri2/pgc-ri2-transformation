"""Play each case of a change request on its rules, and write the run cases that RI-2's engine runs.

This player reads the rules and never the artifacts. So two readings of one rule meet in each case: what the player says must happen,
and what the engine does with the artifacts. The player also checks what the case itself claims, such as who refuses and what is kept.

A case names its caller, the situation it starts from, and what they give:

| Line | Holds |
|---|---|
| `caller` | A person of the cast, another domain, or `nobody` for somebody who proves nothing |
| `as` | The role they act in |
| `signed in with` | The address that they proved, when it is not the one the cast gives |
| `answer` | Which answer another domain gives, when several start the workflow |
| `start`, `after` | A situation of the parent, or the earlier cases that lead up to this one |
| `then` | The event of a run that succeeds |
| `refused by` | The heading of the rule that refuses, `no grant`, or `no such` and the record |
| `keeps`, `shows`, `learns` | Fields of the record afterwards, the words they see, and the answer or the card that they get |
"""
from catalog import FREE, GIVEN, Stop, answer, asked_of, bare, equals, snake, tests
from domain import listed

LINES = {"title", "caller", "as", "signed in with", "answer", "start", "after", "request", "then", "refused by", "keeps", "shows", "learns", "because", "from"}
NEED = {"title", "caller", "request", "because"}
NOBODY, NO_GRANT, NO_SUCH, NOTHING = "nobody", "no grant", "no such ", "nothing"


class Result:
    """How one run ends."""
    def __init__(self, outcome, refused=None, stops=None, shows=None):
        self.outcome, self.refused, self.stops, self.shows = outcome, refused, stops, shows
        self.change = self.record = self.learns = self.event = None


class Player:
    def __init__(self, writer, cast):
        self.x, self.d, self.used = writer, writer.d, set()
        self.cast = {" ".join(p[k] for k in ("first_name", "middle_name", "last_name") if p[k]): p for p in cast["people"]}
        self.starts = self.d.change.parent.cases
        self.cases = {f"{f.op}/{n}": (self.d.workflows[f.title], c) for f in self.d.change.children for n, c in f.cases.items()}
        for n, (_, c) in self.cases.items():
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
        """What the platform knows about a caller: the domain they are, or the address they proved."""
        who = c["caller"]
        if who == NOBODY:
            return None, ""
        if who in self.d.people and self.d.kind(who) == "member":
            return who, who
        if who not in self.cast:
            raise Stop(f'{name}: the cast has nobody called "{who}"')
        return None, c.get("signed in with", self.cast[who]["email_address"])

    def given(self, name, w, c, ids):
        """The value of each entry: what they give, or what it is when they leave it out."""
        if odd := c["request"].keys() - w.entries.keys():
            raise Stop(f"{name}: {w.name} takes no entry called {', '.join(sorted(odd))}")
        out = {}
        for e, x in w.entries.items():
            v = c["request"].get(e)
            if v and v.startswith("the ") and " of " in v and v.split(" of ", 1)[1] in self.cases:
                v = ids.get(v.split(" of ", 1)[1], v)
            if v is None and x["if left out"] == "we refuse":
                raise Stop(f"{name}: the platform itself refuses a request without the {e}. Give it as spaces")
            blank = v is None or isinstance(v, str) and not v.strip()
            out[e] = ("" if x["if left out"] in ("nothing", "we refuse") else x["if left out"]) if blank else v
        return out

    # ---------- one run

    def kept(self, record, field, value):
        """A value in the form in which the record keeps it."""
        kind = bare(self.d.row(record, field)["is"])
        return self.d.same[kind][1](value) if kind in self.d.same and isinstance(value, str) else value

    def play(self, name, state, ids):
        """One run of a case, on the records that are there. It changes them."""
        w, c = self.cases[name]
        d, x, row, dbwf = self.d, self.x, self.x.row, self.x.id("DBWF", w.op)
        member, address = self.caller(name, c)
        use = lambda heading, shared=False: self.used.add(("" if shared else w.op, heading))
        stranger = x.refusal(w)
        # may they start it
        if member:
            paths = [(n, f, r) for n, f, r in w.triggers if member in (f.get("member"), asked_of(f["service"])[1] if "service" in f else None)]
            if "answer" in c:
                paths = [p for p in paths if p[1].get("answer") == c["answer"]]
            if len(paths) != 1:
                raise Stop(f"{name}: {len(paths)} triggers fit {member}. Say which answer it gives")
            use(paths[0][0])
            grants, path = [], next(p for n, p, _, _ in x.paths(w) if n == paths[0][0])
        else:
            as_role = bare(c.get("as", ""))
            grants = [(n, f, r) for n, f, r in w.grants if address and (bare(f["who"]) == as_role if as_role else d.kind(f["who"]) == "person")]
            path = None
            if not grants:
                # the platform looks for a role first, then for what a caller proves
                proves = not address and any(d.kind(f["who"]) == "person" for _, f, _ in w.grants)
                return Result("refused", NO_GRANT, f"{dbwf}#GS/command/{'needs' if proves else 'role'}", stranger), path
        give, artifact = self.given(name, w, c, ids), x.workflow(w)[f"DBWF_{w.op.upper()}"]["declaration"]
        step = lambda: f"{dbwf}#GD/{artifact['GD'][0]['step']}"
        own = lambda has: next((g for g in grants if "signed in with" not in g[1] or has(g[1]["signed in with"]) == address), None)
        # whose record it is
        about = w.made or d.shown(w)[0]
        entry = w.naming(about) if about else None
        record = None
        if not w.saved and entry:
            by = w.entries[entry].get("by")
            same = lambda r: r["fields"].get(by) == self.kept(about, by, give[entry]) if by in d.records[about][0]["fields"] else r["id"] == give[entry]
            record = next((r for r in state if r["type"] == about and give[entry] and same(r)), None)
            whether = x.answers_whether(w)
            if not record and not whether:
                known = next((f["words"] for _, f, _ in w.says if f.get("no such") == about), None)
                if known:
                    return Result(x.done(w), None, None, known), path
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
        for category, n, _, r in x.checks[w.op]:
            if not self.holds(w, n, r, give):
                use(n, n in d.shared)
                return Result("refused", n, f"{x.id('DPCN', d.name)}#{row(w, category, n)}", r["otherwise"]), path
        if w.saved:
            record = {"type": about, "id": name, "stage": None, "fields": {}}
            for f, (kind, source) in d.fills(w).items():
                source = d.fills(w)[source][1] if kind == "field" else source
                record["fields"][f] = self.kept(about, f, give[source])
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
            n, shared, _ = d.taken(w)
            mine = {fields.get(f) for f in shared} - {None, ""}
            if any(mine & {r["fields"].get(f) for f in shared} for r in state if r["type"] == about and r is not record):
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
        self.see(w, done, state, record, give)
        if w.saved:
            record["stage"] = w.saved["stage"]
            state.append(record)
            done.change, done.record = "created", dict(record, fields=dict(record["fields"]))
        elif w.made and "what" in (w.erased or {}):
            state.remove(record)
            done.change, done.record = "removed", record
        elif w.made:
            was = {**record["fields"], "stage": record["stage"]}
            record["stage"] = d.after(w, record["stage"])
            record["fields"] = {f: v for f, v in fields.items() if f not in (w.erased or {}).get("fields", [])}
            now = {**record["fields"], "stage": record["stage"]}
            done.change, done.record = "updated", {"type": about, "id": record["id"], "stage": record["stage"], "fields": dict(record["fields"]), "changed": [k for k in now if now[k] != was.get(k)]}
        return done, path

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

    def see(self, w, done, state, record, give):
        """The card or the answer that they get."""
        d = self.d
        for _, f, _ in w.answers:
            if "value" in f:
                _, stages, field = answer(f["value"])
                done.learns = {"yes_no": bool(record and record["stage"] in stages)} if stages else {"value": record["fields"][field]}
        for _, f, _ in w.sees:
            of, fields = d.shown(w)
            card = lambda r: {k: r["stage"] if k == "stage" else r["fields"].get(k) for k in fields}
            if "of each" not in f:
                done.learns = {"card": card(record)}
                continue
            guard = f.get("stages") or [s for s in d.records[of][0]["stages"] if s not in f.get("any stage but", [])]
            narrow = lambda r: all(give[e] in ("", r["stage"] if e == "stage" else r["fields"].get(e)) for e in f.get("narrowed by", []))
            done.learns = {"cards": [(r["id"], card(r)) for r in state if r["type"] == of and r["stage"] in guard and narrow(r)][:int(d.limits[of])]}

    # ---------- a case, and what it claims

    def check(self, name):
        """The result of a case on the rules, after its earlier cases. It stops when the case claims something else."""
        state, ids, sent = [], {n: n for n in self.cases}, []
        for earlier in self.before(name):
            result, path = self.play(earlier, state, ids)
            if result.refused:
                raise Stop(f"{name}: it starts after {earlier}, and {result.refused} refuses that one")
            sent.append((earlier, result, path))
        _, c = self.cases[name]
        result, path = self.play(name, state, ids)
        want, got = c.get("then"), result.event or (result.refused is None and result.outcome)
        if "refused by" in c and result.refused != c["refused by"] or want and (result.refused or want != got):
            raise Stop(f"{name}: the case says {want or 'refused by ' + c['refused by']}, and the rules say {'refused by ' + result.refused if result.refused else got}")
        if "shows" in c and c["shows"] != result.shows:
            raise Stop(f'{name}: the case shows "{c["shows"]}", and the rules show "{result.shows}"')
        self.keeps(name, c, result)
        self.learns(name, c, result)
        return result, path, sent

    def keeps(self, name, c, result):
        if "keeps" not in c:
            if result.change and not result.refused:
                raise Stop(f"{name}: it changes a record, and the case does not say what we keep")
            return
        if (c["keeps"] == NOTHING) != (result.change == "removed"):
            raise Stop(f"{name}: the case and the rules disagree on whether we keep the record")
        if c["keeps"] == NOTHING:
            return
        if not result.record:
            raise Stop(f"{name}: the case keeps something, and the rules change nothing")
        now = {**result.record["fields"], "stage": result.record["stage"]}
        for k, v in c["keeps"].items():
            if (now.get(k) or NOTHING) != v:
                raise Stop(f'{name}: the case keeps "{v}" as the {k}, and the rules keep "{now.get(k) or NOTHING}"')

    def learns(self, name, c, result):
        w = self.cases[name][0]
        if (result.learns is None) != ("learns" not in c):
            raise Stop(f"{name}: the case {'does not say' if result.learns else 'says'} what they learn, and the rules {'show it' if result.learns else 'show nothing'}")
        if not result.learns:
            return
        (kind, found), = result.learns.items()
        said = {"yes_no": lambda: "yes" if found else "no", "value": lambda: found, "card": lambda: {k: v for k, v in found.items() if v},
                "cards": lambda: [f"the {self.d.shown(w)[0]} of {n}" for n, _ in found]}[kind]()
        if c["learns"] != said:
            raise Stop(f"{name}: the case says that they learn {c['learns']}, and the rules say {said}")

    # ---------- the run cases

    def value(self, record, field, v):
        kind = bare(self.d.row(record, field)["is"]) if field != "stage" else "stage"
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
                made = v.split(" of ", 1)[1] if v.startswith("the ") and " of " in v else None
                out["request"][holds] = "@" + self.mark(made) if made in self.cases else v == "yes" if shape["holds"] == "yes_no" else snake(v) if e == "stage" and shape["holds"] == "text" else v
        if path:
            out["path"] = path
        if "as" in c:
            out |= {"acting_as": bare(c["as"]), "holds": [{"principal": address, "role": bare(c["as"])}]}
        return out

    @staticmethod
    def mark(name):
        return name.replace("/", "_").replace(".", "_")

    def run_cases(self):
        """Every case, as RI-2's engine runs it."""
        out = []
        for number, name in enumerate(self.cases, 1):
            w, c = self.cases[name]
            result, path, sent = self.check(name)
            made, of = lambda i: "@" + self.mark(i), result.record and result.record["type"]
            change = {}
            if result.change == "created":
                change = {"type": snake(of), "change": "created", "record": {**self.card(of, result.record["fields"]), "stage": snake(result.record["stage"])}}
            elif result.change == "updated":
                now = {**result.record["fields"], "stage": result.record["stage"]}
                change = {"type": snake(of), "change": "updated", "id": made(result.record["id"]), "record": self.card(of, {k: now[k] for k in result.record["changed"]})}
            elif result.change:
                change = {"type": snake(of), "change": "removed", "id": made(result.record["id"])}
            shown, gives = self.d.shown(w)[0], None
            if result.learns:
                (kind, found), = result.learns.items()
                gives = {"yes_no": lambda: found, "value": lambda: found, "card": lambda: self.card(shown, found),
                         "cards": lambda: [{"id": made(i), "record": self.card(shown, card)} for i, card in found]}[kind]()
            given = [{**{k: v for k, v in self.request(n, p).items() if k != "holds"}, "expect": r.outcome, **({"as": self.mark(n)} if r.change == "created" else {})} for n, r, p in sent]
            holds = [h for n, _, p in [*sent, (name, None, path)] for h in self.request(n, p).get("holds", [])]
            out.append({"case": number, "name": name, "title": c["title"], "workflow": self.x.id("DBWF", w.op), "from": c.get("from", []), **self.request(name, path),
                        **({"holds": [h for i, h in enumerate(holds) if h not in holds[:i]]} if holds else {}), "given": given, "stops_at": result.stops, "expect": {
                            "outcome": result.outcome, "result_class": "refused" if result.refused else "accepted", "shows": {"message": result.shows} if result.shows else None,
                            "changes": [change] if change else [], "announces": [f"{self.x.id('DBWF', w.op)}#EV/{snake(result.event)}"] if result.event else [], **({"gives": gives} if gives is not None else {})}})
        return {"domain": self.d.name, "request_log": True, "run_cases": out}

    def unnoticed(self):
        """The rules that no case meets: a grant or a trigger that starts no run, a check that refuses none, and a response that nobody gets."""
        for w in self.d.workflows.values():
            checked = [n for n, r in w.rules.items() if r["category"] != "Action" and "may learn" not in r]
            yield from (f"{w.name}: {n}" for n in checked if (w.op, n) not in self.used)
        yield from (n for n, r in self.d.shared.items() if ("has" in r or "one of" in r or "unique" in r) and "otherwise" in r and ("", n) not in self.used)
