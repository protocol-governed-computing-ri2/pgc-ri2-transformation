"""Read a change's short translation as the full package (`catalogs/TRANSLATION_FORM.md`).

    python3 -I translation_to_package.py full <parent contract> <RI-2 transformation>
    python3 -I translation_to_package.py full <parent contract> <RI-2 transformation> --write
    python3 -I translation_to_package.py reach <parent contract> <RI-2 transformation>

A translation that starts with `form: short 1` says each thing once. What the operations of a domain
share stands at its top: `shares`, `groups`, `rules`, `waits` and `starts`. Each operation then says only what
is its own. `expand` gives back the elements in full, each with its clauses, questions, label and
value, so the package, its approval digest and everything projected from them stay the same.

The tool hides no default. A field an operation leaves out comes from `shares`, or from the few defaults
that the form's tables list, or it stays out. A name nobody declared, a field the form does not know and a shared entry
nobody uses are each refused by name.

A later change may declare a shared entry again, such as a group that must prove one more fact. The
tool then replaces each earlier element the new entry changes. It takes the entry's `rests_on` as the
clauses they rest on. `reach` lists them.

`full` prints the translation in full, for a person who wants to read every line. With `--write` it puts the
full text in the short one's place, for a test that edits a copy.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

FORM = "short 1"
SHARED = ("shares", "groups", "rules", "waits", "starts")
SECTIONS = ("form", *SHARED, "terms", "cases")
HEAD = ("title", "rests_on", "feeds", "label")
# the questions each kind of element answers, unless the element says otherwise
FEEDS = {
    "actor": ["B-4"], "term": ["T-1"], "subdomain": ["B-7"], "record": ["C-1"], "lifecycle": ["C-1"], "event": ["O-4"],
    "listener": ["O-6"], "deadline": ["O-7"], "workflow": ["O-1", "B-5", "B-6", "P-3"], "computation": ["C-2"],
    "effect": ["C-3"], "outside_service": ["C-6"], "service": ["C-7"], "request": ["C-5"], "rule": ["O-2"], "table": [],
    "case": ["O-5"], "binding": ["M-1"], "separation": ["B-9"], "disclosure": ["B-10"], "link": ["C-4"],
}
PROFILE = {"domain": ["P-1"], "problem": ["P-2"], "owner": ["B-1"], "authority": ["B-2"]}
# the order of each full element's fields
CARD = ("operation", "subdomain", "does", "thing", "creates", "may_change", "keeps", "reads", "inputs", "outcomes", "finds",
        "refuses", "asks", "affects", "filters", "requests", "ends", "routes", "returns", "visible", "at_most", "answers",
        "authorization", "public", "interface", "type", "trigger", "announces", "statuses", "saved_together", "sisters")
CASE = ("when", "caller", "signed_in_as", "known_as", "after", "given", "request", "holding", "then", "shows", "keeps",
        "finds_nothing", "delivers", "runs_from", "because", "gives")
ASKED = ("actors", "needs", "account", "guard", "refuses_with", "keeps", "checked", "reason")
RULE = ("kind", "applies_to", "holds", "at", "enforced_by", "refuses_with", "reason")
EVENT = ("operation", "event", "meaning", "carries", "published", "fields", "heard_by")
# what a short card adds to the full card's own fields, or says in another place
GRANT = ("who", "needs", "account", "guard", "refuses_with", "trail", "checked", "reason")
PAGE = ("public_name", "result_classes", "adds", "through", "enters", "sees", "updates", "messages")
OWN = ("rules", "event", "cases_rest_on")
SHARES = ("subdomain", "type", "sisters", "saved_together", "refuses_with", "trail", "checked", "through", "sees", "updates",
          "carries", "heard_by", "cases_rest_on", "refused_keeps", "rests_on")
GROUP = ("actors", "needs", "account", "limited_to", "rests_on")
TOKEN = re.compile(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"|(?<![\w.])[a-z_]\w*")


class ShortError(Exception):
    """The short translation breaks a rule of its form."""


def is_short(doc) -> bool:
    return isinstance(doc, dict) and "form" in doc


def kind_of(name: str) -> str:
    return name.split("/")[-1].split(".")[0]


def listed(v) -> list:
    """A list, one name alone, or names in running text, each parted by a comma."""
    return v if isinstance(v, list) else [x for x in str(v).split(", ") if x]


def mapping(where: str, v) -> dict:
    if not isinstance(v, dict):
        raise ShortError(f"{where} is a mapping")
    return v


def known(where: str, given: dict, allowed) -> None:
    mapping(where, given)
    for k in given:
        if k not in allowed:
            raise ShortError(f"{where}: the short form knows no `{k}` here, only {', '.join(allowed)}")


def in_order(fields: dict, order: tuple, written: list) -> dict:
    """The fields in the form's order. Those a person wrote keep the order they wrote them in."""
    slots = sorted(fields, key=order.index)
    mine = iter([k for k in written if k in fields])
    return {k: fields[k] for k in (next(mine) if k in written else k for k in slots)}


