# Change requests

A change request states what a domain must do, in contracts its owner reads and approves. The machine
reads the same contracts, so the owner sees what the machine understood before approving it. The same
inputs then always rebuild the same ledger.

`catalogs/CR_AUTHORING_GUIDELINES.md` tells an owner and a worker how to write one, beside a template for
the parent and one for a child. This document says how a change becomes a ledger.

```text
dossier/change_requests/cr_<n>/CR_<n>_PARENT_<DOMAIN>.md            shared facts, actors, workflows, records, privacy
dossier/change_requests/cr_<n>/CR_<n>_<WORKFLOW>.md                 one child per workflow
dossier/change_requests/cr_<n>/CR_<n>_TRANSLATION_<DOMAIN>.yaml     each element, with the clauses it rests on
dossier/change_requests/cr_<n>/diagrams/                            pictures drawn from the package
dossier/change_requests/cr_<n>/carry/                               the check report, ignored by git
dossier/CR_<n>_FULL_DOMAIN_LEDGER_<DOMAIN>.md                       the projected ledger
dossier/CR_<n>_DIFF_<DOMAIN>.md                                     the projected diff, from change 1 on
dossier/DOMAIN_DECISIONS_<DOMAIN>.md                                the projected decision log
verification/CASE_REQUESTS_<DOMAIN>.md                              the projected case requests
```

## 1. What RI-2 fixes

The package must project into RI-2's ledger with no judgment, so the format starts from what RI-2
reads: `catalogs/DOMAIN_LEDGER_TEMPLATE.md`, `catalogs/DOMAIN_LEDGER_LAWS.md` and
`tools/ledger/check_ledger.py`.

- **RI-2's domain ledger groups its questions by kind:** P (problem), B (boundary), O (operations),
  C (records and components), M (asked by the machine), T (terms) and X (open items). Each answer is a
  YAML list, and names only the fields its question asks.
- **The YAML is RI-2's subset:** block mappings and lists, flow `[...]` and `{...}`, quoted strings,
  `>-` folded text, `~`, whole numbers, `true` and `false`. Keys may contain spaces, and hold no
  apostrophe, quote mark, colon, `#`, bracket or brace.
- **The decision log holds one entry for each answer item,** keyed by its digest, with an origin
  and who confirmed it.
- **The laws judge answers across questions,** and the kind definitions judge each artifact.

## 2. Contracts and elements

**Every binding clause has a permanent name,** such as `register_contact/rule.permission`. The name
states the business idea, so a new title, new wording or a new position keeps it. A removed clause
retires its name for good.

**People write a translation in the short form** (`catalogs/TRANSLATION_FORM.md`, D208): what the
operations share once, and each operation with only what is its own. The tools read it as the package this
document describes, in which every element stands in full.

**Every element of the translation rests on named clauses.** In full, an element gives these keys, in this
order:

| Key | Holds |
| --- | --- |
| `kind` | The element's kind (§3) |
| `title` | A short name for people |
| `from` | The clauses the element rests on |
| `feeds` | The RI-2 questions its value goes to. `[]` marks a package-only element (§6) |
| `label` | `decision`, `accepted default`, `popular choice` or `platform constraint` (§7) |
| `since` | The change that added it, `CR_<n>` |
| `value` | Its answer, in the shape `CR_SCHEMA.md` gives for its kind |

The projection refuses a clause that no element translates, and an element that rests on a clause no
contract holds.

**A later change holds only what it changes** (D57). A clause or an element with a new name adds it. One
with an earlier name replaces it whole and keeps its place. The value `removed` takes it out. The tools
compose `CR_0` through `CR_<n>` in order, and they alone write the full package.

**The owner approves a digest.** It covers what binds in every contract from `CR_0` to `CR_<n>`, and the
package they compose to. The dossier's manifest records who approved it. The build refuses a missing
approval, and a change that differs from its approval.

## 3. The kinds of element

| Code | Element kind | Feeds |
| --- | --- | --- |
| `DN` | `profile`: a domain profile answer | P-1, P-2, P-4, P-5, B-1, B-2, B-3, B-8, or `[]` |
| `AC` | `actor`, with how the platform identifies them | B-4 |
| `TM` | `term` | T-1 |
| `SD` | `subdomain`: a part of the domain that owns its own records | B-7. Each record, link and workflow then names its subdomain |
| `SP` | `separation`: roles nobody holds together, or an operation a role's holder may or may not take on their own record | B-9 |
| `DS` | `disclosure`: who may learn a class of protected value, or an outcome that reveals one | B-10 |
| `RC` | `record` | C-1, merged with its lifecycle |
| `LK` | `link` | C-4 |
| `LC` | `lifecycle` of one record | C-1, merged with its record |
| `EV` | `event` | O-4 |
| `LS` | `listener`: the workflow an event, a request or a reply starts, how it fills the inputs, the states it waits for, the answer in every other state, and why the owner grants it | O-6 |
| `DL` | `deadline`: the workflow time starts, the record and the state it waits in, the seconds, and why the owner grants it | O-7 |
| `WF` | `workflow`: a workflow card | O-1, B-5, B-6, P-3 |
| `CP` | `computation` | C-2 |
| `EF` | `effect` written out and never read back | C-3 |
| `OS` | `outside_service`: an outside system the domain reaches | C-6 |
| `SV` | `service`: a request the domain serves for other members | C-7 |
| `RQ` | `request`: what the domain records about each request | C-5 |
| `RU` | `rule` | O-2, or `[]` for a rule RI-2 cannot hold yet |
| `VL` | `table`: a value or decision table | O-3, or `[]` |
| `RN` | `case`: a run case | O-5 |
| `BD` | `binding`: where each component runs on the platform | M-1 |

