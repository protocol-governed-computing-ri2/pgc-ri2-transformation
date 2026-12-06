# CR Format

Every change follows this format. The owner accepted it in D-20 and revised it in D-56, D-58 and
D-68. `web_wallet`'s `dossier/change_requests/cr_0/` is the reference change.

A change's specification is one document, its CR. The owner writes the prose; the
worker numbers its lines, clarifies them with the owner, and writes the package under them as YAML
blocks. One tool collects those blocks into one YAML package, and another projects that package into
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

- **RI-2's ledger asks 24 questions,** grouped by kind: P (problem), B (boundary), O (operations),
  C (capabilities), M (asked by the machine), T (terms) and X (open items). Each answer is a YAML
  list, and names only the fields its question asks.
- **The YAML is RI-2's subset:** block mappings and lists, flow `[...]` and `{...}`, quoted strings,
  `>-` folded text, `~`, whole numbers, `true` and `false`. Keys may contain spaces, and hold no
  apostrophe, quote mark, colon, `#`, bracket or brace. The tools read it with RI-2's own reader.
- **The decision log holds one entry for each answer item,** matched by its digest, with an origin
  and who confirmed it. A list answer also gets one entry for the whole list, since RI-2's profile
  cites B-3 and C-5 whole; an empty list gets only that one.
- **The laws judge answers across questions,** and the kind contracts judge each artifact.

## 2. The CR and its elements

**Every line has a number.** `number_lines.py` writes `Q<n>.<m>` at the start of each paragraph, list item
and table row under a question, and never changes one (D-56). A `Clarify` table under a line holds a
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

An element's id never changes, and a retired id is never reused. The prose around the blocks is the
owner's; nothing normative sits outside a block.

**A later CR holds only what it changes** (D57). `CR_<n>`, for `n` above 0, gives a new element a
new id and `since: CR_<n>`. To change an element, it restates the element whole under its id, with
its `since` unchanged. An element it leaves out stays as it was. Its `from` names lines of the CR
that holds it, and the tools write each one with that CR, as in `CR_1:Q4.2`. The tools compose
`CR_0` to `CR_<n>` in order, by id, into the full package. Nobody edits or signs the full package:
the owner signs each CR, and reads the change beside the full package.

## 3. Kinds and ids

| Id | Kind | Feeds |
| --- | --- | --- |
| `DN-n` | domain profile answer | P-1, P-2, P-4, P-5, B-1, B-2, B-3, or `[]` |
| `AC-n` | actor | B-4 |
| `TM-n` | term | T-1 |
| `RC-n` | record | C-1, merged with its lifecycle |
| `LK-n` | link | C-4 |
| `LC-n` | lifecycle of one record | C-1, merged with its record |
| `EV-n` | event | O-4 |
| `WF-n` | workflow card | O-1, B-5, B-6, P-3 |
| `CP-n` | computation | C-2 |
| `EF-n` | effect written out and never read back | C-3 |
| `OS-n` | outside system reached | C-6 |
| `RQ-n` | request record | C-5 |
| `RU-n` | rule | O-2, or `[]` for a rule RI-2 cannot hold yet |
| `VL-n` | value or decision table | O-3, or `[]` |
| `RN-n` | run case | O-5 |
| `BD-n` | binding: where each capability runs on the platform | M-1 |

## 4. Rules of form

`check_cr.py` enforces each rule but the last two.

- **A workflow announces exactly one event, on success** (D-77). The event carries no personal
  details; the activity trail keeps the audit.
- **A workflow's success outcome takes its event's name.**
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
  RI-2 does: the computation's planted module gives the outcome, and the rules do not stop it.
- **A run case that starts from records names them in `after`:** the run cases whose requests make
  them, in order. Each actor names a `sample_name`, the caller in run cases.
- **A block that rests on the owner's own answer carries `decision`** (D-57). The worker's own words
  take `accepted default`.
- **Each kind's fields and values are in `CR_SCHEMA.md`,** which `template_to_schema.py` draws from
  RI-2. A worker reads the schema, never RI-2.

## 5. From the package to RI-2's questions

| RI-2 question | Package source |
| --- | --- |
| P-1, P-2, P-4, P-5, B-1, B-2, B-3 | `DN` elements |
| P-3 interface, B-5 authorization, B-6 public operation, O-1 operation | Each `WF` card |
| B-4 actor | `AC` elements |
| O-2 rule | `RU` elements that apply to an operation |
| O-3 table | `VL` elements that a rule looks up |
| O-4 announces | `EV` elements |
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
| Event triggers: which workflow an event starts | Q-4 is answered, at `CR_1` |
| Change governance, privacy and evidence decisions | The v2-draft names them (Q-2) |
| A field's `changes` and `erased_when` | A later change needs RI-2 to enforce them |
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

The runbook, `.github/process/RUNBOOK.md` §9a, gives their commands.
