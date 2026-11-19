# Designing a domain — proposal

A domain owner should design a domain in one document the owner reads and answers. The machine
should work out both domain lanes from it, check them against the baseline they change, and refuse
anything the answers leave undecided. This proposal starts from what RI-1 learned by building
exactly this, keeps what worked, and changes what did not.

## 1. What RI-1 learned

RI-1 built two routes from a business problem to protocol artifacts.

**The phase route, P0 to P8.** A change passes through nine phase documents, each a Markdown file
with one machine block of typed registers, judged by its phase's rule set. Each phase admits a wider
vocabulary than the one before: business language only through P4, then provisional names, then
placement, then bindings and paths, then build order. Nothing technical may be said early. It works,
and it is heavy:

| Measure | RI-1 |
|---|---|
| Phase documents per change | 9, plus a ledger, a baseline pin and a delivery note |
| Words in one small change, "search excludes retired" | about 25,000, of which P7 holds 12,000 |
| Rules across the nine phases | 992 |

**The ledger route.** RI-1 then found a better front end. The owner answers typed questions from a
catalog, and never chooses a family, a code or a register. A composer works out the design from the
answers. Doctrine supplies what PGC itself decides, and twelve building blocks realize every
operation. P0 to P6 become projections of the ledger, and P7 is derived. Three domains came through
it at 100% construction: the book catalog, blockchain and AI governance.

What the ledger route proved:

- **Owners answer questions better than they write designs.** A small change is one answer.
  "Search excludes retired" was `query_excludes: {state: retired}, caller_may_override: false`.
- **Closed answer shapes make derivation deterministic.** An answer outside its shape is refused,
  never interpreted.
- **Doctrine is not a question.** What PGC decides, such as "a request cannot widen a rule" or "a
  failed write ends the act refused", is data the composer applies and cites.
- **Blocks beat patterns.** Twelve whole-operation patterns kept growing. Twelve one-step blocks
  composed by `then`, `branch` and `end` did not, and a held-out third domain needed no new block.
- **Every derived row traces** to an answer, a doctrine rule or the carried surface. An untraced row
  is refused.
- **Cases come first.** The owner writes the cases before the design, and delivery requires each
  case to fail before the change and hold after it.
- **An open question refuses what depends on it.** The owner may leave a question open, and the
  machine derives nothing that needs it.

What it cost:

- **The catalog grew with every domain**, 14 questions, then 23, then 31. Most of the new questions
  were rules in different shapes: `required_when`, `value_rules`, `grants`, `allowed_values`,
  `invariant_on_change`, `precondition`, `query_excludes`, `refusal_order`.
- **The phase documents became ceremony.** Once the ledger decided everything, P0 to P6 were
  projected from it to satisfy rule sets written for a route nobody authors anymore.

## 2. The proposal: the domain ledger

**A domain owner writes one document, the domain ledger.** It does for a domain what the checklist
does for a platform. The checklist answers a shared catalog of platform items; the ledger answers a
shared catalog of domain questions. In both, a machine works out everything else, and nobody edits
what the machine produces.

The ledger keeps RI-1's ledger route, with one change that stops the catalog growing:

**Every rule is one question, answered in CEL.** RI-1 needed eight question shapes for eight kinds of
rule. RI-2 asks one `rule` question: which act it applies to, the condition in the CEL subset
written in the domain's own words, and what happens when it fails: refuse with a reason, or take a
named branch. The other questions describe structure, and keep closed shapes.

| Question | Asks | Shape |
|---|---|---|
| `purpose` | What the domain is for, and what it leaves out | Prose, stated once |
| `owner` | Who decides, and under which authority | An authority |
| `terms` | Every term the domain uses, defined once | Term and definition |
| `things` | What the domain keeps, its fields, identity and states | Closed shape |
| `acts` | What the domain does: its operations, who may ask, and the answers a caller can receive | Closed shape |
| `rule` | A condition an act must meet | `applies_to`, `when` and `holds` in CEL, `otherwise` refuse or branch |
| `table` | A named table of cases a rule looks up, such as limits by role | Rows; a rule reads it |
| `computes` | A value a capability works out, with its inputs, outputs and outcomes | Closed shape, naming a capability |
| `records` and `announces` | What each act records, and which events it announces | Closed shape |
| `case` | Given a state, a request gives an outcome, for a reason | Domain words; written first |
| `open` | A question not yet answered, and who it waits on | Refuses what depends on it |

The catalog is PGC-owned, and each question names the requirement of the standard it serves. A
term outside `terms` is refused everywhere, so the ledger keeps one name for one thing.

## 3. What the machine works out

```text
domain ledger, written and owned by the domain owner
   │ check: every answer fits its question's shape; every term is defined; every reference resolves
   │ ask:   the inspector answers what the genesis offers; each question and answer is recorded
   ▼
rule answers ──────► domain-policy constitution rows ──► generated invariants and conditions
things, acts, computes ──► domain-behavior artifacts, composed from blocks
cases ─────────────► planted defects and run cases
   ▼
proposal against the genesis ──► construction ──► sealed snapshot ──► run ──► evidence
```

