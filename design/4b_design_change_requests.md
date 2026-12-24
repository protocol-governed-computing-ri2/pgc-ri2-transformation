# Design 4b — Change Requests

Every change follows this format. The owner accepted it in D-20 and revised it in D-56, D-58 and
D-68. `web_wallet`'s `dossier/change_requests/cr_0/` is the reference change.

A change has one specification document: its CR. The owner writes the prose. The worker numbers
the lines, resolves unclear points with the owner, and writes each YAML block under the relevant
lines. One tool collects the blocks into a YAML package. Another tool projects the package into
RI-2's domain ledger. RI-2 builds from the ledger.

```text
dossier/change_requests/cr_<n>/CR_<n>_REQUEST_<DOMAIN>.md  the source: prose, numbered lines, and the package's YAML blocks
dossier/change_requests/cr_<n>/diagrams/                     diagrams and tables, drawn from the package, committed (D-20)
dossier/change_requests/cr_<n>/package.yaml                  the single YAML package, generated, ignored by git (D-58)
dossier/change_requests/cr_<n>/carry/                        the check report and the projection it compares, ignored by git
dossier/CR_<n>_FULL_DOMAIN_LEDGER_<DOMAIN>.md                the projected ledger, committed
dossier/DOMAIN_DECISIONS_<DOMAIN>.md                         the projected decision log, committed
verification/CASE_REQUESTS_<DOMAIN>.md                       the projected case requests, committed
```

## 1. What RI-2 fixes

The package must project into RI-2's ledger with no judgment, so the format starts from what RI-2
reads: `catalogs/DOMAIN_LEDGER_TEMPLATE.md`, `catalogs/DOMAIN_LEDGER_LAWS.md` and
`tools/ledger/check_ledger.py`.

- **RI-2's domain ledger groups its questions by kind:** P (problem), B (boundary), O (operations),
  C (records and components), M (asked by the machine), T (terms) and X (open items). Each answer is a YAML
  list, and names only the fields its question asks.
- **The YAML is RI-2's subset:** block mappings and lists, flow `[...]` and `{...}`, quoted strings,
  `>-` folded text, `~`, whole numbers, `true` and `false`. Keys may contain spaces, and hold no
  apostrophe, quote mark, colon, `#`, bracket or brace. The tools read it with RI-2's own reader.
- **The decision log holds one entry for each answer item,** keyed by its digest, with an origin
  and who confirmed it. A list answer also gets one entry for the whole list, since RI-2's profile
  cites B-3 and C-5 whole; an empty list gets only that one.
- **The laws judge answers across questions,** and the kind contracts judge each artifact.

## 2. The CR and its elements

**Every line has a number.** `number_lines.py` writes `Q<n>.<m>` at the start of each paragraph, list item
and table row under a question, and each line keeps its number for good (D-56). A `Clarify` table under a line holds a
worker's proposal or question until the owner answers it in place (D-63).

**Every element is one entry of a YAML block, under the line it rests on** (D-68). A block may hold
several elements. Each element gives exactly these keys, in this order:

```yaml
RC-3:
  kind: record
  title: "An issued handle"
  from: [Q6.40, Q4.13]
  feeds: [C-1]
  label: decision
  since: CR_0
  value:
    state: issued handle
    identity: [names part, number]
    same_when: exactly
    fields:
      names part: {type: text, role: identity, required: true, changes: never}
      number: {type: whole_number, role: identity, required: true, numbered_within: [names part], changes: never}
      stage: {type: text, role: lifecycle, required: true}
    written_by: [register new user]
```

| Key | Holds |
| --- | --- |
| `kind` | The element's kind (§3) |
| `title` | A short name for people |
| `from` | The CR's lines the element rests on, or `header` for the CR's header table |
| `feeds` | The RI-2 questions its value goes to. `[]` marks a package-only element (§6) |
| `label` | `decision`, `accepted default`, `popular choice` or `platform constraint` (§7) |
| `since` | The change that added it, `CR_<n>` |
| `value` | Its answer, in the shape `CR_SCHEMA.md` gives for its kind |

An element keeps its id for good, and a retired id stays retired. The owner writes the prose around
the blocks, and every normative statement sits in a block.

**A later CR holds only what it changes** (D57). For `n` above 0, `CR_<n>` gives each new element
a new id and `since: CR_<n>`. To change an element, restate the whole element under its id and keep
its `since` unchanged. An omitted element stays unchanged. Its `from` field names lines in the CR
that holds it. The tools prefix each line with that CR, as in `CR_1:Q4.2`. They compose `CR_0`
through `CR_<n>` in order and merge elements by id into the full package. The tools alone write the
full package. The owner signs each CR, and reads it beside the full package.

## 3. Kinds and ids