class Reader:
    """One change's short translation, over the shared entries and the package of the changes before it."""

    def __init__(self, doc: dict, shared: dict, clauses, before: dict):
        self.doc, self.shared, self.clauses, self.before = doc, shared, clauses, {**before, **actors_in(doc)}
        self.used: set = set()
        self.out: dict[str, dict] = {}

    def use(self, section: str, name: str, where: str) -> dict:
        entry = self.shared[section].get(name)
        if entry is None:
            raise ShortError(f"{where}: `{section}` declares no {name}")
        self.used.add((section, name))
        return entry

    def share(self, field: str, does: str | None):
        """What the domain's operations share for a field: one value, or one for what each does."""
        v = self.shared["shares"].get(field)
        return v.get(does) if isinstance(v, dict) else v

    def value(self, name: str):
        """An element of this change, or of the package before it."""
        return self.out[name]["value"] if name in self.out else self.before.get(name)

    def clause(self, x: str, wf: str | None) -> str:
        """The clause a name means: the workflow's own contract first, as in the contract itself."""
        own = f"{wf}/{x}"
        return own if wf and own in self.clauses else x

    def put(self, name: str, value, head: dict, wf: str | None = None, rests_on=None) -> None:
        if name in self.out:
            raise ShortError(f"{name} stands twice")
        lines = [self.clause(x, wf) for x in listed(head["rests_on"])] if "rests_on" in head else rests_on
        if lines is None:
            lines = []
        if name in self.clauses and name not in lines:
            lines = [name, *lines]
        if not lines:
            raise ShortError(f"{name}: no contract holds a clause of this name, so name the clauses it rests on in `rests_on`")
        kind, part = kind_of(name), name.split(".")[-1]
        feeds = head.get("feeds", PROFILE.get(part) if kind == "profile" else FEEDS.get(kind))
        if feeds is None:
            raise ShortError(f"{name}: the form names no question for this element, so say which it `feeds`")
        self.out[name] = {"title": head.get("title", part.replace("_", " ")), "from": lines, "feeds": feeds, "label": head.get("label", "decision"),
                          "value": value}

    @staticmethod
    def parted(v) -> tuple[dict, object]:
        """What an element says about itself, and its value. A list stands under `items`."""
        if not isinstance(v, dict):
            return {}, v
        rest = {k: x for k, x in v.items() if k not in HEAD}
        return {k: v[k] for k in HEAD if k in v}, rest["items"] if set(rest) == {"items"} else rest

    # ---------- an operation ----------

    def grant(self, name: str, v: dict, does: str) -> dict:
        if "who" not in v:
            raise ShortError(f"{name}: `who` names the groups or actors that may start it")
        actors, needs, accounts, limits, roles = [], [], [], [], []
        for g in listed(v["who"]):
            if g in self.shared["groups"]:
                group = self.use("groups", g, name)
                known(f"the group {g}", group, GROUP)
                mine = group.get("actors", [g])
            elif self.value(f"actor.{g.replace(' ', '_')}") is not None:
                group, mine = {}, [g]
            else:
                raise ShortError(f"{name}: `who` names {g}, which is no group and no actor")
            actors += [a for a in mine if a not in actors]
            needs.append(group.get("needs", []))
            accounts.append(bool(group.get("account")))
            if "limited_to" in group:
                limits.append(group["limited_to"])
            else:
                roles += mine
        if "needs" not in v and any(n != needs[0] for n in needs):
            raise ShortError(f"{name}: {', '.join(listed(v['who']))} must prove different facts, and one grant asks everybody for the "
                             f"same. Give the operation `needs` of its own, or part it in two")
        out = {"actors": actors}
        if v.get("needs", needs[0]):
            out["needs"] = v.get("needs", needs[0])
        if "account" not in v and len(set(accounts)) > 1:
            raise ShortError(f"{name}: some of {', '.join(listed(v['who']))} need an account and others do not. Say `account` for the operation")
        if v.get("account", accounts[0]):
            out["account"] = True
        if "guard" in v:
            out["guard"] = v["guard"]
        elif limits:
            if len(limits) > 1:
                raise ShortError(f"{name}: two of {', '.join(listed(v['who']))} have a limit of their own, and either could pass on the "
                                 f"other's. Write the operation's `guard`, or part it in two")
            for a in roles:
                if (self.value(f"actor.{a.replace(' ', '_')}") or {}).get("kind") != "role":
                    raise ShortError(f"{name}: {a} is no role, so the limit of another group cannot leave it out")
            out["guard"] = " || ".join([f"actor.role == '{a}'" for a in roles] + limits)
        for field, short in (("refuses_with", "refuses_with"), ("keeps", "trail"), ("checked", "checked"), ("reason", "reason")):
            given = v.get(short, self.share(short, does))
            if given is not None:
                out[field] = given
        return in_order(out, ASKED, ["keeps" if k == "trail" else k for k in v if k in GRANT])

    def rule(self, name: str, wf: str, operation: str, inputs: dict, v: dict) -> None:
        head, body = self.parted(v)
        if "uses" in body:
            shared = self.use("rules", body["uses"], name)
            takes = shared.get("takes", [])
            known(name, body, ("uses", *takes, "refuses_with", "reason"))
            filled = {}
            for t in takes:
                if body.get(t) not in inputs:
                    raise ShortError(f"{name}: the rule {body['uses']} takes `{t}`, which must name an input of the operation")
                filled[t] = body[t].replace(" ", "_")
            said = {**{k: x for k, x in shared.items() if k not in ("takes", "rests_on")}, **{k: x for k, x in body.items() if k in ("refuses_with", "reason")}}
            said["holds"] = TOKEN.sub(lambda m: filled.get(m.group(0), m.group(0)), said["holds"])
            body = said
        known(name, body, RULE)
        self.put(name, in_order({"applies_to": operation, **body}, RULE, []), head, wf)

    def card(self, name: str, v: dict) -> None:
        wf = name.split(".")[1]
        head, v = self.parted(v)
        known(name, v, (*[k for k in CARD if k not in ("authorization", "public", "interface", "trigger")], *GRANT, *PAGE, *OWN))
        does, operation = v.get("does"), v.get("operation", wf.replace("_", " "))
        inputs, enters = {}, {}
        for i, x in (v.get("inputs") or {}).items():
            x = x if isinstance(x, dict) else {"means": x}
            inputs[i] = {"type": x.get("type", "text"), "required": x.get("required", True), **{k: y for k, y in x.items() if k not in ("type", "required", "enters")}}
            words = x.get("enters", x.get("means"))
            if words is not False:
                enters[i] = x.get("means") if words is True else words
        outcomes = v.get("outcomes") or []
        ends = {o: (x if isinstance(x, dict) else {} if x is None else {"says": x}) for o, x in outcomes.items()} if isinstance(outcomes, dict) else {o: {} for o in outcomes}
        for o, x in ends.items():
            known(f"{name}, {o}", x, ("says", "class"))
        out = {k: v[k] for k in CARD if k in v}
        out.update(operation=operation, inputs=inputs, outcomes=list(ends), trigger={"intent": operation}, authorization=self.grant(name, v, does))
        for k in ("subdomain", "type", "sisters"):
            if k not in out and self.share(k, does) is not None:
                out[k] = self.share(k, does)
        if "saved_together" not in out and self.share("saved_together", does) is not None:
            out["saved_together"] = [*v.get("affects", {}), *self.share("saved_together", does)]
        if "through" not in v and all((self.value(f"actor.{a.replace(' ', '_')}") or {}).get("kind") == "member" for a in out["authorization"]["actors"]):
            raise ShortError(f"{name}: a member starts it, so the operation says itself how, in `through`")
        classes = v.get("result_classes") or {o: x.get("class", "refused" if o.startswith("refused") else "accepted") for o, x in ends.items()}
        says = {o: x["says"] for o, x in ends.items() if "says" in x}
        out["public"] = {k: x for k, x in (("public_name", v.get("public_name")), ("result_classes", classes), ("says", says), ("adds", v.get("adds"))) if x}
        out["interface"] = {k: x for k, x in (("through", v.get("through", self.share("through", does))), ("enters", v.get("enters", enters)),
                            ("sees", v.get("sees", self.share("sees", does))), ("updates", v.get("updates", self.share("updates", does))), ("messages", v.get("messages"))) if x is not None}
        if "event" in v:
            said = v["event"] if isinstance(v["event"], dict) else {"event": v["event"]}
            ehead, said = self.parted(said)
            known(f"{name}, its event", said, EVENT[1:])
            event = f"event.{re.sub(r'[^a-z0-9]+', '_', said['event'].lower())}"
            out["announces"] = [event]
            shared = {k: self.share(k, does) for k in ("carries", "heard_by") if self.share(k, does) is not None}
            self.put(event, in_order({"operation": operation, **shared, **said}, EVENT, []), ehead)
        if "announces" not in out:
            raise ShortError(f"{name}: every operation announces one event, so give its `event`, or name one in `announces`")
        self.put(name, in_order(out, CARD, list(v)), head, wf)
        for r, x in (v.get("rules") or {}).items():
            self.rule(f"{wf}/rule.{r}", wf, operation, inputs, x)

    # ---------- a case ----------

    def case(self, name: str, v: dict) -> None:
        wf = name.split("/")[0]
        head, v = self.parted(mapping(name, v))
        known(name, v, (*CASE, "start", "refused_by"))
        written, out = list(v), dict(v)
        if "start" in v:
            entry = self.use("starts", out.pop("start"), name)
            known(f"the start {v['start']}", entry, ("after", "given", "holding", "rests_on"))
            out.update({k: x for k, x in entry.items() if k != "rests_on"})
            at = written.index("start")
            written[at:at + 1] = [k for k in entry if k != "rests_on"]
        card = self.value(f"workflow.{wf}")
        if card is None and not {"when", "then"} <= set(out):
            raise ShortError(f"{name}: no workflow {wf} stands above it")
        if card is not None:
            out.setdefault("when", card["operation"])
            says = (card.get("public") or {}).get("says") or {}
            message = None
            if "refused_by" in out:
                by = out.pop("refused_by")
                out["then"] = "refused"
                rule = self.value(f"{wf}/rule.{by}")
                if by != "grant" and rule is None:
                    raise ShortError(f"{name}: `refused_by` names {by}, which is no rule of {wf} and not its grant")
                message = card["authorization"].get("refuses_with") if by == "grant" else rule.get("refuses_with")
            elif out.get("then") in says:
                message = says[out["then"]]
            if "shows" in out and out["shows"] is None:
                del out["shows"]
            elif message is not None:
                out["shows"] = {k: x for k, x in {"message": message, **(out.get("shows") or {})}.items() if x is not None}
        keeps = self.shared["shares"].get("refused_keeps")
        if "keeps" not in out and keeps and str(out.get("then", "")).startswith("refused"):
            out["keeps"] = keeps
        shared = [self.clause(x, wf) for x in listed((self.cases_on.get(wf) or self.shared["shares"].get("cases_rest_on") or []))]
        self.put(name, in_order({k: x for k, x in out.items() if x is not None}, CASE, [k for k in written if k in CASE]), head, wf, shared)

    # ---------- the whole translation ----------

    def read(self) -> dict[str, dict]:
        doc = self.doc
        if doc.get("form") != FORM:
            raise ShortError(f"the form is {doc.get('form')}, and this tool reads `{FORM}`")
        known("shares", doc.get("shares") or {}, SHARES)
        self.cases_on = {n.split(".")[1]: v["cases_rest_on"] for n, v in doc.items() if kind_of(n) == "workflow" and isinstance(v, dict) and "cases_rest_on" in v}
        for name, v in doc.items():
            if name in ("form", *SHARED):
                continue
            if name == "terms":
                for t, x in mapping("`terms`", v).items():
                    head, x = self.parted(x if isinstance(x, dict) else {"means": x})
                    self.put(f"term.{re.sub(r'[^a-z0-9]+', '_', t.lower())}", {"term": t, **x}, head)
            elif name == "cases":
                for c, x in mapping("`cases`", v).items():
                    self.case(c, x)
            elif "." not in name:
                raise ShortError(f"`{name}` is no section of the form ({', '.join(SECTIONS)}) and no element's name")
            elif kind_of(name) == "workflow" and v != "removed":
                self.card(name, mapping(name, v))
            else:
                head, body = self.parted(v)
                if kind_of(name) == "listener" and isinstance(body, dict) and isinstance(body.get("when"), str):
                    body = {**body, "when": {k: x for k, x in self.use("waits", body["when"], name).items() if k != "rests_on"}}
                if kind_of(name) == "listener" and "rests_on" not in head and isinstance(body, dict):
                    head = {**head, "rests_on": [f"workflow.{str(body.get('operation')).replace(' ', '_').replace('-', '_')}"]}
                self.put(name, body, head)
        return self.out


