"""Draw the specification package's block schema from RI-2's domain ledger template, its laws and
its kind definitions (D-33, fix i).

    python3 -I template_to_schema.py <RI-2 root> <out file>

An analyst writes a package from the CR, `doc/CHANGE_REQUESTS.md` and this schema,
and never reads RI-2. RI-2 stays the source of the rules: this tool reads them, and writes for each
block kind the RI-2 questions it feeds, each question's mark and allowed fields, the closed value
lists, the rule language and its pattern subset, and the laws that judge a ledger.

The same RI-2 always gives the same schema. It names the RI-2 files it read by their digests, so a
schema that has gone stale shows it. It exits 0, or 3 on a defect of its own.
"""
from __future__ import annotations

import hashlib
import importlib.util
import re
import sys
from pathlib import Path

FEEDS = {  # package kind -> the RI-2 questions its blocks feed (`doc/CHANGE_REQUESTS.md` §3, §5)
    "DN": ["P-1", "P-2", "P-4", "P-5", "B-1", "B-2", "B-3", "B-8"],
    "AC": ["B-4"], "TM": ["T-1"], "SD": ["B-7"], "SP": ["B-9"], "DS": ["B-10"], "RC": ["C-1"], "LC": ["C-1"], "LK": ["C-4"], "EV": ["O-4"], "LS": ["O-6"], "DL": ["O-7"],
    "WF": ["O-1", "B-5", "B-6", "P-3"], "CP": ["C-2"], "EF": ["C-3"], "OS": ["C-6"], "SV": ["C-7"], "RQ": ["C-5"],
    "RU": ["O-2"], "VL": ["O-3"], "RN": ["O-5"], "BD": ["M-1"],
}
CONTRACTS = ("PPKD_RECORD_TYPE", "PPKD_RELATION_TYPE", "PPKD_ATOMIC_WORKFLOW", "PPKD_COMPONENT_CONTRACT",
             "PPKD_TRANSFORM", "PPKD_SIDE_EFFECT", "PPKD_SERVICE_CONTRACT")