- **Domain policy reuses the invariant compiler unchanged.** Each `rule` answer becomes a
  requirement of the domain, with an identity. A domain-policy constitution decides each one in a
  row, its CEL condition becomes the row's condition, and the tool generates the invariant. The
  platform restates the PGC standard; the domain restates its own ledger. All four lanes then run
  one pipeline.
- **Domain behavior is composed from blocks.** RI-1's twelve blocks map onto platform capabilities
  and the domain's own capabilities. An act becomes a workflow of blocks, joined by `then`,
  `branch` and `end`.
- **Doctrine lives in the policy lanes.** RI-1's doctrine file states what PGC decides. In RI-2,
  those rules are platform and domain constitutions with their conditions, so construction already
  applies them, and every derived element cites the requirement behind it.
- **Every derived element traces to an answer.** An element with no answer behind it is refused,
  and regeneration gives identical bytes.

For review, the machine writes reading views: the requirements as sentences, generated from the
answers in EARS form ("When a request names n, the domain shall…"), and each act as a table of its
steps and outcomes. People read the views, and change only the ledger.

## 4. Two rules that keep behavior analyzable

1. **CEL decides; capabilities compute.** A rule is a condition, and it never works out a result. A
   result comes from a capability, a WebAssembly component the domain owns.
2. **Workflows never loop.** A workflow is a finite path of blocks, so a checker can find every
   reachable outcome and refuse one that goes unanswered (CP-13, GC-15). Repetition lives inside a
   capability, bounded by a budget the domain declares.

## 5. Collatz, as the first domain

Collatz is a good first test because it needs repetition with no known bound, which RI-1's blocks
never met.

```yaml
purpose: Works out the Collatz sequence of a positive whole number, within a step budget.
owner: the collatz owner
terms:
  - {term: start, means: the whole number a request names}
  - {term: sequence, means: the numbers from the start to 1, each the Collatz step of the one before}
  - {term: step budget, means: the most steps one request may take}
acts:
  - {act: compute sequence, asks: start, answers: [finished, unfinished, refused]}
computes:
  - {value: sequence, by: collatz_sequence, from: [start, step budget], outcomes: [finished, budget_spent]}
rule:
  - {applies_to: compute sequence, holds: "start > 0", otherwise: {refuse: "the start is not a positive whole number"}}
  - {applies_to: compute sequence, holds: "start <= 1000000", otherwise: {refuse: "the start is larger than this domain accepts"}}
table: []
case:
  - {when: compute sequence, request: {start: 6}, then: finished, gives: [6, 3, 10, 5, 16, 8, 4, 2, 1]}
  - {when: compute sequence, request: {start: 0}, then: refused, because: the start is not a positive whole number}
  - {when: compute sequence, request: {start: 27}, budget: 50, then: unfinished, because: 27 takes 111 steps}
```

- The two rules become the domain's requirements and its two policy rows.
- The act becomes a workflow: check the start, compute with `collatz_sequence`, then end
  `finished`, `unfinished` or `refused`. Every outcome is answered, and no path loops.
- `collatz_sequence` is the domain's capability. It repeats the step inside the component, and
  stops at the budget.
- The cases become run cases, and the refused one becomes a planted defect.

## 6. What RI-2 keeps from RI-1, and what it leaves

| Keep | Leave |
|---|---|
| The owner answers questions and never picks a family or a register | Nine phase documents per change |
| Closed answer shapes, refused rather than interpreted | A question for every new shape of rule |
| Doctrine as data, cited by what it produces | A separate doctrine file beside the policy lanes |
| Blocks composed by `then`, `branch` and `end` | Whole-operation patterns |
| Cases first; open questions refuse what depends on them | P0 to P6 projected only to satisfy their own rules |
| Business language first, technical terms only where the machine needs them | 992 phase rules |
| Every derived element traces to an answer | — |
| The baseline read through the inspector, and the design pinned to it | — |

## 7. What RI-2 builds, in order

1. **The domain kinds:** a domain-policy constitution, the domain profile (`6c`), and the domain
   behavior kinds the vocabulary already sketches (`DBIN` intent, `DBWF` workflow, `DBAC` actor),
   with a kind for a domain capability.
2. **The ledger's catalog and its checker:** each question's shape in the field language, the term
   check, and reference resolution.
3. **The policy route:** rule answers into constitution rows, through the invariant compiler.
4. **The behavior route:** the block composer, from acts and computes into workflows.
5. **Cases into run cases and planted defects.**
6. **Collatz end to end:** the ledger, the generated lanes, construction against the genesis, the
   capability, and a run.

## 8. Open questions

1. **How many of RI-1's twelve blocks Collatz needs.** Probably `check`, `form` and `record`; the
   storage blocks wait for a domain that keeps things.
2. **Whether a change is a new ledger or a delta.** RI-1 wrote each change request's ledger as a
   delta of the one before. A sealed snapshot already holds the last ledger's result, so a delta
   may suffice.
3. **The reading views.** Which sentences and tables a reviewer needs to approve a ledger without
   reading the generated lanes.