| Id | Kind | Feeds |
| --- | --- | --- |
| `DN-n` | domain profile answer | P-1, P-2, P-4, P-5, B-1, B-2, B-3, B-8, or `[]` |
| `AC-n` | actor | B-4 |
| `TM-n` | term | T-1 |
| `SD-n` | subdomain: a part of the domain that owns its own records | B-7. Each `RC`, `LK` and `WF` then names its `subdomain` |
| `RC-n` | record | C-1, merged with its lifecycle |
| `LK-n` | link | C-4 |
| `LC-n` | lifecycle of one record | C-1, merged with its record |
| `EV-n` | event | O-4 |
| `LS-n` | listener: the workflow an event starts, how the event fills its inputs, the states a join waits for, and the standing policy that lets it | O-6 |
| `DL-n` | deadline: the workflow time starts, the record and the state it waits in, the seconds, and the standing policy that lets it | O-7 |
| `WF-n` | workflow card | O-1, B-5, B-6, P-3 |
| `CP-n` | computation | C-2 |
| `EF-n` | effect written out and never read back | C-3 |
| `OS-n` | outside service reached | C-6 |
| `RQ-n` | request record | C-5 |
| `RU-n` | rule | O-2, or `[]` for a rule RI-2 cannot hold yet |
| `VL-n` | value or decision table | O-3, or `[]` |
| `RN-n` | run case | O-5 |
| `BD-n` | binding: where each component runs on the platform | M-1 |

## 4. Rules of form

`check_cr.py` enforces each rule but the last two.

- **A workflow announces exactly one event, on success** (D-77). The event carries only fields that
  stay for the record's whole life, and the activity trail keeps the audit.
- **A workflow's success outcome takes its event's name.**
- **An event's `heard_by` names exactly the workflows its `LS` elements start.** An `LS` element
  names the workflow's operation and the event, fills each input from what the event carries, and
  gives the `reason` the domain lets the event start it. The `LS` element is the standing
  policy that authorizes the run.
- **A deadline names a workflow card and a record.** A `DL` element names the workflow's operation,
  the record, the state it waits in and the seconds `after`, and gives the `reason`. The workflow
  changes that record, and the run takes only the record that waited.
- **A DN element records a decision; an RU element states a condition** in `holds`, with an
  `applies_to` or an `enforced_by`.
- **A field that is erased is optional on its record.** The intent requires it as an input instead.
- **A refusal is named `refused`, or `refused, …`** for a value already in use.
- **Each Q10 example is one run case's line.** An example that runs in a later change has a
  package-only run case that names the change in `runs_from`.
- **Every check refuses a run case.** Each rule and each authorization refuses one case and passes
  another, as RI-2's coverage law asks. An authorization admits by `actor.name != ''` and gives
  `refuses_with`.
- **In a domain that remembers nothing, a case with a `given` runs against a planted defect,** as
  RI-2 does: the computation's planted component gives the outcome, and the rules do not stop it.
- **A run case that starts from records names them in `after`:** the run cases whose requests make
  them, in order. Each actor names a `sample_name`, the caller in run cases.
- **A run case names in `delivers` what its own events start:** the outcome of each run, in order,
  or `[]` when a join takes no step. A transition that only a listener takes counts as run when a
  case delivers it.
- **A block that rests on the owner's own answer carries `decision`** (D-57). The worker's own words
  take `accepted default`.
- **Each kind's fields and values are in `CR_SCHEMA.md`,** which `template_to_schema.py` draws from
  RI-2. A worker reads the schema alone.

## 5. From the package to RI-2's questions

| RI-2 question | Package source |
| --- | --- |
| P-1, P-2, P-4, P-5, B-1, B-2, B-3 | `DN` elements |
| P-3 interface, B-5 authorization, B-6 public operation, O-1 operation | Each `WF` card |
| B-4 actor | `AC` elements |
| B-7 subdomain | `SD` elements, or `[]` for a domain that is one subdomain |
| O-2 rule | `RU` elements that apply to an operation |
| O-3 table | `VL` elements that a rule looks up |
| O-4 announces | `EV` elements |
| O-6 listens | `LS` elements |
| O-7 waits | `DL` elements |
| O-5 case | `RN` elements; `package_to_ledger.py` also restates them as `CASE_REQUESTS_<DOMAIN>.md` |
| C-1 state | Each `RC` element merged with its `LC` element |
| C-2 computation, C-3 effect, C-4 link, C-5 request record, C-6 outside | `CP`, `EF`, `LK`, `RQ`, `OS` |
| M-1 binding | `BD` elements |
| T-1 terms | `TM` elements |
| X-1, X-2, X-3 | Always `[]` |

**The projection is a pure function.** It gathers the elements that feed each question, in id order,
drops every key the question does not ask, and writes each answer in one canonical form. The same
CR always gives the same bytes.

## 6. Package-only content

An element with `feeds: []` stays normative in the package, and the check report lists it.

| Content | Becomes an RI-2 question when |
| --- | --- |
| Clocks, such as the confirmation period and the retention period | RI-2 adds time |
| Change governance, privacy and evidence decisions | The standard's `v2` names them |
| A field's `changes` and `erased_when` | A later change needs RI-2 to enforce them. A workflow states an erasure RI-2 enforces in its `affects`, as `erases` (D103) |
| The workflow type, sister workflows, and what is saved together | Type-2 expansion is built |

