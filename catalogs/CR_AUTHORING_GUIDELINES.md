# CR authoring guidelines

A change request states what a domain must do, in contracts its owner reads and approves. The
machine reads the same contracts, so the owner sees what the machine understood before approving
it. The same inputs then always rebuild the same ledger, without anyone reading the contracts again.

## The files of a change

A change `CR_<n>` of a domain sits in `<domain>/dossier/change_requests/cr_<n>/`:

| File | Holds | Written by |
| --- | --- | --- |
| `CR_<n>_PARENT_<DOMAIN>.md` | The parent: shared facts, actors, workflows, records, privacy and the rules for every workflow. Start from [the parent template](CR_PARENT_TEMPLATE.md) | The owner, with a worker |
| `CR_<n>_<WORKFLOW>.md` | One child per workflow: its entries, refusals, steps, ends and cases. Start from [the child template](CR_CHILD_TEMPLATE.md) | The owner, with a worker |
| `CR_<n>_TRANSLATION_<DOMAIN>.yaml` | The package: each element of design 4b, keyed by its permanent name, with the clauses it rests on | The worker, reviewed by the owner |
| `diagrams/` | Pictures drawn from the package | `draw_diagrams.py` |

A child's file takes its workflow's name, so `workflow.register_contact` has the child
`CR_0_REGISTER_CONTACT.md`. The files sort by change, then by workflow. The parent's workflow
table gives the delivery order.

The parent owns shared facts and permissions. The child owns the steps, messages and outcomes of
one workflow. Define each fact once. If the parent defines `term.collatz_step`, the child says
“take one Collatz step” and says when to stop. If the parent names who may register, the child
gives the message for denied permission.

Write the workflow the others depend on first. Review each child against the same parent. Resolve
missing decisions and conflicting cases before approval.

## Later changes

A new requirement goes into the next change, `CR_<n+1>`, which holds only what it changes. An
owner may fold a later change into an earlier one in place only while no instance has published
a release built from either. Once an instance publishes a release, its change requests stay as
they are, and every new requirement goes into a later change. A store that ran a published
release then upgrades along the same chain that built it.

## What the owner approves

**Above `## Authoritative`** stand only the title, the `## Non-authoritative` heading and quoted
notes. Use them for motivation, links and future ideas. A note binds nothing, and editing it
leaves the approval unchanged.

**From `## Authoritative` to the end** stand only headings, numbered paragraphs and tables.
Headings, column names, names, row order, exact messages and expected results all bind. Start
numbered paragraphs and table rows at the left margin, and indent a paragraph's continuation
lines. Keep each table row on one line, and avoid literal pipes inside cells. Remove every prompt
before review.

Use the smallest set of cases that tells the intended rule from a plausible mistake. For example,
a start of 2 with a budget of 1 must finish with `2, 1`. This case catches a budget check that runs
before the success check. A case names the rule it expects to refuse it. Add a retry or a failed
write when it changes what someone sees or what the service keeps.

The owner approves the change by its approval digest: what binds in every contract from `CR_0` to
`CR_<n>`, and the package they compose to. `package_to_ledger.py --digest` prints it, and
`--approve <owner>` records it in the dossier's manifest. The build refuses a change whose
contracts or translation changed after approval.

## Permanent names

Every binding clause carries a permanent name. A numbered paragraph starts with it, followed by
` · `. A table row holds it in its `Name` column. A table keyed by a `Field` column names each row
by its field instead. The owner finds a requirement by its name, and every tool traces it by that
name: from the clause, through the translation and the ledger, to the sealed artifact and the case
evidence. Positions and headings change freely.

### Form

A name is `<kind>.<idea>`. The idea is lowercase snake case of at most 40 characters, starting with
a letter. It names the business idea, not the wording: `rule.positive_start`, never
`rule.enter_a_positive_integer`.

| Kind | Names | Where it stands |
| --- | --- | --- |
| `purpose`, `scope`, `policy`, `privacy` | A statement of the domain | A paragraph or row of the parent |
| `term`, `actor`, `workflow`, `event`, `transition`, `setting` | A defined thing | A row of the parent |
| `input`, `step` | A statement of one workflow | A paragraph of a child |
| `rule`, `branch`, `end`, `case` | A refusal, a decision, an outcome or a case of one workflow | A row of a child |
| `testing` | How the cases read | A paragraph of the parent or a child |

A field takes its key as its name, such as `first_name`. In the parent's record table the record
qualifies it, as in `record.contact.first_name`.

A parent's names are unique in the domain. A child's names are unique in its workflow, and the
tools qualify them with it: `register_contact/rule.permission`. Every child may therefore have its
own `rule.permission` and `case.unnamed_caller`. Across domains the tools add the domain, as in
`web_contacts::register_contact/rule.permission`.

### Keeping a name permanent

1. **The worker proposes a name at first review, and the owner approves it** with the contract.
   The reader refuses a name used twice in its scope.
2. **A requirement keeps its name** while the idea in the name stays true. A new title, new
   wording, a new message or a new position keeps the name. Each change to binding text still
   needs fresh approval.
3. **Row order is the evaluation order.** Inserting a refusal ahead of `rule.positive_start`
   moves it down a place and keeps its name. Every case that names it still finds it, and the owner
   review shows the new order.
4. **A new requirement takes a new name.** A removed requirement retires its name for good. A
   later change records the retirement and any successor.

## The translation

The translation holds the package of design 4b. Each element is keyed by its permanent name and
gives `kind`, `title`, `from`, `feeds`, `label`, `since` and `value`, in that order. `from` lists the
clauses the element rests on. The name's kind maps to design 4b's kind:

| Element kind | Design 4b | Element kind | Design 4b |
| --- | --- | --- | --- |
| `profile` | domain profile answer | `workflow` | workflow card |
| `actor` | actor | `computation` | computation |
| `term` | term | `effect` | effect written out |
| `subdomain` | subdomain | `outside_service` | outside service |
| `record` | record | `service` | service contract |
| `link` | link | `request` | request record |
| `lifecycle` | lifecycle of one record | `rule` | rule |
| `event` | event | `table` | value or decision table |
| `listener` | listener | `case` | run case |
| `deadline` | deadline | `binding` | binding |

An element of one workflow takes that workflow's prefix, as in `register_contact/rule.valid_names`
or `register_contact/case.wants_wallet`. An element a clause defines takes the clause's name, so
`actor.person` is both the row and the element. One clause may feed several elements.

A run case names the record an earlier case created as `@<workflow>/case.<idea>`, and lists that
case in `after`.

`package_to_ledger.py` refuses a translation with an untranslated clause, an element that rests on
a clause no contract holds, or a domain name that disagrees with `profile.domain`.

## The tools

| Command | Does |
| --- | --- |
| `contract.py <parent>` | Reads the contracts and lists every clause by name |
| `contract.py <parent> --review` | Prints the owner review: each workflow's refusals in order, its ends and its cases |
| `check_cr.py <parent> <RI-2 root> <out>` | Checks the package and writes the check report |
| `draw_diagrams.py <parent> <transformation>` | Draws the diagrams |
| `package_to_ledger.py <parent> <transformation>` | Projects the ledger, the decision log and the case requests |
| `package_to_ledger.py <parent> <transformation> --approve <owner>` | Records the owner's approval |
