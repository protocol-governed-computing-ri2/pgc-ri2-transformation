"""Write a domain's rules as RI-2's artifacts.

Each pattern has one place here. This file holds RI-2's form and no business word: the names come from the rules, and what carries
out a rule comes from the bindings. It stops at a rule that it cannot write yet.

A rule's address names whatever the rule becomes. A workflow lists the rules of its child. A row of the domain's constitution
takes the address in small letters, such as register_contact_rdef_email_address.
"""
import hashlib
import json
import re

from catalog import FREE, GIVEN, KINDS, MEANWHILE, PROOFS, SIGNED_IN, THEIRS, THEMSELVES_TOO, Stop, address, an, answer, THE_WORDS, asked_of, bare, equals, one_line, rules, say, seconds, snake, tests
from domain import listed
from outside import Outside
from worked import Worked

READ, CREATE, UPDATE, DELETE = (f"platform::PBSW_{v}_RECORD" for v in ("READ", "CREATE", "UPDATE", "DELETE"))
CHECK, COMMAND, REFUSED, DOMAINS = "platform::PBCS_CONDITION_EVALUATOR", "command", "refused", "platform::PPAU_DOMAINS"
SUBJECTS = """domain_profile domain_constitution actor atomic_workflow transform side_effect domain_realization_binding domain_identification domain_evidence_obligation
  service_contract subdomain record_type relation_type""".split()
ACCEPTS = "stakeholder"  # the role that accepts for each domain's authority, declared there
end = lambda outcome: {"end": outcome}
unique = lambda items: list(dict.fromkeys(items))


def routes(by):
    """The routes of a step: outcomes that lead to one place stand together."""
    places = {}
    for outcome, to in by.items():
        places.setdefault(json.dumps(to), []).append(outcome)
    return [{"outcome": o[0] if len(o) == 1 else o, "next": json.loads(to)} for to, o in places.items()]


def literal(words):
    """Exact words as the condition language reads them."""
    return f"'{words}'" if "'" not in words and "\\" not in words else json.dumps(words, ensure_ascii=False)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