`CR_SCHEMA.md` gives each kind's fields under its code.

## 4. Rules of form

`check_cr.py` enforces each rule but the last two.

- **A workflow announces exactly one event, on success** (D-77). The event carries only fields that
  stay for the record's whole life, and the activity trail keeps the audit.
- **A workflow's success outcome takes its event's name.**
- **An event's `heard_by` names exactly the workflows its listeners start.** A listener names the
  workflow's operation and the event, fills each input from what the event carries, and gives the
  `reason` the owner grants the start.
- **A deadline names a workflow card and a record.** It names the workflow's operation, the record, the
  state it waits in and the seconds `after`, and gives the `reason`. The workflow changes that record,
  and the run takes only the record that waited.
- **A profile answer records a decision, and a rule states a condition** in `holds`, with an
  `applies_to` or an `enforced_by`.
- **A field that is erased is optional on its record, and protected by a class.** The intent requires it
  as an input instead.
- **A refusal is named `refused`, or `refused, …`** for a value already in use.
- **Every check refuses a run case.** Each rule and each grant refuses one case and passes another. Each
  grant gives `refuses_with`.
- **In a domain that remembers nothing, a case with a `given` runs against a planted defect.** The
  computation's planted component gives the outcome, and the rules let it through.
- **A run case that starts from records names them in `after`:** the run cases whose requests make
  them, in order. Each actor names a `sample_name`, the caller in run cases. A case says `signed_in_as`
  when its person signed in with another address.
- **A run case names in `delivers` what its own events start:** the outcome of each run, in order,
  or `[]` when a join takes no step. A transition that only a listener takes counts as run when a
  case delivers it.
- **An element that rests on the owner's own answer carries `decision`** (D-57). The worker's own words
  take `accepted default`.
- **Each kind's fields and values are in `CR_SCHEMA.md`,** which `template_to_schema.py` draws from
  RI-2. A worker reads the schema alone.

## 5. From the package to RI-2's questions

**The projection is a pure function.** It gathers the elements that feed each question, in a fixed
order, drops every key the question does not ask, and writes each answer in one canonical form. The same
contracts always give the same bytes. The table in §3 names the source of each question. Three
questions take more than one step:

- a record merges with its lifecycle into one C-1 answer;
- a run case also becomes one case request in `CASE_REQUESTS_<DOMAIN>.md`;
- X-1, X-2 and X-3 stay empty, because the owner approves only a settled change.

## 6. Package-only content

An element with `feeds: []` stays normative in the package, and the check report lists it.

| Content | Becomes an RI-2 question when |
| --- | --- |
| Retention periods, and decisions about how the domain changes | The standard's `v2` names them |
| A field's `changes` and `erased_when` | A later change needs RI-2 to enforce them. A workflow states an erasure RI-2 enforces in its `affects`, as `erases` (D103) |

## 7. Labels and the decision log

| Label | RI-2 origin |
| --- | --- |
| `decision` | `designer_supplied` |
| `accepted default` | `designer_confirmed_translation` |
| `popular choice` | `designer_confirmed_translation` |
| `platform constraint` | `pgc_constraint` |

Each answer item takes one origin. When elements merge into one item, such as a record and its
lifecycle, the item takes the label with the most owner involvement, and its `designer_said` names
every element and the clauses it rests on. The entry for a whole list takes the label with
the most owner involvement among its items. An empty list takes `decision`: the owner approved a
change that gives nothing for it.

## 8. The tools

| Step | Tool |
| --- | --- |
| Read the contracts, list every clause, and print the owner review | `contract.py` |
| Read a short translation as the full package, and print it in full | `translation_to_package.py` |
| Compose the changes, project the ledger, the decision log, the case requests and the diff, and record the approval | `package_to_ledger.py` |
| Check the change, and write the report | `check_cr.py` |
| Draw the diagrams | `draw_diagrams.py` |
| Draw `CR_SCHEMA.md` from RI-2 | `template_to_schema.py` |

The runbook, `pgc-ri2-transformation/doc/RUNBOOK.md` §9a, gives their commands.
