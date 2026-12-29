"""Test the short form of a translation (`catalogs/TRANSLATION_FORM.md`).

    python3 -I tools/tests/translation_cases.py <conformance folder>

- **The same package.** Each short translation in the folder gives the same elements when it is written
  in full and read back.
- **One edit for one policy.** On web_contacts, the test changes one shared entry, and lists the elements
  that change. They must be exactly those whose operations use the entry.
- **A later change.** A change after web_contacts' last one declares a group again. It must replace exactly
  the operations that group may start, on the clause the change names, and leave every other alone.
- **Refusals.** Each mistake the form can hold is planted once, and must be refused in the words the
  table gives.

It prints one line per case and `translation cases: <n> run, <f> failed`, and exits 1 when any fails.
"""
from __future__ import annotations

import copy
import importlib.util
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, TOOLS / "change_request" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


project, short = load("package_to_ledger"), load("translation_to_package")
ledger = project.load_ledger_module(TOOLS.parent)


def parent_of(home: Path, domain: str, n: int) -> Path:
    return home / domain / "dossier" / "change_requests" / f"cr_{n}" / f"CR_{n}_PARENT_{domain.upper()}.md"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.split("\n\n")[1])
        return 2
    home, results = Path(argv[1]).resolve(), []

    def case(label: str, why: str | None) -> None:
        results.append(why)
        print(f"{'ok  ' if why is None else 'FAIL'}  {label}" + ("" if why is None else f": {why}"))

    # the same package, in full
    for path in sorted(home.glob("*/dossier/change_requests/cr_*/CR_*_TRANSLATION_*.yaml")):
        n, domain = int(path.parent.name[3:]), path.parents[3].name
        parent = parent_of(home, domain, n)
        change = project.read_change(parent)
        doc = ledger.read_yaml(path.read_text())
        if not short.is_short(doc):
            case(f"{domain} CR_{n} is short", "it stands in full")
            continue
        full = project.in_full(parent, change, doc, ledger)
        back = ledger.read_yaml(project.full_text(parent, ledger))
        case(f"{domain} CR_{n} gives the same {len(full)} elements in full", None if back == full and list(back) == list(full) else "they differ")

    # web_contacts, whose last change stands on two short translations
    first, last = parent_of(home, "web_contacts", 0), parent_of(home, "web_contacts", 1)
    docs = [ledger.read_yaml(project.read_change(p)["translation"].read_text()) for p in (first, last)]
    clauses = [project.read_change(p)["clauses"] for p in (first, last)]

    def package(d0: dict, d1: dict) -> dict:
        """Each element's value at the last change, with these two translations."""
        e0 = short.expand(d0, clauses[0], {}, [])
        v0 = {n: e["value"] for n, e in e0.items()}
        return {**v0, **{n: e["value"] for n, e in short.expand(d1, clauses[1], v0, [(d0, clauses[0], {})]).items()}}

    was = package(*docs)

    def starts(actor: str) -> set[str]:
        return {n for n, v in was.items() if n.startswith("workflow.") and actor in v["authorization"]["actors"]}

    def one_edit(label: str, edit, expected: set[str]) -> None:
        d0 = copy.deepcopy(docs[0])
        edit(d0)
        now = package(d0, docs[1])
        moved = {n for n in was if now.get(n) != was[n]}
        case(f"{label}: one edit changes {len(expected)} elements", None if moved == expected and set(now) - set(was) <= {"actor.contacts_clerk"}
             else f"it changes {', '.join(sorted(moved)) or 'nothing'}")

    clerk = {**was["actor.contacts_administrator"], "actor": "contacts clerk"}

    def another_role(d0: dict) -> None:
        d0["groups"]["staff"]["actors"].append("contacts clerk")
        d0.update({"actor.contacts_clerk": {**clerk, "rests_on": "policy.roles"}, **{k: d0.pop(k) for k in list(d0) if k.startswith(("workflow.", "listener.", "rule.")) or k == "cases"}})

    pattern = lambda holds: [*holds.split("'"), ""][1]  # the first pattern a condition matches
    checked = {n for n, v in was.items() if "/rule." in n and pattern(v["holds"]) == pattern(docs[0]["rules"]["valid_address"]["holds"])}
    one_edit("the form of an email address", lambda d: d["rules"]["valid_address"].update(holds="address.matches('^[^@ ]+@[^@ ]+$')"), checked)
    one_edit("one more role that may do what the administrator does", another_role, starts("contacts administrator"))
    d0 = copy.deepcopy(docs[0])
    another_role(d0)
    guard = package(d0, docs[1])["workflow.view_contact"]["authorization"]["guard"]
    case("the limit on a person leaves out both roles", None if guard == "actor.role == 'contacts administrator' || actor.role == 'contacts clerk' || contact.current_email == actor.name" else guard)

    # a later change that declares a group again
    later = {"form": short.FORM, "groups": {"staff": {**docs[0]["groups"]["staff"], "actors": ["contacts administrator", "contacts clerk"], "rests_on": "policy.clerk"}},
             "actor.contacts_clerk": {**clerk, "rests_on": "policy.clerk"}}
    v0 = {n: e["value"] for n, e in short.expand(docs[0], clauses[0], {}, []).items()}
    earlier = [(docs[0], clauses[0], {}), (docs[1], clauses[1], v0)]
    given = short.expand(later, {"policy.clerk": {}}, was, earlier)
    want = starts("contacts administrator")
    case(f"a later change declares the staff again, and replaces the {len(want)} operations they may start",
         None if set(given) == want | {"actor.contacts_clerk"} and all(given[n]["from"] == ["policy.clerk"] for n in given) else f"it gives {', '.join(sorted(given))}")

    # the refusals
    def refused(label: str, edit, words: str) -> None:
        d = copy.deepcopy(docs[0])
        try:
            edit(d)
            short.expand(d, clauses[0], {}, [])
        except short.ShortError as e:
            case(f"refused: {label}", None if words in str(e) else f"it says {e}")
        else:
            case(f"refused: {label}", "it was read")

    view, taken = "workflow.view_contact", "change_contact_email/case.invalid_email"
    refused("a field the form does not know", lambda d: d[view].update(chek="x"), "knows no `chek` here")
    refused("another form", lambda d: d.update(form="short 9"), "this tool reads `short 1`")
    refused("a section the form does not have", lambda d: d.update(roles={}), "is no section of the form")
    refused("a caller nobody declared", lambda d: d[view].update(who="themselves, clerks"), "clerks, which is no group and no actor")
    refused("an operation nobody may start", lambda d: d[view].pop("who"), "`who` names the groups or actors")
    refused("an operation a member starts, which does not say how", lambda d: d["workflow.give_address"].pop("through"), "a member starts it")
    refused("a section that is no mapping", lambda d: d.update(cases=["x"]), "`cases` is a mapping")
    refused("two groups that must prove different facts", lambda d: d["groups"]["staff"]["needs"].append("passed the training"), "must prove different facts")
    refused("a limit beside an actor that is no role", lambda d: (d["groups"].update(anybody={"actors": ["web_fun"], "needs": ["controls the address"]}), d[view].update(who="themselves, anybody")), "is no role")
    refused("two groups that each have a limit", lambda d: (d["groups"]["staff"].update(limited_to="contact.stage == 'registered'"), d["workflow.list_contacts"].update(who="staff")), "either could pass on the other's")
    refused("a starting point nobody declared", lambda d: d["cases"][taken].update(start="nowhere"), "`starts` declares no nowhere")
    refused("a refusal by a rule the operation does not have", lambda d: d["cases"][taken].update(refused_by="no_such_rule"), "which is no rule of change_contact_email")
    refused("a shared rule nobody declared", lambda d: d["workflow.change_contact_email"]["rules"]["valid_email"].update(uses="valid_phone"), "`rules` declares no valid_phone")
    refused("a shared rule on something the operation does not take", lambda d: d["workflow.change_contact_email"]["rules"]["valid_email"].update(address="phone"), "must name an input")
    refused("a shared entry nobody uses", lambda d: d["groups"].update(clerks={"needs": []}), "nothing uses the group clerks")
    refused("an operation that announces nothing", lambda d: d[view].pop("event"), "every operation announces one event")
    refused("an element that rests on no clause", lambda d: d.update({"table.extra": {"a": "b"}}), "no contract holds a clause of this name")
    del later["groups"]["staff"]["rests_on"]
    try:
        short.expand(later, {"policy.clerk": {}}, was, earlier)
        case("refused: a later change that names no clause for a shared entry", "it was read")
    except short.ShortError as e:
        case("refused: a later change that names no clause for a shared entry", None if "names the clauses that ask for it" in str(e) else str(e))

    failed = sum(1 for why in results if why is not None)
    print(f"translation cases: {len(results)} run, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
