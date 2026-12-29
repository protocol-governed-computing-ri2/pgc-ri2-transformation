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
| `CR_<n>_TRANSLATION_<DOMAIN>.yaml` | The package: each element (`doc/CHANGE_REQUESTS.md`), keyed by its permanent name, with the clauses it rests on | The worker, reviewed by the owner |
| `diagrams/` | Pictures drawn from the package | `draw_diagrams.py` |

A child's file takes its workflow's name, so `workflow.register_contact` has the child
`CR_0_REGISTER_CONTACT.md`. The files sort by change, then by workflow. The parent's workflow
table gives the delivery order, and names each workflow that has a child in this change. The tools
refuse a child the table leaves out, because it would bind nothing.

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

The translation holds the package that `doc/CHANGE_REQUESTS.md` describes. Write it in the short form of
`TRANSLATION_FORM.md`: say once what the operations share, and give each operation only what is its own. Each
element is keyed by its permanent name, and says in `rests_on` which clauses it rests on beside its own. The
name's kind maps to the package kind:

| Element kind | Package kind | Element kind | Package kind |
| --- | --- | --- | --- |
| `profile` | domain profile answer | `workflow` | workflow card |
| `actor` | actor | `computation` | computation |
| `term` | term | `effect` | effect written out |
| `subdomain` | subdomain | `outside_service` | outside system |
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
| `translation_to_package.py full <parent> <transformation>` | Prints the translation in full, for a person who wants to read every line |
| `draw_diagrams.py <parent> <transformation>` | Draws the diagrams |
| `package_to_ledger.py <parent> <transformation>` | Projects the ledger, the decision log and the case requests |
| `package_to_ledger.py <parent> <transformation> --approve <owner>` | Records the owner's approval |

## Domain modeling rules

The owner accepted these rules in D-79. D-77 and D-78 settled MR-17, MR-19, MR-20 and MR-23.

These rules find a domain's workflows, put them in order and pick the genesis workflow. Each later
workflow builds on the snapshot that the earlier ones leave. The rules rest on D-3 to D-7:

- the workflow is the unit of change;
- workflows connect only through events;
- genesis is the domain profile and its genesis workflow together.

Each rule has an id, `MR-n`, and keeps it for good.

### What one workflow needs from another

Workflow A **needs** workflow B when A can run, or be useful, only after B exists.

| Rule | Need | Example |
| --- | --- | --- |
| MR-1 | **A value the user must first be shown.** The user learns the input only from another workflow's answer | Open message needs a message id. Only list inbox shows one |
| MR-2 | **A record.** The workflow reads or changes a record that another workflow creates | Change a profile needs the account that registration creates |
| MR-3 | **A state.** The workflow moves a record out of a state that another workflow puts it in | Approve needs an application that submit puts in "submitted" |
| MR-4 | **An event.** The workflow starts from another workflow's event | Notify the sender starts from "message delivered" |
| MR-5 | **An actor.** The workflow serves an actor whom another workflow admits | Sign in needs a person whom registration admits |

An input the user already knows, such as the address to write to, needs no other workflow.

### Finding the workflows

The analyst runs every sweep below. The workflow list is complete when every sweep turns up only
workflows already on it. The owner confirms each workflow found, or rules it out of scope and gives
the reason.

| Rule | Sweep | It finds |
| --- | --- | --- |
| MR-6 | **Walk each actor's journey,** from first contact to leaving. Each step where the actor asks the service for something is an intent | The workflows people start |
| MR-7 | **Trace every input to its source** (MR-1). An input whose value comes from no workflow's answer marks a missing workflow | The chicken-and-egg gaps |
| MR-8 | **Walk each record's lifecycle.** A workflow creates every record. A workflow or a timer makes every transition. Every state except a final one has a way out | Create, change and close workflows |
| MR-9 | **Ask who hears each event.** Each listener is a workflow (MR-4). Every workflow announces one event (MR-19). An event with no listener yet waits for one | The follow-on workflows |
| MR-10 | **Give each waiting state a clock,** or record how long it waits as an open question | The workflows that time starts |
| MR-11 | **For each refusal a user can fix, name the remedy,** or record that there is none | Correct, retry and appeal workflows |
| MR-12 | **Ask what staff do:** review the trail, correct a record, answer a request to be forgotten | The staff workflows |

### Putting them in order

| Rule | Order |
| --- | --- |
| MR-13 | **Each workflow comes after every workflow it needs** (MR-1 to MR-5). The needs form a graph without loops. A loop marks a type-3 coupling: the checker refuses it, and the analyst rewrites it as type-2 workflows that events connect (D-4) |
| MR-14 | **When several workflows are ready, the one that the most workflows need goes first.** The count includes needs that pass through other workflows |
| MR-15 | **On a tie, the actor's journey decides.** The step the actor takes first goes first |
| MR-16 | **On a further tie, a workflow that only reads goes before one that changes a record.** A change the user can undo goes before a permanent one |
| MR-17 | **On a final tie, the owner decides,** and the record gives the reason |

### The genesis workflow

| Rule | Genesis |
| --- | --- |
| MR-18 | **Genesis is the first workflow in the order** (MR-13 to MR-17). It therefore needs nothing, and the most workflows depend on it |
| MR-19 | **Genesis is type-1** (D-7). It has one trigger and makes one all-or-nothing change. Like every workflow, it announces exactly one event, on success (D-77). The event leaves out personal details, and the activity trail keeps the audit (D-19) |
| MR-20 | **Genesis brings what its dependents need** (D-78): the record they read or change, the value they are shown, or the actor they serve. In a domain that keeps records, genesis creates the root record (D-7). A domain without records skips this step |

### Every later workflow

| Rule | A later change |
| --- | --- |
| MR-21 | **Each change adds one workflow** (D-3). It builds on the snapshot that the earlier changes leave |
| MR-22 | **A change uses only what earlier snapshots declare and what it declares itself:** a new record, actor, term or event |
| MR-23 | **A change needs only workflows that come earlier** in the order |
| MR-24 | **A change declares its sister workflows,** the ones that events connect to it. It changes only its own workflow and those sisters (D-5) |
| MR-25 | **The machine expands a type-2 workflow into type-1 units** before construction (D-4). MR-13 to MR-17 place each unit in the order, and events connect the units |

### Webmail, worked

| Workflow | Needs | Needed by |
| --- | --- | --- |
| `DBWF_LIST_INBOX`, announces `inbox listed` | Nothing | Open message, mark message (MR-1: the message id) |
| `DBWF_OPEN_MESSAGE`, announces `message opened` | List inbox (MR-1) | Nothing |
| `DBWF_MARK_MESSAGE`, announces `message marked` | List inbox (MR-1) | Nothing |
| `DBWF_SEND_MESSAGE`, announces `message sent` | Nothing: the user knows the address | Nothing |

- **Ready first:** list inbox and send message. Both need nothing.
- **MR-14 picks list inbox:** two workflows need it, and none needs send message.
  **Genesis: `DBWF_LIST_INBOX`.**
- **Then:** open, mark and send are all ready. No workflow needs any of the three, so MR-14 ties
  them.
- **MR-15 puts open before mark,** because a user reads a message before marking it. Sending is a
  journey of its own.
- **MR-16 settles the rest:** open only reads, the user can undo a mark, and a sent message is
  permanent.
- **Each is type-1** (D-77), with its own event.
- **Order:** `CR_0` lists the inbox. `CR_1` opens, marks and sends a message.