def merged(docs: list[dict]) -> dict:
    """The shared entries of several changes, where a later one replaces an earlier one of its name."""
    out: dict[str, dict] = {s: {} for s in SHARED}
    for d in docs:
        for s in SHARED:
            out[s].update(mapping(f"`{s}`", d.get(s, {})))
    return out


def actors_in(doc: dict) -> dict:
    """The actors a change declares, which its shared entries may already name."""
    return {n: Reader.parted(v)[1] for n, v in doc.items() if kind_of(n) == "actor"}


def reached(doc: dict, earlier: list[tuple[dict, set, dict]]) -> dict[str, list[tuple[str, str]]]:
    """Each earlier element that a shared entry of `doc` changes, with the entries that change it."""
    before, actors = merged([d for d, _, _ in earlier]), actors_in(doc)
    out: dict[str, list] = {}
    for s in SHARED:
        for name, entry in (doc.get(s) or {}).items():
            if name not in before[s] or before[s][name] == entry or (s, name) == ("shares", "rests_on"):
                continue
            one = {k: dict(v) for k, v in before.items()}
            one[s][name] = entry
            for (d, clauses, package) in earlier:
                was, now = Reader(d, before, clauses, package).read(), Reader(d, one, clauses, {**package, **actors}).read()
                for e in was:
                    if was[e]["value"] != now[e]["value"]:
                        out.setdefault(e, [])
                        if (s, name) not in out[e]:
                            out[e].append((s, name))
    return out


