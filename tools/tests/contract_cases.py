"""Test that permanent names survive edits to a change's contracts (`doc/CHANGE_REQUESTS.md`).

    python3 -I tools/tests/contract_cases.py <domain folder> <workflow> <rule before>

The test copies the domain into a temporary folder, writes the copy's translation in full, and edits
`CR_0` there, case by case. It reads each copy with `contract.py` and `package_to_ledger.py`. `<workflow>` names a child, such as
`register_contact`, and `<rule before>` names one of its refusals, such as `rule.valid_names`. A
new refusal goes in ahead of it.

| Case | Edit | Expected |
| --- | --- | --- |
| note | Reword a note above `## Authoritative` | The approval digest stays the same |
| heading | Rename the child's refusals heading | Every name resolves to the same element; the approval digest changes |
| message | Reword the message of `<rule before>` | The name keeps its element; the approval digest changes |
| insert | Insert a refusal, and its element, ahead of `<rule before>` | Every earlier name resolves to the same clause and element; the review shows the new order |
| untranslated | Insert a refusal with no element | Refused: a clause feeds no element |
| twice | Use one name on two rows | Refused: the name appears twice |
| unnamed | Write a numbered paragraph with no name | Refused: a paragraph starts with its name |
| identity | Name an atomic workflow by its machine identity in a refusal | Refused: a contract speaks in business words (TR-6) |
| alone | Put a child contract beside the parent for a workflow the parent does not name | Refused: nobody would see that it binds nothing |

It prints one line per case and `contract cases: <n> run, <f> failed`, and exits 1 when any fails.
"""
from __future__ import annotations

import importlib.util
import re
import shutil
import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


project = load("package_to_ledger", TOOLS / "change_request" / "package_to_ledger.py")
contract = load("contract", TOOLS / "change_request" / "contract.py")
ledger = project.load_ledger_module(TOOLS.parent)