# Each closed list a package answer must use: (where in the package, contract, key, how the package
# spells it). The values are drawn from the kind definition, so a change in RI-2 shows here (D-36, fix a).
CLOSED = [
    ("A C-1 field's `type`", "PPKD_RECORD_TYPE", "type", "as listed, with the underscore: `whole_number`"),
    ("A C-1 field's `role`", "PPKD_RECORD_TYPE", "role", "as listed"),
    ("A C-1 field's `unique_within`", "PPKD_RECORD_TYPE", "unique_within", "UNIQUE"),  # drawn from model_view.unique_scope
    ("A C-4 link's `cardinality`", "PPKD_RELATION_TYPE", "cardinality", "with spaces: `one to many`"),
    ("A C-4 link's `when_from_goes` and `when_to_goes`", "PPKD_RELATION_TYPE", "when_from_goes",
     "with spaces: `ends the link`"),
    ("An O-1 `affects` entry for a link: `link`", "PPKD_ATOMIC_WORKFLOW", "link", "as listed, beside its `change`"),
    ("A B-6 `result_classes` value", "PPKD_ATOMIC_WORKFLOW", "result_class", "as listed"),
]
# How RI-2 reads a package's answers, where no closed list says it. Each fact names the RI-2 file it
# comes from, whose digest the schema's header gives, so a stale fact shows (D-36, fix a).
FACTS = [
    ("Names", "`tools/lib/ledger.py`",
     "Every operation input, P-3 entry, run-case request entry, C-2 `from` entry and C-3 written field "
     "is a term that T-1 defines. Every outcome a run case, B-6 or C-3 names is one O-1 declares."),
    ("Identity", "`tools/lib/model_view.py`",
     "A C-1 `identity` is a list of the record's field names, or words that say `the service assigns` it."),
    ("What a rule reads", "`tools/lib/ledger.py`",
     "A rule reads only the inputs of the operation it `applies_to`, each by its name with every space "
     "written as `_`: `last name` is `last_name`. It reads no record, no O-3 table and no clock. A limit "
     "a rule checks is written into the rule; a VL block keeps the business's view of it."),
    ("The order of the checks", "`tools/lanes/ledger_to_run_cases.py`",
     "The runtime checks a request in this order: the facts about the caller, the role, the caller's "
     "account, the records the request names, the separations of B-9, then the operation's rules in the "
     "order O-2 lists them, which is the order of the RU ids. A guard comes last. It stops at the first "
     "check that fails."),
    ("What a refusal is called", "`tools/lanes/ledger_to_run_cases.py`, `tools/lanes/ledger_to_behavior.py`",
     "A request that the authorization or a rule stops ends in the outcome `refused`, and shows the "
     "rule's `refuses_with`. So every operation with a rule declares `refused`, and a run case a rule "
     "stops says `then: refused`. An outcome whose name starts with `refused` is a failure; every other "
     "outcome is a success. An outcome that `refuses` a value already in use starts `refused, `."),
    ("Computations", "`tools/lib/ledger.py`, `tools/lib/model_view.py`",
     "A C-2 `value` is a list of the values it gives, and `types` gives each one's type. `by` names the "
     "computation. An operation's `works_out` names a C-2 `by`; its `ends` names each C-2 outcome once, "
     "with at least one `goes on`; and every C-2 `from` entry is one of the operation's inputs."),
    ("Changes an operation makes", "`tools/lib/ledger.py`",
     "An O-1 `affects` entry for a record gives `change`, and `to`, with `from` once the record exists. "
     "A change that leaves several states lists them all in `from`, and C-1 declares a transition from each. "
     "A change to every record of one owner names in `every` the field that holds the owner. "
     "`copies` names each field that takes its value from an input. In a change to one record, a field "
     "also takes the value of another field of that record, when no input has its name: the run reads that "
     "field first, under the operation's own `guard`. `erases` then empties it. "
     "An entry for a link gives `change` and `link`."),
    ("Time", "`doc/DECISIONS.md` D23, `KIND_DEFINITION/PPKD_SIDE_EFFECT.md`",
     "No run reads a clock: each log entry carries its position in the log. A time enters only through a "
     "side effect that declares it `captures` the clock."),
    ("Who may call", "`tools/lanes/ledger_to_behavior.py`, `tools/lanes/ledger_to_run_cases.py`",
     "Every authorization gives its `actors` and `refuses_with`, the message a caller it refuses sees. "
     "A person or a role commands the operation, and `needs` lists the facts about the caller that the "
     "platform must have proved. A member never commands one: an O-6 answer names the request or the "
     "reply by which it starts the operation, and the authorization then gives no `needs`."),
    ("A caller's own record", "`KIND_DEFINITION/PPKD_ATOMIC_WORKFLOW.md`",
     "A record is about a person when a field with `names_principal` holds their name or reference, or "
     "when its `object_owner`'s record does. Construction refuses an operation that a role may command and "
     "that changes such a record, until one B-9 answer says whether the role's holder may act on their own. "
     "A field with `awaits_proof` holds a name a person asked for and has not proved yet, so it makes no "
     "record their own. Only a `guard` may compare it with the caller."),
    ("A protected value", "`PLATFORM_CONSTITUTION/PPCN_MODEL_RULES.md`",
     "A C-1 field with `protected` reaches an actor only by a B-10 answer. Construction requires the mark on "
     "each field that names a person, that awaits their proof or that an operation erases. It then refuses each operation that shows "
     "a marked field to an actor, or tells an actor that a marked value is in use, until a B-10 answer says "
     "so. `themselves` covers only what a guard, or the caller's own account, limits to the caller."),
    ("A guard on a create", "`KIND_DEFINITION/PPKD_ATOMIC_WORKFLOW.md`",
     "A create's `guard` may compare the caller with a field the new record takes, as in "
     "`contact.current_email == actor.name`. It runs before the search for a value in use, so its refusal "
     "says nothing about anybody else's value."),
    ("Every check is shown", "`tools/lanes/ledger_to_run_cases.py`",
     "RI-2's coverage law: over the run cases that feed O-5, each rule and each authorization refuses "
     "some case and passes another, and removing it changes some case. `check_cr.py` applies it."),
    ("Run cases that start from records", "`tools/lanes/ledger_to_run_cases.py`",
     "RI-2 runs each case from an empty store. A case that starts from records names, in `after`, the "
     "run cases whose requests make them, in order, and each ends in its operation's one success "
     "outcome. The actor block names, in `sample_name`, the person who calls in run cases. Both keys "
     "stay in the package: `package_to_ledger.py` restates the cases as the requests RI-2 runs."),
    ("Matching forms", "`tools/lib/ledger.py`",
     "`same_when` cannot say \"spaces at either end and letter case\" alone. The nearest is `ignoring "
     "case and repeated spaces`; a package that uses it for that reason labels the block `platform "
     "constraint`."),
]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def section(text: str, heading: str) -> str:
    m = re.search(rf"^### [\d.]+ {re.escape(heading)}\n(.*?)(?=^##|\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else ""


def laws_of(contract: Path) -> list[str]:
    """Each condition's message in a kind definition, as words: the string parts of its `says`."""
    out = []
    for says in re.findall(r"^\s+says: '(.*)'$", contract.read_text(), re.M):
        parts = re.findall(r'"([^"]*)"', says)
        text = " … ".join(p.strip() for p in parts if p.strip())
        if text and text not in out:
            out.append(text)
    return out


# Each answer shape an analyst writes, shown by a worked example drawn from a domain ledger RI-2
# already builds (D-39, fix c): (question, key or None for the whole answer, what it shows, a test the
# example must pass). The first ledger, in name order, whose answer passes gives the example.
SHAPES = [
    ("O-1", "inputs", "an operation's inputs, each with `type` and `required`", lambda v: isinstance(v, dict) and bool(v)),
    ("O-1", "affects", "a record an operation changes", lambda v: isinstance(v, dict) and bool(v)),
    ("O-1", "affects", "a link an operation changes, with `change` and `link`",
     lambda v: isinstance(v, dict) and any(isinstance(x, dict) and "link" in x for x in v.values())),
    ("O-1", "refuses", "an outcome that refuses a value already in use, and what it names", None),
    ("O-1", "ends", "how a computation's outcomes end the operation", None),
    ("O-5", "given", "a run case's starting state", None),
    ("O-5", "request", "a run case's request", lambda v: isinstance(v, dict) and bool(v)),
    ("O-5", "shows", "what a run case shows; a refused case shows its rule's message under `message`",
     lambda v: isinstance(v, dict) and "message" in v),
    ("B-4", "trusts", "what a method of identification takes on trust", None),
    ("B-5", "needs", "the facts an operation needs about its caller", lambda v: isinstance(v, list) and bool(v)),
    ("B-9", "roles", "roles nobody holds together", None),
    ("B-9", "operations", "the operations one answer about a holder's own record covers", None),
    ("B-10", "classes", "the protected classes one actor may see", None),
    ("B-10", "outcome", "an outcome that reveals a protected value in use", None),
    ("B-6", "result_classes", "each outcome's result class", None),
    ("B-6", "says", "the sentence an outcome shows", None),
    ("B-2", None, "whether the domain is an authority, or a concern of one", None),
    ("C-1", "identity", "a record's identity, assigned by the service", lambda v: isinstance(v, str)),
    ("C-1", "identity", "a record's identity, as a list of its fields", lambda v: isinstance(v, list)),
    ("C-1", "lifecycle", "a lifecycle; a creation transition leaves `from` out",
     lambda v: isinstance(v, dict) and any(isinstance(t, dict) and "from" not in t for t in v.get("transitions") or [])),
    ("C-2", "value", "the values a computation gives", None),
]


def shape_examples(ledger, project, domains: Path) -> tuple[list[str], list[Path]]:
    """One worked example of each answer shape, from the domain ledgers the regression builds."""
    # each domain's full ledgers, in the order its dossier's manifest lists them (D62)
    manifest = load("ri2_manifest", Path(__file__).resolve().parent.parent / "lib" / "manifest.py")
    ledgers = [d / "dossier" / c["ledger"] for d in sorted(p.parent.parent for p in domains.glob("*/dossier/MANIFEST_*.yaml"))
               for c in manifest.read(d / "dossier")["changes"] if "_DOMAIN_LEDGER_" in c["ledger"]]
    read = {p: ledger.questions(p) for p in ledgers}
    lines, used = [], []
    for qid, key, what, test in SHAPES:
        found = None
        for path in ledgers:
            raw = read[path].get(qid, {}).get("raw")
            try:
                a = ledger.read_yaml(raw) if raw else None
            except ValueError:
                a = None
            items = [a] if key is None else (a if isinstance(a, list) else [])
            for item in items:
                if key is None and isinstance(item, dict) and item:
                    found = (path, item)
                elif isinstance(item, dict) and key in item and (test is None or test(item[key])):
                    found = (path, {key: item[key]})
                if found:
                    break
            if found:
                break
        if not found:
            lines += [f"- **{qid}{f' `{key}`' if key else ''}**, {what}: no RI-2 ledger answers it yet.", ""]
            continue
        path, example = found
        used.append(path) if path not in used else None
        domain = path.parent.parent.name
        lines += [f"- **{qid}{f' `{key}`' if key else ''}**, {what}. From `{domain}`:", "",
                  "  ```yaml", *["  " + l for l in project.yaml_text(example, ledger).rstrip().splitlines()], "  ```", ""]
    return lines, used


def closed_values(contract: Path, key: str) -> list[str]:
    """The values a kind definition allows for `key`: its first `key: {... values: [...]}` line."""
    m = re.search(rf"^\s+{re.escape(key)}: \{{[^\n]*values: \[([^\]]*)\]", contract.read_text(), re.M)
    return [v.strip() for v in m.group(1).split(",")] if m else []


def run(ri2: Path, out: Path) -> int:
    tr = ri2 / "pgc-ri2-transformation"
    ledger = load("ri2_ledger", tr / "tools" / "lib" / "ledger.py")
    template_path = tr / "catalogs" / "DOMAIN_LEDGER_TEMPLATE.md"
    laws_path = tr / "catalogs" / "DOMAIN_LEDGER_LAWS.md"
    cond_path = ri2 / "pgc-ri2-snapshot" / "SPECIFICATION.md"
    kc = ri2 / "pgc-ri2-platforms" / "registry" / "platform-policy" / "KIND_DEFINITION"
    template = ledger.questions(template_path)
    model_view = load("ri2_model_view", tr / "tools" / "lib" / "model_view.py")
    if model_view.unique_scope("the service", None) != "service" or model_view.unique_scope("holder", "holder") != "owner":
        raise ValueError("model_view.unique_scope no longer reads `the service` and the owner field; template_to_schema.py needs mending")
    unique = "`the service` for `service`; for `owner`, the name of the record's `object_owner` field"
    project = load("package_to_ledger", Path(__file__).resolve().parent / "package_to_ledger.py")
    examples, used = shape_examples(ledger, project, ri2 / "pgc-ri2-conformance")
    cond = cond_path.read_text()

    r = ["# CR Schema", "",
         "> Drawn by `template_to_schema.py` from RI-2. Do not edit: run it again when RI-2 changes. An analyst writes a",
         "> package from the CR, `doc/CHANGE_REQUESTS.md` and this schema, and never reads RI-2",
         "> (D-33).", "",
         "| RI-2 source | Digest |", "| --- | --- |",
         f"| `catalogs/DOMAIN_LEDGER_TEMPLATE.md` | `{digest(template_path)}` |",
         f"| `catalogs/DOMAIN_LEDGER_LAWS.md` | `{digest(laws_path)}` |",
         f"| `pgc-ri2-snapshot/SPECIFICATION.md` | `{digest(cond_path)}` |",
         f"| `doc/DECISIONS.md` | `{digest(tr / 'doc' / 'DECISIONS.md')}` |"]
    r += [f"| `pgc-ri2-conformance/{p.relative_to(ri2 / 'pgc-ri2-conformance')}` | `{digest(p)}` |" for p in used]
    r += [f"| `tools/{p}` | `{digest(tr / 'tools' / p)}` |" for p in
          ("lib/ledger.py", "lib/model_view.py", "lanes/ledger_to_run_cases.py", "lanes/ledger_to_behavior.py")]
    r += [f"| `KIND_DEFINITION/{c}.md` | `{digest(kc / f'{c}.md')}` |" for c in CONTRACTS if (kc / f"{c}.md").is_file()]
    r += ["", "## 1. Each block kind, and the RI-2 answers it gives", "",
          "A block's YAML holds the fields its question names. Any other key stays in the package, and the",
          "projection drops it. `many` means a list of items, `value` one mapping, `one` exactly one of the",
          "listed answers.", ""]
    for kind, qs in FEEDS.items():
        r.append(f"### {kind}")
        r.append("")
        for q in qs:
            t = template[q]
            r.append(f"- **{q} · {t['name']}** · `{t['mark']}`: {t['asks']}")
            r.append(f"  - {t['spec']}")
        r.append("")
    r += ["### Answered by no block", ""]
    used = {q for qs in FEEDS.values() for q in qs}
    r += [f"- **{q} · {t['name']}**: {t['asks']} The projection writes `[]`." for q, t in template.items() if q not in used]
    r += ["", "## 2. Closed values", "",
          "Each list is drawn from the kind definition named. Use one of its values, spelled as the last column says.", "",
          "| Answer | Values | Kind definition | Spelled |", "| --- | --- | --- | --- |",
          f"| `same_when`, how two identities compare | {', '.join(f'`{v}`' for v in ledger.SAME_WHEN)} | "
          f"`PPKD_RECORD_TYPE` | as listed |",
          f"| A C-2 `reads_only`, what a computation reads | {', '.join(f'`{v}`' for v in ledger.READS_ONLY)} | "
          f"`tools/lib/ledger.py` | as listed. The second makes the computation a side effect through the "
          f"platform's keyed-hash door, not a transform |",
          f"| A C-6 `reaches`, the outside system an operation reaches | {', '.join(f'`{v}`' for v in ledger.REACHES)} | "
          f"`tools/lib/ledger.py` | as listed |",
          f"| A B-4 `identified_by`, how the platform knows a caller | {', '.join(f'`{v}`' for v in ledger.METHODS)} | "
          f"`tools/lib/ledger.py` | as listed |",
          f"| A B-4 `proves` and a B-5 `needs`, the facts about a caller | {', '.join(f'`{v}`' for v in ledger.FACTS)} | "
          f"`tools/lib/ledger.py` | as listed |"]
    for where, contract, key, spelled in CLOSED:
        values = closed_values(kc / f"{contract}.md", key)
        if not values:
            raise ValueError(f"{contract} lists no values for {key}; template_to_schema.py needs mending")
        if spelled == "UNIQUE":
            spelled = unique
        r.append(f"| {where} | {', '.join(f'`{v}`' for v in values)} | `{contract}` | {spelled} |")
    r += ["",
          f"- **A C-1 field** holds only {', '.join(f'`{k}`' for k in project.C1_FIELD_KEYS)}.",
          "- **A lifecycle** holds `states`, `initial`, `final` and `transitions`, each `from`, `to` and `by`, the operation",
          "  that takes it. That operation's `affects` names the same `from` and `to`.",
          "", "### The shape of each answer", "",
          "A worked example of each shape, drawn from a domain ledger RI-2 builds. Write the same shape.", ""]
    r += examples
    r += ["## 3. How RI-2 reads the answers", "",
          "Facts no closed list states. Each names the RI-2 file it comes from.", "",
          "| Topic | Fact | Source |", "| --- | --- | --- |"]
    r += [f"| {topic} | {fact} | {src} |" for topic, src, fact in FACTS]
    r += ["", "## 4. The rule language", "",
          "Rules (`holds`, `when`) are written in RI-2's condition language. Its subset:", "",
          section(cond, "The subset"), "", "### The pattern subset", "", section(cond, "The pattern subset"), "",
          "## 5. The laws a projected ledger must meet", "",
          "### Across questions (`DOMAIN_LEDGER_LAWS.md`)", ""]
    table = re.search(r"^\| Law \|.*?(?=^\n|^## )", laws_path.read_text(), re.M | re.S)
    r.append(table.group(0).strip() if table else "")
    r += ["", "### On the artifacts the blocks become (kind definitions)", "",
          "Each line is the message RI-2 gives when the law breaks, with `…` where it names the element.", ""]
    for c in CONTRACTS:
        f = kc / f"{c}.md"
        if f.is_file():
            laws = laws_of(f)
            if laws:
                r.append(f"**{c}**")
                r.append("")
                r += [f"- {l}" for l in laws]
                r.append("")
    out.write_text("\n".join(r).rstrip() + "\n")
    print(f"wrote {out.name}: {len(FEEDS)} block kinds, {len(template)} RI-2 questions")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__.split("\n\n")[1])
        return 2
    try:
        return run(Path(argv[1]).expanduser().resolve(), Path(argv[2]).resolve())
    except Exception as e:  # noqa: BLE001 — a crash is the tool's defect
        print(f"refused: template_to_schema.py stopped on a defect of its own: {type(e).__name__}: {e}")
        return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv))