class Writer(Outside, Worked):
    routes = staticmethod(routes)

    def __init__(self, domain, bindings, platform):
        self.platform, self.doors = platform, platform["doors"]
        self.d, self.b, self.ns, self.flows = domain, bindings, domain.name, list(domain.workflows.values())
        if odd := sorted(domain.workflows.keys() ^ bindings["workflows"].keys()):
            raise Stop(f"the bindings and the change request list different workflows: {', '.join(odd)}")
        self.owner = bindings["owner's address"]
        self.part_of = {r: p for p, (x, _) in domain.subdomains.items() for r in x["keeps"]}
        self.checks = {w.op: list(self.tests_of(w)) for w in self.flows}
        self.rows, self.numbers = {}, {}
        self.law = self.constitution()

    # ---------- names

    def bound(self, part, name):
        """What the bindings say about a name that the rules use."""
        if name not in self.b.get(part, {}):
            raise Stop(f'the bindings say nothing about "{name}" under {part}')
        return self.b[part][name]

    def takes(self, request):
        """The name under which another domain's request carries each field, when it is not our own."""
        return self.b.get("services", {}).get(request, {}).get("takes", {})

    def proof(self, who):
        """How the platform checks who somebody is, and how long that lasts. The platform's boundary says what each way proves."""
        f, _ = self.d.people[who]
        if member := re.fullmatch(SIGNED_IN, f["by"]):
            way, more = {"method": "sign_in_through_member"}, {"signs_in_through": f"{member[1]}::DBSC_{snake(self.bound('signs in through', member[1])).upper()}"}
        else:
            way, more = {"method": "verified_credential", "credential": PROOFS[f["by"]]}, {}
        known = [x for x in self.platform["identifies_by"] if {k: v for k, v in x.items() if k != "proves"} == way]
        if len(known) != 1:
            raise Stop(f"{who}: the platform's boundary knows nobody by {f['by']}")
        return {**way, **more, "proves": known[0]["proves"], "lasts": f["lasts"]}

    def id(self, code, name):
        return f"{self.ns}::{code}_{snake(name).upper()}"

    def artifact(self, code, kind, name, declaration, from_rules, governance=None):
        about = {"authority": self.id("DPAU", self.ns), "governed_by": [self.id("DPNP", self.ns)], "proposed_by": self.platform["proposer"], "accepted_by": [ACCEPTS]}
        came = [{"rule": address(r["category"], n) if "category" in r else n, "digest": digest(r)} for n, r in from_rules]
        return {f"{code}_{snake(name).upper()}": {"envelope": {"identity": self.id(code, name), "kind": kind, "governance": {**about, **(governance or {})}},
                                                  "declaration": {**declaration, "provenance": {"rules": self.id("RULES", self.ns), "from": came}}}}

    def artifacts(self):
        out = {}
        for w in self.flows:
            out |= self.workflow(w)
        return out | self.parties() | self.records() | self.law | self.profile()

    # ---------- where a run ends

    def done(self, w):
        return snake(w.event)

    def wrong_stage(self, w, guard):
        """The outcome of a guard on a record's stage."""
        n, stages, r = guard
        f = r["must be at"]
        if self.member_alone(w):
            return f"refused_{snake(r['otherwise'])}"
        return f"refused_{snake(f['record'])}_" + ("not_" + "_or_".join(snake(s) for s in stages) if "stages" in f else "_or_".join(snake(s) for s in f["any stage but"]))

    @staticmethod
    def unknown(record):
        """The outcome of a guard that a record must exist."""
        return f"refused_{snake(record)}_unknown"

    def not_free(self, w):
        """The outcome when another record holds the value, and its words: those of the workflow's own guard, or of the shared constraint."""
        name, fields, r = self.d.taken(w)
        own = next((x for _, f, x in w.values if f["value"] == FREE), r)
        if "otherwise" not in own:
            raise Stop(f"{name}: no line says what they see when another {w.made} holds the same {fields[0]}")
        if self.member_alone(w):
            return f"refused_{snake(own['otherwise'])}", own["otherwise"]
        return f"refused_{snake(next(x for x in fields if x in self.d.fills(w)))}_not_free", own["otherwise"]

    @staticmethod
    def member_alone(w):
        """Whether only another domain asks for a workflow. It reads outcomes and no words, so there the exact words of a refusal are its outcome."""
        return bool(w.members and not w.grants)

    def refusal(self, w):
        """What people read when no grant lets them start the workflow."""
        words = unique(r["otherwise"] for _, _, r in w.grants if "otherwise" in r)
        if len(words) > 1 or words and any("otherwise" not in r for _, _, r in w.grants):
            raise Stop(f"{w.name}: its grants refuse with different words, and a stranger reads one sentence")
        return words[0] if words else self.d.stranger[2]["otherwise"]

    # ---------- the parts of a workflow

    def answers_whether(self, w):
        """The name, the record, the stages and the field of an answer that looks for a record, or nothing. It says yes or no, or gives the word that
        stands for the record. The last part tells whether it says yes or no."""
        for n, f, _ in w.answers:
            if "value" in f and answer(f["value"])[1]:
                record, stages, word = answer(f["value"])
                by = w.entries[w.naming(record)].get("by")
                if not by or not word and " · " not in n:
                    raise Stop(f"{w.name}: {n}: its heading must name the answer, such as They see · registered, and a field must find the {record}")
                return snake(word or n.split(" · ")[1]), record, stages, by, not word
        return None

    def inputs(self, w):
        """Each entry: its name for the platform, its shape, and what it means. A yes or no about a record takes the value that finds the record."""
        whether = self.answers_whether(w)
        for e, x in w.entries.items():
            kind, out, name = bare(x["is"]), {}, e
            by = x.get("by")
            if whether and kind == whether[1]:
                out, name = {"holds": "text"}, by
            elif kind in self.d.records:
                out = {**({"by": snake(by)} if by and by not in self.d.stand_ins else {}), "holds": "reference", "of": self.id("DPRT", kind)}
            else:
                out = {"holds": "yes_no" if kind == "yes or no" else "text"}
            out["required"] = x["if left out"] == "we refuse"
            if not out["required"]:
                given = x["if left out"]
                out["when_empty"] = {"yes": True, "no": False}.get(given, given) if out["holds"] == "yes_no" else "" if given == "nothing" else given
            if kind in self.d.words:
                n, _, r = self.d.words[kind]
                out["word"] = self.row(n, r)
            yield e, snake(name), out, x.get("means") or (f"the {kind}'s {by}" if by else f"the {e}")
        if THE_WORDS in (w.outside or {}).get("fields", []):
            yield from ((x, x, {"holds": "text", "required": True}, f"the {x} of what we send") for x in ("subject", "text"))

    def tests_of(self, w):
        """The tests of what somebody gives, in the order in which they refuse: what is missing first, then what is not valid. Each is a guard of the
        workflow's own, with its check, or the test of a shared word, with the entries that take it."""
        for n, f, r in w.values:
            if f["value"] == GIVEN:
                yield n, r, " && ".join(f"{snake(e)} != ''" for e in listed(f["entry"])), None
        for word, (n, f, r) in self.d.words.items():
            if entries := [snake(e) for e, x in w.entries.items() if bare(x["is"]) == word]:
                if "otherwise" not in r:
                    raise Stop(f"{n}: no line says what they see when it is another one")
                yield n, r, None, entries
        for n, f, r in w.values:
            if f["value"] not in (GIVEN, FREE):
                yield n, r, " && ".join(f"{snake(e)} == {literal(f['value'])}" for e in listed(f["entry"])), None

    def refuses(self, w, heading):
        """The address of the test that refuses: the workflow's own guard, or the row that the workflows share."""
        if heading in self.d.shared:
            return f"{self.id('DPCN', self.ns)}#{self.row(heading, self.d.shared[heading])}"
        return f"{self.id('DBWF', w.op)}#GD/check_{w.op}/{self.guard(w, heading)}"

    def guard(self, w, heading):
        """The name of a guard of the workflow's own: that of its rule."""
        return self.letters(w.name, heading, address("Guard", heading).split("/", 1)[1])

    def check(self, w):
        """The guard of the step that tests what somebody gives."""
        law, tests = self.id("DPCN", self.ns), []
        for n, r, check, entries in self.checks[w.op]:
            tests.append({"guard": self.row(n, r), "constitution": law, "entries": entries} if entries else {"guard": self.guard(w, n), "check": check, "says": r["otherwise"]})
        return [{"step": f"check_{w.op}", "tests": tests}] if tests else []

    @staticmethod
    def test(f):
        """The condition over a value that makes it one of the values of a word, or gives it the word's tests."""
        if "values" in f:
            return " || ".join(f"value == {literal(v)}" for v in f["values"])
        return " && ".join(tests(t)[0].format(x="value") for t in f["tests"])

    def alternatives(self, w):
        """What a step on a record tests, when somebody reaches only a record that is theirs."""
        if not any("signed in with" in f for _, f, _ in w.grants) or any(source == "caller" for source, _ in self.d.fills(w).values()):
            return []
        if any("as" in f for _, f, _ in w.grants):
            raise Stop(f"{w.name}: this generator cannot write two ways of telling whose record it is yet")
        return [{"field": snake(f["signed in with"]), "equals": "caller"} if "signed in with" in f else {"caller_is": bare(f["who"])} for _, f, _ in w.grants]

    def paths(self, w):
        """Each way a workflow starts by itself: its rule, its name, its trigger and its grant."""
        subject = w.made or self.d.shown(w)[0]
        key, waits = snake(w.naming(subject)) if subject and w.naming(subject) else None, self.d.waits(w)
        for n, f, r in w.triggers:
            grant = {"reason": r["because"]}
            if "event" in f:
                at = self.d.events[f["event"]]
                fills = []
                for e, x in w.entries.items():
                    if bare(x["is"]) == at.made and at.made in at.announced.get("fields", []):
                        fills.append({"input": snake(e), "carried": snake(at.made)})
                    elif e in at.announced.get("fields", []) and e != at.made:
                        fills.append({"input": snake(e), "carried": snake(at.made), "field": snake(e)})
                    elif x["if left out"] == "we refuse":
                        raise Stop(f'{w.name}: {n}: "{f["event"]}" gives no {e}, and the workflow needs one')
                when = {"when": {"carried": snake(at.made), "in": [snake(s) for s in self.d.guard(w, at.made)[1]], "otherwise": [
                    {"in": [snake(s)], "answer": "later_path" if later else "no_longer_matters", "reason": f'"{later[0]}" starts it later' if later else self.d.guard(w, at.made)[2]["otherwise"]}
                    for s, later in waits[n].items()]}} if n in waits else {}
                yield n, f"event_{snake(f['event'])}", {"event": {"event": f"{self.id('DBWF', at.op)}#EV/{snake(f['event'])}", "inputs": fills, **when}}, grant
            elif "member" in f:
                if "answer within" not in f:
                    raise Stop(f"{w.name}: {n}: it does not say by when {f['member']} gets an answer")
                if f["the asker"] not in MEANWHILE:
                    raise Stop(f"{w.name}: {n}: while we answer, the asker {' or '.join(MEANWHILE)}, and not: {f['the asker']}")
                wire = self.takes(f["request"])
                fills = [{"input": name, "field": snake(wire.get(x, x))} for x in f.get("fields", []) for e, name, _, _ in self.inputs(w) if x == e or e in w.entries and x == w.entries[e].get("by")]
                if THE_WORDS in (w.outside or {}).get("fields", []):
                    fills += [{"input": x, "value": self.d.letters[f["request"]][x]} for x in ("subject", "text")]
                yield n, f"request_{snake(f['request'])}", {"service": {"contract": self.id("DBSC", f["request"]), "inputs": fills}}, {"from": self.id("DBAC", f["member"]), **grant}
            elif "service" in f:
                service, member = asked_of(f["service"])
                asked = self.d.asked_about(f["service"])
                _, stages, guard = self.d.guard(w, asked)
                late = self.d.late(f["service"])(f["answer"])
                twins = [x for _, x, _ in w.replies if snake(asked_of(x["service"])[0]) == snake(service) and x["answer"] == f["answer"]]
                road = f"{member}_{snake(service)}" if len(twins) > 1 else snake(service)
                when = {"in": [snake(s) for s in stages], **({"otherwise": [{"in": [snake(s) for s in late], "answer": "no_longer_matters", "reason": guard["otherwise"]}]} if late else {})}
                yield n, f"reply_{road}_{snake(f['answer'])}", {"reply": {"contract": f"{member}::DBSC_{snake(service).upper()}", "outcome": snake(f["answer"]),
                                                                          "inputs": [{"input": snake(w.naming(asked)), "from": "about"}], "when": when}}, grant
            else:
                yield n, f"deadline_{snake(f['record'])}_{snake(f['stage'])}", {"deadline": {
                    "record": self.id("DPRT", f["record"]), "state": snake(f["stage"]), "after": seconds(f["time"]), "inputs": [{"input": key, "from": "record"}]}}, grant

    # ---------- a workflow

    def workflow(self, w):
        if w.outside:
            return self.worked_workflow(w) if w.worked else self.outside_workflow(w)
        d, done, made, (record, shown) = self.d, self.done(w), w.made, self.d.shown(w)
        if any("stages" in f for _, f, _ in w.exists) or any("when" in f for _, f, _ in w.says + w.answers) or len(w.adds) > 1:
            raise Stop(f"{w.name}: this generator cannot write a record that must exist at a stage, a second condition or a response under a condition yet")
        about, whose, whether = made or record, self.alternatives(w), self.answers_whether(w)
        dprt, step_on = (lambda r: self.id("DPRT", r)), (lambda r: {"record_type": dprt(r)})
        steps, reads, affects, guards, intent, returns, ends, more = [], [], [], self.check(w), {}, None, {}, []
        guard = d.guard(w, about) if about else None
        nobody = done if any("no such" in f for _, f, _ in w.says) else REFUSED  # where a run ends that names a record nobody keeps
        if nobody == REFUSED and about and (there := d.known(w, about)):
            nobody = self.unknown(about)
            ends[nobody] = there[1]["otherwise"]
        if guard and w.asks:
            wrong = self.wrong_stage(w, guard)
            ends[wrong] = "" if not w.grants else guard[2]["otherwise"]
        else:
            wrong = nobody
        from_record = {x: name for x, (source, name) in d.fills(w).items() if source == "field" and not w.saved}
        taken = REFUSED
        if d.taken(w):
            taken, words = self.not_free(w)
            ends[taken] = words

        def step(name, body, on, tested=False):
            steps.append({"step": name, **body, "on": on})
            if tested and whose:
                guards.append({"step": name, "any_of": whose})

        existing = about and not w.saved and not whether and not (w.sees and "of each" in w.sees[0][1])
        if existing and made and (from_record or any("field" in x for x in whose) and self.checks[w.op]):  # whose record it is comes before everything else about it
            step(f"read_{snake(about)}", {"state": READ, **step_on(about), "visible": [snake(x) for x in from_record.values()]},
                 {"found": None, "listed": end(REFUSED), "not_found": end(nobody), "refused": end(REFUSED)}, tested=True)
        if self.checks[w.op]:
            step(f"check_{w.op}", {"check": CHECK}, {"passed": None, "refused": end(REFUSED)})
        for n, f, r in w.stages:  # a record that this workflow only looks at
            if f["record"] != about:
                other = d.guard(w, f["record"])
                ends[self.wrong_stage(w, other)] = r["otherwise"]
                reads.append(dprt(f["record"]))
                step(f"read_{snake(f['record'])}", {"state": READ, **step_on(f["record"]), "visible": [], "states": [snake(s) for s in other[1]]},
                     {"found": None, "listed": end(REFUSED), "not_found": end(self.wrong_stage(w, other)), "refused": end(REFUSED)})
        for n, f, r in w.exists:
            if f["record"] != about:
                if d.guard(w, f["record"]):
                    raise Stop(f"{w.name}: {n}: the guard on the stage of the {f['record']} says already that there must be one")
                ends[self.unknown(f["record"])] = r["otherwise"]
                reads.append(dprt(f["record"]))
                step(f"read_{snake(f['record'])}", {"state": READ, **step_on(f["record"]), "visible": []},
                     {"found": None, "listed": end(REFUSED), "not_found": end(self.unknown(f["record"])), "refused": end(REFUSED)})
        if w.saved:
            given = lambda name: d.fills(w)[name][1] if d.fills(w).get(name, ("entry",))[0] == "field" else name
            source = {x: name if kind == "entry" else given(name) for x, (kind, name) in d.fills(w).items() if kind != "caller"}
            affects.append({"target": dprt(made), "change": "created", "to": snake(w.saved["stage"])})
            step(f"create_{snake(made)}", {"state": CREATE, **step_on(made), **({"inputs": [{"input": snake(x), "from": "request", "field": snake(e)} for x, e in source.items()]} if source else {})},
                 {"created": end(done), "duplicate": end(taken), "refused": end(REFUSED)}, tested=True)
            returns = {"output": "id", "to": "the id"}
        elif made:
            gone, stages = (w.erased or {}).get("what"), d.before(w)
            rows, to = d.records[made][0]["fields"], d.after(w, stages[0])
            erased = [k for k, x in rows.items() if x["always there"] != "yes"] if gone else (w.erased or {}).get("fields", [])
            intent["key"] = snake(w.moves["of"] if w.many else w.naming(made))
            affects.append({"target": dprt(made), "change": (w.moves or {}).get("stage") or w.becomes["field"], "from": snake(stages[0]) if len(stages) == 1 else [snake(s) for s in stages],
                            "to": snake(to), **({"erases": [snake(x) for x in erased]} if erased else {}), **({"every": intent["key"]} if w.many else {})})
            if gone:
                step(f"delete_{snake(made)}", {"state": DELETE, **step_on(made)}, {"deleted": end(done), "not_found": end(nobody), "out_of_state": end(wrong), "conflict": end(REFUSED),
                                                                                  "refused": end(REFUSED)}, tested=True)
            else:
                values = [{"input": snake(x), "from": f"read_{snake(made)}" if x in from_record else "request", "field": snake(name)} for x, (_, name) in d.fills(w).items()]
                step(f"update_{snake(made)}", {"state": UPDATE, **step_on(made), **({"inputs": values} if values else {}), **({"erases": [snake(x) for x in erased]} if erased else {})},
                     {"updated": end(done), "not_found": end(nobody), "out_of_state": end(wrong), "duplicate": end(taken), "conflict": end(REFUSED), "refused": end(REFUSED)}, tested=True)
        if record:
            if made:
                raise Stop(f"{w.name}: this generator cannot write a workflow that changes one record and shows another yet")
            reads.append(dprt(record))
            step(f"read_{snake(record)}", *self.look(w, record, shown, whether, guard, wrong if guard else nobody), tested=existing)
            if whether and not whether[4]:
                more = [{"output": "records", "to": "the records"}]
            returns = {"output": whether[0], "to": f"the {whether[0]}"} if whether else {"output": "records", "to": "the records"} if not existing else \
                {"output": "record", "to": "the record"} if w.sees else {"output": snake(shown[0]), "to": f"the {shown[0]}"}
        if not steps:
            raise Stop(f"{w.name}: this generator cannot write a workflow that neither changes nor shows a record yet")
        for s, after in zip(steps, [*steps[1:], None]):
            s["on"] = routes({o: to or after["step"] for o, to in s["on"].items()})
        start, grant = self.starts(w)
        about_event, asked = self.event(w)
        body = {"subdomain": self.id("DPSD", self.part_of[about]), "intent": {"operation": w.op, "inputs": {name: shape for _, name, shape, _ in self.inputs(w)}, **intent,
                                                                              **({"reads": unique(reads)} if reads else {}), **({"affects": affects} if affects else {})},
                "operation_identity": self.b["workflows"][w.name], "refuses_with": self.refusal(w), **({"returns": [*more, returns]} if returns else {}), "TI": start, "GS": grant, "ST": steps,
                **({"GD": guards} if guards else {}), "TE": self.outcomes(w, ends, not w.many and any(r["next"] == end(REFUSED) and "not_found" in listed(r["outcome"]) for s in steps for r in s["on"])),
                "EV": about_event, **({"RQ": asked} if asked else {})}
        return self.artifact("DBWF", "atomic_workflow", w.op, body, w.rules.items()) | self.contracts(w, body)

    def look(self, w, record, shown, whether, guard, missing):
        """The step that reads what somebody sees, and where each of its outcomes leads."""
        d, done, body = self.d, self.done(w), {"state": READ, "record_type": self.id("DPRT", record)}
        found = {"found": end(done), "listed": end(done), "not_found": end(done), "refused": end(REFUSED)}
        fields = [snake(x) for x in shown if x != d.records[record][0]["under"]]
        if whether:
            name, _, stages, by, yes_no = whether
            return {**body, "inputs": [{"input": snake(by), "from": "request", "field": snake(by)}], "visible": [], "at_most": 1, **({"answers": name} if yes_no else {}), "states": [snake(s) for s in stages],
                    "when_none": "lists_nothing"}, found
        if w.sees and "of each" in w.sees[0][1]:
            f, every = w.sees[0][1], d.records[record][0]["stages"]
            if "order" not in f:
                raise Stop(f"{w.name}: the platform lists the oldest first, and no line says so")
            given, stages = f.get("narrowed by", []), f.get("stages") or [s for s in every if s not in f.get("any stage but", [])]
            return {**body, **({"inputs": [{"input": snake(e), "from": "request", "field": snake(e)} for e in given]} if given else {}), "visible": fields, "at_most": int(d.limits[record]),
                    "states": [snake(s) for s in stages], "when_none": "lists_every_record"}, found
        if guard and w.grants:
            raise Stop(f"{w.name}: this generator cannot write a view of a record at some stages alone yet")
        return {**body, "visible": fields, **({"states": [snake(s) for s in guard[1]]} if guard else {})}, {**found, "not_found": end(missing)}

    def starts(self, w):
        """The start paths of a workflow, and the grant of each."""
        start, grant = [], []
        if w.grants:
            parties, proofs = [bare(f["who"]) for _, f, _ in w.grants], [self.proof(bare(f["who"])) for _, f, _ in w.grants]
            own = next((f for _, f, _ in w.grants if "as" in f), None)
            account = {}
            if own:
                field = self.d.naming_person(own["as"], bare(own["who"]))[0]
                if (at := {self.d.after(x, None) for x in self.flows if x.made == own["as"] and (field in self.d.fills(x) if x.saved else field not in (x.erased or {}).get("fields", []))}) != {own["at"]}:
                    raise Stop(f'{w.name}: the platform finds {own["who"]} as {own["as"]} at {" or ".join(sorted(at))}, and never looks whether it is at {own["at"]}')
                account = {"account": {"record_type": self.id("DPRT", own["as"]), "field": snake(field), "if_none": "refuse"}}
            elif new := next((x for x, (source, _) in self.d.fills(w).items() if source == "caller"), None):
                account = {"account": {"record_type": self.id("DPRT", w.made), "field": snake(new), "if_none": "admit"}}
            start.append({"path": COMMAND, "command": {"normalization": [{"input": name, "from": means} for _, name, _, means in self.inputs(w)]}})
            grant.append({"path": COMMAND, "actors": [self.id("DBAC", p) for p in unique(parties)], "needs": sorted({x for p in proofs for x in p["proves"]}), **account,
                          "reason": "; ".join(unique(r["because"] for _, _, r in w.grants))})
        for _, name, trigger, given in self.paths(w):
            start.append({"path": name, **trigger})
            grant.append({"path": name, **given})
        return start, grant

    def outcomes(self, w, ends, missing):
        """The outcomes of a workflow with their words. Whoever names a record that nobody keeps reads what a stranger reads."""
        for n, f, _ in w.answers:
            if "words" in f and snake(f["words"]) != self.done(w):
                raise Stop(f'{w.name}: {n}: the platform answers with the name of the event, "{w.event}"')
        words = unique(f["words"] for _, f, _ in w.says)
        if len(words) > 1:
            raise Stop(f"{w.name}: this generator cannot write a second answer yet")
        first = {"outcome": self.done(w), "result_class": "accepted", **({"says": words[0]} if words else {})}
        for _, f, _ in w.adds:
            entry, value = equals(f["when"])
            first["adds"] = {"when": f"{snake(entry)} == " + ({"yes": "true", "no": "false"}[value] if bare(w.entries[entry]["is"]) == "yes or no" else literal(value)), "words": f["words"]}
        last = {"outcome": REFUSED, "result_class": "refused", **({"says": self.refusal(w)} if w.grants and missing else {})}
        return [first, *({"outcome": o, "result_class": "refused", **({"says": t} if t else {})} for o, t in ends.items()), last]

    def event(self, w):
        """What a workflow announces, and what it asks of another domain."""
        made, told = w.made, w.announced.get("fields", [])
        inside = [x for x in told if x != made]
        if inside and made not in told or any(x not in self.d.records[made][0]["fields"] for x in inside) or w.many and told:
            raise Stop(f"{w.name}: an announcement carries the record that the action changes, and fields of that record beside it")
        carries = {snake(made): {"holds": "reference", "of": self.id("DPRT", made), "required": True, **({"with": [snake(x) for x in inside]} if inside else {})}} if told else {}
        parts = {k: v for k, v in w.action.items() if k in ("category", "saved", "moves", "becomes", "erased")}
        told = {"event": self.done(w), "meaning": one_line(say(w.name, parts)) if len(parts) > 1 else w.why, **({"subject": snake(made)} if told else {}), "carries": carries}
        if not w.asked:
            return told, []
        service, member = asked_of(w.asked["service"])
        return told, [{"request": snake(service), "contract": f"{member}::DBSC_{snake(service).upper()}", "on": self.done(w), "about": snake(made),
                       "takes": [{"field": snake(x), "from": "reference" if self.d.stand_ins[x] == made else snake(self.d.pointing(made, self.d.stand_ins[x]))} for x in w.asked["fields"]]}]

    def contracts(self, w, body):
        """The service contract of each request that a workflow serves."""
        out, gives = {}, {}
        for n, f, _ in w.answers:
            if "value" in f:
                gives = {body["returns"][-1]["output"]: {"holds": "yes_no" if (self.answers_whether(w) or [False])[-1] else "text", "required": True}}
        for n, f, r in w.members:
            out |= self.artifact("DBSC", "service_contract", f["request"], {
                "service": snake(f["request"]), "delivery": MEANWHILE[f["the asker"]], "reply_within": seconds(f["answer within"]),
                "takes": {snake(self.takes(f["request"]).get(x, x)): {"holds": "text", "required": True} for x in f.get("fields", [])},
                "replies": [{"outcome": o["outcome"], "gives": gives if o["result_class"] == "accepted" else {}} for o in body["TE"]]}, [(n, r)])
        return out

    # ---------- who acts, and what we keep

    def parties(self):
        out = {}
        for who, (f, r) in self.d.people.items():
            heading, trust, why = self.d.trusts[who]
            known = next((n, x) for n, x in self.d.shared.items() if x is r)
            out |= self.artifact("DBAC", "actor", who, {"actor": snake(who), "declared_as": who, "kind": KINDS[f["as"]]}, [known])
            out |= self.artifact("DEID", "domain_identification", who, {"identifies": self.id("DBAC", who), **self.proof(who), "trusts": {
                "covers": trust["what"], "looked_at": why["because"], "look_again": f"when {trust['moment']}"}}, [known, (heading, why)])
        return out

    def records(self):
        d, out = self.d, {}
        waits = {(w.made, f["signed in with"]) for w in self.flows for _, f, _ in w.grants if "signed in with" in f and w.made and "names" not in d.row(w.made, f["signed in with"])}
        for record, (f, rule) in d.records.items():
            fields, groups = [], [names for _, r, names, _ in d.unique if r == record]
            for k, x in f["fields"].items():
                kind, held = bare(x["is"]), next((r for _, rec, names, r in d.unique if rec == record and k in names), None)
                fields.append({"name": snake(k), **({"type": "reference", "of": self.id("DPRT", kind)} if kind in d.records else {"type": "yes_no" if kind == "yes or no" else "text"}),
                               "role": "attribute", "required": x["always there"] == "yes", **({"unique_within": "service", "refuses_with": held["otherwise"], **({"held_in": [snake(s) for s in held["unique"]["while at"]]} if "while at" in held["unique"] else {})} if held else {}),
                               **({"normalize": d.same[kind][0]} if kind in d.same else {}), **({"names_principal": True} if "names" in x else {}),
                               **({"protected": [snake(x["personal"])]} if "personal" in x else {}), **({"awaits_proof": True} if (record, k) in waits else {})})
            shared, keys = [names for names in groups if len(names) > 1], [k for k in f["fields"] if (record, k) in d.fixed and any(k in names for names in groups)]
            if len(shared) > 1 or len(keys) > 1:
                raise Stop(f"{record}: the platform takes one key and one group of fields that share their values")
            moves = [*d.allowed(record), *unique((a, b) for a, b in d.moves(record) if a == b)]  # a run may also change a record and leave its stage
            out |= self.artifact("DPRT", "record_type", record, {
                "object": snake(record), "subdomain": self.id("DPSD", self.part_of[record]), "identified_by": self.b["records"]["identified by"], **({"key": snake(keys[0])} if keys else {}),
                **({"reserves": [snake(x) for x in shared[0]]} if shared else {}), "fields": [*fields, {"name": "stage", "type": "text", "role": "lifecycle", "required": True}],
                **({"object_owner": snake(f["belongs to"])} if "belongs to" in f else {}),
                "lifecycle": {"states": [snake(s) for s in f["stages"]], "initial": unique(snake(b) for a, b in moves if a is None), "final": [snake(s) for s in f["final"]],
                              "moves": [{**({"from": snake(a)} if a else {}), "to": snake(b)} for a, b in moves]}},
                [next((n, x) for n, x in d.shared.items() if x is rule)])
        for part, (x, rule) in d.subdomains.items():
            kept = [next((n, r) for n, r in d.shared.items() if r is d.records[k][1]) for k in x["keeps"]]
            out |= self.artifact("DPSD", "subdomain", part, {"subdomain": snake(part), "purpose": x["holds"]}, [rule, *kept])
        return out

    # ---------- the shared law

    @staticmethod
    def letters(where, heading, name):
        if not all(part.isascii() and part.isalpha() for part in name.split("_")):
            raise Stop(f'{where}: the platform names a rule by letters alone, and the heading "{heading}" gives {name}')
        return name

    def row(self, heading, rule, w=None):
        """The name of a row: the address of its rule, and before it the workflow, when the rule belongs to one."""
        return self.letters(w.name if w else self.ns, heading, (f"{w.op}_" if w else "") + address(rule["category"], heading).replace("/", "_").lower())

    def constitution(self):
        """What the workflows share: each rule once, however many workflows it reaches. What belongs to one workflow stands there. Two things about one
        workflow stand here, because policy must judge it by them: who may learn a protected value, and who may act on their own record."""
        d, rows, tested, kept, told, needs = self.d, [], [], [], [], {}

        def add(heading, rule, w=None, checked="execution", **more):
            name = self.row(heading, rule, w)
            rows.append({"requirement": name, "checked": checked, **more, "evidence": "observational", "title": one_line(say(heading, rule)), **({"reason": rule["because"]} if "because" in rule else {})})
            return name
        used = {n for tests in self.checks.values() for n, _, _, entries in tests if entries}
        for n, f, r in d.words.values():
            if n in used:
                name = add(n, r, refuses_when=self.row(n, r))
                tested.append({"condition": name, "over": "value", "check": self.test(f), "says": literal(r["otherwise"])})
        for n, f, r in d.bans:
            if reached := [w.op for w in self.flows if d.applies(n, w)]:
                if "otherwise" not in r:
                    raise Stop(f"{n}: no line says what they see when this refuses them")
                kept.append({"requirement": add(n, r), "operations": reached, "own_record": "refused", "says": r["otherwise"]})
        for w in self.flows:
            for n, f, r in w.grants:
                if f.get("for") == THEMSELVES_TOO:
                    kept.append({"requirement": add(n, r, w), "operations": [w.op], "own_record": "allowed"})
        for n, f, r in d.apart:
            kept.append({"requirement": add(n, r), "roles": [snake(x) for x in f["roles"]]})
        seen = set()
        for w in self.flows:
            for n, f, r in w.learns:
                who = snake(bare(f["who"]))
                if "same" in f:
                    about = "themselves" if d.kind(f["who"]) == "person" else "anyone"
                    told.append({"requirement": add(n, r, w, "construction.composition"), "operation": w.op, "outcome": self.not_free(w)[0], "to": who, "about": about})
                    continue
                record = d.shown(w)[0]
                classes = unique(snake(d.row(record, x)["personal"]) for x in d.meant(n, record, f["what"]))
                about = "themselves" if f["of"].startswith(THEIRS) else "anyone"
                if (who, about, tuple(classes)) not in seen:  # the platform opens a class to a party once, for every workflow
                    seen.add((who, about, tuple(classes)))
                    told.append({"requirement": add(n, r, w, "construction.composition"), "classes": classes, "to": who, "about": about})
            if w.grants:
                needs.setdefault(tuple(sorted({x for _, f, _ in w.grants for x in self.proof(bare(f["who"]))["proves"]})), []).append(w.op)
        return self.artifact("DPCN", "domain_constitution", self.ns, {
            "restates": {"rules": self.id("RULES", self.ns), "digest": digest(d.change.whole_parent.block)}, "applies_to": ["domain_behavior"], "enforcement": rows,
            **({"conditions": tested} if tested else {}), "capabilities": {"required": [w.op for w in self.flows], "permitted": []},
            **({"facts_needed": [{"facts": list(facts), "operations": ops} for facts, ops in needs.items()]} if needs else {}),
            **({"separations": kept} if kept else {}), **({"disclosures": told} if told else {})}, list(d.shared.items()))

    def came_from_front(self):
        return [("front", {k: v for k, v in self.d.front.items() if k != "question"})]

    def profile(self):
        front, profile, came = self.d.front, self.platform["profile"], self.came_from_front()
        return self.artifact("DPNP", "domain_profile", self.ns, {
            "domain": self.ns, "change": "new", "subjects": front["why"], "authority_claim": {"authority": "claimed", "basis": front["owner decides because"]},
            "federations": [] if front["federation"] == "none" else [f"{front['federation']}::FPNP_{front['federation'].upper()}"], "kinds_proposed": [],
            "request_log": {"reviewed_by": snake(bare(front["trail read by"])), "removed_by": "nobody; the trail keeps every entry"}}, came, {"governed_by": [profile]}) | self.artifact(
                "DPAU", "domain_authority", self.ns, {
                    "who": self.ns, "constituted_by": DOMAINS, "accepts_by": ACCEPTS, "jurisdiction": {"subjects": SUBJECTS, "decisions": ["accept_domain_policy_change", "accept_domain_behavior_change", "accept_federation"]},
                    "owner": self.owner}, came, {"authority": DOMAINS, "governed_by": [profile], "accepted_by": [self.platform["accepts a domain"]]})