def state(parent: Path):
    """The clauses, the elements by name, the approval digest and the review of a change."""
    c = project.read_change(parent)
    blocks = {b["id"]: b for b in project.compose(parent, ledger)}
    return c["clauses"], blocks, project.approval_digest(parent, ledger), contract.review(parent)


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise AssertionError(f"{path.name}: the text to edit occurs {text.count(old)} times")
    path.write_text(text.replace(old, new))


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__.split("\n\n")[1])
        return 2
    domain, wf, before = Path(argv[1]).resolve(), argv[2], argv[3]
    name = domain.name.upper()
    results = []

    def case(label: str, change, check) -> None:
        with tempfile.TemporaryDirectory() as t:
            copy = Path(t) / domain.name
            shutil.copytree(domain, copy, ignore=shutil.ignore_patterns("target"))
            cr = copy / "dossier" / "change_requests" / "cr_0"
            parent = cr / f"CR_0_PARENT_{name}.md"
            child = cr / f"CR_0_{wf.upper()}.md"
            (cr / f"CR_0_TRANSLATION_{name}.yaml").write_text(project.full_text(parent, ledger))
            base = state(parent)
            try:
                change(parent, child, cr / f"CR_0_TRANSLATION_{name}.yaml")
                after = state(parent)
                why = check(base, after)
            except (project.FormatError, contract.ContractError) as e:
                after, why = None, check(base, e)
            except AssertionError as e:
                why = f"the edit failed: {e}"
            results.append((label, why))
            print(f"{'ok  ' if why is None else 'FAIL'}  {label}" + ("" if why is None else f": {why}"))

    def same_names(base, after, skip=()) -> str | None:
        for n, b in base[1].items():
            a = after[1].get(n)
            if a is None or a["value"] != b["value"] or a["feeds"] != b["feeds"]:
                if n not in skip:
                    return f"{n} no longer resolves to the same element"
        for n in base[0]:
            if n not in after[0]:
                return f"the clause {n} is gone"
        return None

    def note(parent, child, tr):
        first = next(l for l in parent.read_text().splitlines() if l.startswith("> ") and len(l) > 2)
        edit(parent, first, first + " Indeed.")

    case("note: a reworded note leaves the approval digest unchanged", note,
         lambda b, a: None if a[2] == b[2] and a[1] == b[1] else "the approval digest or the package changed")

    def heading(parent, child, tr):
        edit(child, "### Refusals, checked in row order", "### What the service refuses, in row order")

    case("heading: a renamed heading keeps every name and needs fresh approval", heading,
         lambda b, a: same_names(b, a) or (None if a[2] != b[2] else "the approval digest did not change"))

    rule = f"{wf}/{before}"

    def message(parent, child, tr):
        row = next(l for l in child.read_text().splitlines() if l.startswith(f"| `{before}` |"))
        edit(child, row, row.replace("“", "“Kindly note: ", 1))

    def kept_with_new_message(b, a):
        if rule not in a[0] or a[0][rule]["text"] == b[0][rule]["text"]:
            return f"{rule} lost its clause, or its text did not change"
        return same_names(b, a) or (None if a[2] != b[2] else "the approval digest did not change")

    case(f"message: {before} keeps its name when its message changes", message, kept_with_new_message)

    new = "rule.sample_entries"

    def insert(parent, child, tr):
        row = next(l for l in child.read_text().splitlines() if l.startswith(f"| `{before}` |"))
        edit(child, row, f"| `{new}` | The request names the example domain | “Please use your own entries.” |\n{row}")
        text = tr.read_text()
        # the new element goes ahead of the refusal's own element, or last when the refusal has none
        at = text.index(f"{rule}:\n") if f"\n{rule}:\n" in "\n" + text else len(text)
        element = (f"{wf}/{new}:\n  kind: rule\n  title: The entries are the person's own\n"
                   f"  from:\n    - {wf}/{new}\n  feeds:\n    - O-2\n  label: decision\n  since: CR_0\n"
                   f"  value:\n    applies_to: {b_op}\n    holds: \"true\"\n"
                   f"    refuses_with: Please use your own entries.\n    reason: a person gives their own entries\n")
        tr.write_text(text[:at] + element + text[at:])

    def moved(b, a):
        wrong = same_names(b, a)
        if wrong:
            return wrong
        order = [l.split("`")[1] for l in a[3].splitlines()
                 if re.match(r"^\d+\. `rule\.", l) and l.split("`")[1].startswith("rule.")]
        mine = order[order.index("rule.permission"):] if "rule.permission" in order else order
        if new not in mine or before not in mine or mine.index(new) + 1 != mine.index(before):
            return f"the review does not show {new} just ahead of {before}"
        return None

    b_op = None
    with tempfile.TemporaryDirectory() as t:
        copy = Path(t) / domain.name
        shutil.copytree(domain, copy, ignore=shutil.ignore_patterns("target"))
        blocks = project.compose(copy / "dossier" / "change_requests" / "cr_0" / f"CR_0_PARENT_{name}.md", ledger)
        b_op = next(b["value"]["operation"] for b in blocks if b["id"] == f"workflow.{wf}")
    case(f"insert: a refusal ahead of {before} keeps every earlier name", insert, moved)

    def untranslated(parent, child, tr):
        row = next(l for l in child.read_text().splitlines() if l.startswith(f"| `{before}` |"))
        edit(child, row, f"| `{new}` | The request names the example domain | “Please use your own entries.” |\n{row}")

    case("untranslated: a clause that feeds no element is refused", untranslated,
         lambda b, e: None if isinstance(e, Exception) and "feed no element" in str(e) else "it was not refused")

    def twice(parent, child, tr):
        row = next(l for l in child.read_text().splitlines() if l.startswith(f"| `{before}` |"))
        edit(child, row, f"{row}\n{row}")

    case("twice: a name used twice is refused", twice,
         lambda b, e: None if isinstance(e, Exception) and "appears twice" in str(e) else "it was not refused")

    def unnamed(parent, child, tr):
        edit(child, "1. `input.start` · ", "1. ")

    case("unnamed: a paragraph without a name is refused", unnamed,
         lambda b, e: None if isinstance(e, Exception) and "starts with its name" in str(e) else "it was not refused")

    def identity(parent, child, tr):
        row = next(l for l in child.read_text().splitlines() if l.startswith(f"| `{before}` |"))
        edit(child, row, row.replace("“", f"“DBWF_{wf.upper()} says: ", 1))

    case("identity: a contract that names an identity a machine builds is refused", identity,
         lambda b, e: None if isinstance(e, Exception) and "identity a machine builds" in str(e) else "it was not refused")

    def alone(parent, child, tr):
        shutil.copy(child, child.with_name("CR_0_NOBODY_NAMES_IT.md"))

    case("alone: a child contract the parent does not name is refused", alone,
         lambda b, e: None if isinstance(e, Exception) and "names no workflow of CR_0_NOBODY_NAMES_IT.md" in str(e) else "it was not refused")

    failed = sum(1 for _, why in results if why is not None)
    print(f"contract cases: {len(results)} run, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