def expand(doc: dict, clauses, before: dict, earlier: list[tuple[dict, set, dict]]) -> dict[str, dict]:
    """The full elements of a short translation. `before` holds each element's value in the package before
    this change, and `earlier` the short translations before it, each with its clauses and that package."""
    shared = merged([d for d, _, _ in earlier] + [doc])
    reader = Reader(doc, shared, clauses, before)
    out = reader.read()
    changes = reached(doc, earlier)
    for s in SHARED[1:]:
        for name in doc.get(s) or {}:
            if (s, name) not in reader.used and not any((s, name) in why for why in changes.values()):
                raise ShortError(f"nothing uses the {s[:-1]} {name}")
    latest, actors = {}, actors_in(doc)
    for (d, cl, package) in earlier:
        latest.update({e: x for e, x in Reader(d, shared, cl, {**package, **actors}).read().items() if e in changes})
    for e, why in changes.items():
        if e in out or e not in before:
            continue
        lines = []
        for s, name in why:
            entry = doc[s] if s == "shares" else doc[s][name]
            on = entry.get("rests_on") if isinstance(entry, dict) else None
            if not on:
                raise ShortError(f"the {s[:-1]} {name} changes {e}, so {'`shares`' if s == 'shares' else 'it'} names the clauses that ask for it in `rests_on`")
            lines += [x for x in listed(on) if x not in lines]
        out[e] = {**latest[e], "from": lines}
    return out


# ---------- the command ----------

def main(argv: list[str]) -> int:
    if len(argv) not in (4, 5) or argv[1] not in ("full", "reach") or (len(argv) == 5 and argv[4] != "--write"):
        print(__doc__)
        return 2
    spec = importlib.util.spec_from_file_location("package_to_ledger", Path(__file__).with_name("package_to_ledger.py"))
    project = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(project)
    parent = Path(argv[2])
    ledger = project.load_ledger_module(Path(argv[3]))
    try:
        if argv[1] == "reach":
            for e, why in sorted(project.reach_of(parent, ledger).items()):
                print(f"{e}: {', '.join(f'{s[:-1]} {n}' for s, n in why)}")
            return 0
        text = project.full_text(parent, ledger)
    except project.FormatError as e:
        print(f"refused: {e}")
        return 1
    if len(argv) == 5:
        project.read_change(parent)["translation"].write_text(text)
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