## 7. Labels and the decision log

| Label | RI-2 origin |
| --- | --- |
| `decision` | `designer_supplied` |
| `accepted default` | `designer_confirmed_translation` |
| `popular choice` | `designer_confirmed_translation` |
| `platform constraint` | `pgc_constraint` |

Each answer item takes one origin. When elements merge into one item, such as a record and its
lifecycle, the item takes the label with the most owner involvement, and its `designer_said` names
every element and the CR lines it rests on. The entry for a whole list takes the label with
the most owner involvement among its items. An empty list takes `decision`: the owner signed a
CR that gives nothing for it.

## 8. The tools

| Step | Tool |
| --- | --- |
| Number the CR's lines | `number_lines.py` |
| Collect the elements, composed with the CRs before, into `package.yaml` | `cr_to_package.py` |
| Check the CR and package, project, and write the report | `check_cr.py` |
| Project into RI-2's ledger, decision log and case requests, and for a later CR its diff | `package_to_ledger.py` |
| Draw the diagrams | `draw_diagrams.py` |
| Draw `CR_SCHEMA.md` from RI-2 | `template_to_schema.py` |

The runbook, `pgc-ri2-transformation/doc/RUNBOOK.md` §9a, gives their commands.

## 9. Domain modeling rules

The owner accepted these rules in D-79. D-77 and D-78 settled MR-17, MR-19, MR-20 and MR-23.

These rules find a domain's workflows, put them in order and pick the genesis workflow. Each later
workflow builds on the snapshot that the earlier ones leave. The rules rest on D-3 to D-7:

- the workflow is the unit of change;
- workflows connect only through events;
- genesis is the DNP and its genesis workflow together.

Each rule has an id, `MR-n`, and keeps it for good.


### 9.1 What one workflow needs from another

Workflow A **needs** workflow B when A can run, or be useful, only after B exists.

| Rule | Need | Example |
| --- | --- | --- |
| MR-1 | **A value the user must first be shown.** The user learns the input only from another workflow's answer | Open message needs a message id. Only list inbox shows one |
| MR-2 | **A record.** The workflow reads or changes a record that another workflow creates | Change a profile needs the account that registration creates |
| MR-3 | **A state.** The workflow moves a record out of a state that another workflow puts it in | Approve needs an application that submit puts in "submitted" |
| MR-4 | **An event.** The workflow starts from another workflow's event | Notify the sender starts from "message delivered" |
| MR-5 | **An actor.** The workflow serves an actor whom another workflow admits | Sign in needs a person whom registration admits |

An input the user already knows, such as the address to write to, needs no other workflow.

### 9.2 Finding the workflows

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

### 9.3 Putting them in order

| Rule | Order |
| --- | --- |
| MR-13 | **Each workflow comes after every workflow it needs** (MR-1 to MR-5). The needs form a graph without loops. A loop marks a type-3 coupling: the checker refuses it, and the analyst rewrites it as type-2 workflows that events connect (D-4) |
| MR-14 | **When several workflows are ready, the one that the most workflows need goes first.** The count includes needs that pass through other workflows |
| MR-15 | **On a tie, the actor's journey decides.** The step the actor takes first goes first |
| MR-16 | **On a further tie, a workflow that only reads goes before one that changes a record.** A change the user can undo goes before a permanent one |
| MR-17 | **On a final tie, the owner decides,** and the record gives the reason |

### 9.4 The genesis workflow

| Rule | Genesis |
| --- | --- |
| MR-18 | **Genesis is the first workflow in the order** (MR-13 to MR-17). It therefore needs nothing, and the most workflows depend on it |
| MR-19 | **Genesis is type-1** (D-7). It has one trigger and makes one all-or-nothing change. Like every workflow, it announces exactly one event, on success (D-77). The event leaves out personal details, and the activity trail keeps the audit (D-19) |
| MR-20 | **Genesis brings what its dependents need** (D-78): the record they read or change, the value they are shown, or the actor they serve. In a domain that keeps records, genesis creates the root record (D-7). A domain without records skips this step |

### 9.5 Every later workflow

| Rule | A later change |
| --- | --- |
| MR-21 | **Each change adds one workflow** (D-3). It builds on the snapshot that the earlier changes leave |
| MR-22 | **A change uses only what earlier snapshots declare and what it declares itself:** a new record, actor, term or event |
| MR-23 | **A change needs only workflows that come earlier** in the order |
| MR-24 | **A change declares its sister workflows,** the ones that events connect to it. It changes only its own workflow and those sisters (D-5) |
| MR-25 | **The machine expands a type-2 workflow into type-1 units** before construction (D-4). MR-13 to MR-17 place each unit in the order, and events connect the units |

### 9.6 Webmail, worked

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
