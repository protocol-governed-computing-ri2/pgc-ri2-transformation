# Designing a domain — proposal

A domain owner should design a domain by answering questions in one document the owner reads and
owns. The machine should work out both domain lanes from the answers, check them against the
baseline they change, and refuse anything the answers leave undecided. This proposal draws on three
sources: what RI-1 learned by building this pipeline twice, the PGC field manual's doctrine, and
the decisions RI-2 has already taken.

## 1. What RI-1 learned

RI-1 built two routes from a business problem to the artifacts a domain compiles from.

**The phase route, P0 to P8.** A change passes through nine phase documents, each judged by its
own rule set. Each phase admits a wider vocabulary than the one before: business language only
through P4, then provisional names, placement, bindings and paths, and last the build order.
Nothing technical may be said early. The route works, and it is heavy:

| Measure | RI-1 |
|---|---|
| Phase documents per change | 9, plus a ledger, a baseline pin and a delivery note |
| Words in one small change, "search excludes retired" | about 25,000, of which P7 holds 12,000 |
| Rules across the nine phases | 992 |

**The ledger route.** RI-1 then found a better front end. The owner answers typed questions from a
catalog and never chooses a family, a code or a register. A composer works out the design from the
answers, from doctrine, and from twelve building blocks. P0 to P6 became projections of the ledger,
and P7 was derived. Three domains came through it at 100% construction: the book catalog,
blockchain and AI governance.

What the ledger route proved:

- **Owners answer questions better than they write designs.** A small change is one answer:
  "search excludes retired" was `query_excludes: {state: retired}, caller_may_override: false`.
- **Closed answer shapes make derivation deterministic.** An answer outside its shape is refused,
  never interpreted.
- **Doctrine is not a question.** What PGC itself decides, such as "a request cannot widen a rule",
  is data the composer applies and cites.
- **Blocks beat patterns.** Twelve whole-operation patterns kept growing. Twelve one-step blocks,
  joined by `then`, `branch` and `end`, did not: a held-out third domain needed no new block.
- **Every derived row traces** to an answer, a doctrine rule or the surface the domain already
  offers. An untraced row is refused.
- **Cases come first.** The owner writes them before the design, and delivery requires each case
  to fail before the change and hold after it.
- **An open question refuses what depends on it.** The machine derives nothing that needs it.

What it cost:

- **The catalog grew with every domain**: 14 questions, then 23, then 31. Most new questions were
  rules in different shapes: `required_when`, `value_rules`, `grants`, `allowed_values`,
  `invariant_on_change`, `precondition`, `query_excludes` and `refusal_order`.
- **The phase documents became ceremony.** Once the ledger decided everything, P0 to P6 were
  projected from it only to satisfy their own rule sets.

## 2. What the field manual fixes

The PGC field manual states the doctrine every domain design must respect. Six points shape this
proposal:

1. **The execution path is fixed:** `TI → IN → WF → CC → CT / CS → TE`, with `AC` binding who acts.
   Each domain kind has one place on it.
2. **Authority resolves before traversal begins.** The manual names role branching inside a
   workflow as an anti-pattern. So the actor belongs at the boundary, beside ingress and egress.
3. **An event records a fact and never triggers anything.** Choosing what an operation announces
   is a business decision, so events belong with the operations.
4. **A runtime binding names a location, never an authority**, and a capability contract is a node
   built from steps. Both are machinery the design determines.
5. **Transforms are open; side effects are closed.** A transform can do no harm outside itself.
   A side effect is how anything changes, so the set of side effects stays finite and reviewable.
6. **A domain that requires a tool edit is not self-describing.** The documents and the platform
   must determine every artifact. Construction completeness is 100%, or nothing is built.

## 3. What RI-2 has already decided

- **Each domain owns its capabilities** (spine rule 8). A domain declares its own `DBCT` and `DBCS`,
  and shares no library with the platform or another domain. Two copies may start identical and
  drift. RI-2 chose separation of concerns over reuse. So the field manual's closed set of side
  effects becomes one closed set per owner: the platform's `PBCS`, and each domain's own `DBCS`,
  each finite and reviewable.
- **The domain behavior lane has ten kinds:** `DBAC`, `DBIN`, `DBWF`, `DBCC`, `DBCT`, `DBCS`,
  `DBEV`, `DBRB`, `DBTI` and `DBTE`.
- **RI-1's other kinds have homes elsewhere.** The kind vocabulary is a platform artifact (`PPKV`).
  RI-1's build configuration (`STRUCTURE`) has no counterpart, because a proposal lists exactly
  what construction reads, and storage layout sits inside `DBRB`. Test data comes from the cases.
  A domain's own value sets, such as its states, come from its answers.
- **The authoring front end separates human content from machine content** (Architecture Part V).
  Every generated field records where it came from, and construction regenerates it and compares.
- **Invariants are generated from constitution rows**, and nobody edits them. The condition language
  states every rule as data.

## 4. What it takes from spec-driven, policy-based and model-driven design

Three families of practice each promise a front end that turns requirements into software. The
domain ledger takes one or two proven techniques from each, in RI-2's own format rather than the
family's notation.

| Family | Technique | Where the ledger uses it |
|---|---|---|
| **Spec-driven design** (Spec Kit, Kiro) | The specification is the source of truth, and design and code follow from it | The ledger is the specification. The machine generates both domain lanes from it, at 100% completeness |
| | Specification by example (behavior-driven design, Gherkin) | `case` answers, written first. Each must fail before the change and hold after it |
| | Structured requirement sentences (EARS) | The reading views. Owners answer questions; reviewers read the requirements as EARS sentences generated from the answers |
| **Policy-based design** (OPA, Cedar, CEL) | The decision is kept apart from where it is enforced | The policy lanes judge the behavior lanes. Construction enforces what the policy decides |
| | Rules as data, in an expression language | `rule` answers in CEL, compiled into the conditions both checkers evaluate |
| | Decision tables (DMN) | The `table` question: a named table of cases that a rule looks up |
| | One refusal outweighs any permission | Refusal dominates (SM-5): any rule that fails refuses the request |
| **Model-driven design** (MDA, domain-driven design, SysML v2) | A model in business terms is transformed into a platform-specific one | The ledger, in business language, becomes the generated lanes, in platform terms |
| | One vocabulary shared by people and code | `terms`. A term the ledger has not defined is refused everywhere |
| | Entities with identity and a lifecycle | `state`: fields, identity, lifecycle states, and the operations that move between them |
| | Every element satisfies a requirement | Every generated element traces to the answer it came from |
| | Model checking | Workflows never loop, so a checker finds every reachable outcome and refuses an unanswered one |

**What the ledger leaves out.** Graphical notations such as BPMN and UML bring ambiguity and tie a
design to one tool. Full formal methods such as TLA+ cost more than a first domain repays. The
acyclic workflows keep the door open to model checking later.

**Where it goes further than these families.** Spec-driven tools check the code they generate with
tests, and trust a model or a person to implement the specification. Here, construction admits or
refuses the generated design against a sealed baseline, and the inspector grounds every design in
what that baseline holds. The specification is checked by construction, not only exercised by
tests.

## 5. The proposal: the domain ledger

**A domain owner writes one document, the domain ledger.** It does for a domain what the checklist
does for a platform: the owner answers a shared catalog of questions, and the machine works out
everything else. Nobody edits what the machine produces. A change of mind is a change to the
ledger.

The ledger keeps RI-1's ledger route, with one change that stops the catalog growing:

**Every rule is one question, answered in CEL.** RI-1 needed eight question shapes for eight kinds
of rule. RI-2 asks one `rule` question: the operation it applies to, the condition in the CEL subset, in
the domain's own words, and what happens when the condition fails: refuse with a reason, or take a
named branch. The other questions describe structure, and keep closed shapes.

### The ledger's three parts

The ledger has three parts, following the execution path. Each part generates its own kinds. A
small domain keeps all three parts in one file. A larger domain may give each part its own file
when a different person owns it, or when it changes on its own rhythm.

| Part | The owner answers | The machine generates |
|---|---|---|
| **Boundary**: who reaches the domain, and how | Actors and what authorizes them; the public operations; what an entrance turns away; the outcomes a caller can see | `DBAC`, `DBTI`, `DBTE` |
| **Operations**: what the domain does when asked | Each operation's inputs; its rules, in CEL; the order its checks run; what it announces; its cases | `DBIN`, `DBWF`, `DBEV`; the domain-policy rows and their invariants; the run cases and planted defects |
| **Capabilities**: what the domain remembers and what it works out | Its state: what it remembers, with fields, identity and lifecycle states. Its computations: each value it works out, with inputs, outputs, outcomes and budget | `DBCS` contracts for its state; `DBCT` contracts for its computations |
| *No part* | Nothing: these follow from the parts above | `DBCC`, built from blocks; `DBRB`, the bindings and storage layout |

Two kinds of content stay with people, outside the ledger:

- **The code behind each `DBCT` and `DBCS`.** A person writes each as a WebAssembly component, to
  the contract the machine generated. A `DBCS` usually starts as a copy of the platform's matching
  side effect, and the domain owns the copy from then on.
- **The reasoning in a domain-policy constitution's prose**, where a rule needs an argument a
  table cannot hold.

### The questions

| Question | Part | Asks | Shape |
|---|---|---|---|
| `purpose` | — | What the domain is for, and what it leaves out | Prose, stated once |
| `owner` | — | Who decides, under which authority | An authority |
| `terms` | — | Every term the domain uses, defined once | Term and meaning |
| `actor` | Boundary | Who may act, and what authorizes them | Closed shape |
| `public_operation` | Boundary | The operations offered from outside, their public names, what an entrance turns away, and the outcomes a caller sees | Closed shape |
| `operation` | Operations | What the domain does when asked: its inputs, and the answers it can give | Closed shape |
| `rule` | Operations | A condition an operation must meet | `applies_to`, `holds` in CEL, `otherwise`: refuse with a reason or take a branch |
| `table` | Operations | A named table of cases a rule looks up | Rows |
| `announces` | Operations | The events an operation announces, and what each carries | Closed shape |
| `case` | Operations | Given a state, a request gives an outcome, for a reason | Domain words; written first |
| `state` | Capabilities | What the domain remembers: fields, identity, lifecycle states, and which operation moves between them | Closed shape |
| `computation` | Capabilities | A value the domain works out: inputs, outputs, outcomes and budget | Closed shape |
| `open` | any | A question not yet answered, and who it waits on | Refuses what depends on it |

The catalog is PGC-owned. Each question names the requirement of the standard it serves. A term the
ledger has not defined is refused everywhere, so the ledger keeps one name for one thing.

## 6. What the machine works out

```text
domain ledger: boundary, operations, capabilities
   │ check: each answer fits its shape; each term is defined; each reference resolves
   │ ask:   the inspector answers what the genesis offers; each question and answer is recorded
   ▼
rule answers ─────────► domain-policy rows ──► generated invariants and conditions
boundary answers ─────► DBAC, DBTI, DBTE
operation answers ────► DBIN, DBWF, DBEV, with DBCC built from blocks
capability answers ───► DBCS and DBCT contracts, and DBRB
cases ────────────────► run cases and planted defects
   ▼
proposal against the genesis ──► construction ──► sealed snapshot ──► run ──► evidence
```

- **Domain policy reuses the invariant compiler unchanged.** Each `rule` answer becomes a
  requirement of the domain, with an identity. A domain-policy constitution decides each one in a
  row, its CEL condition becomes the row's condition, and the tool generates the invariant. The
  platform restates the PGC standard; the domain restates its own ledger. All four lanes then run
  one pipeline.
- **Domain behavior is built from blocks.** RI-1's blocks (`check`, `form`, `look up`, `resolve`,
  `read`, `query`, `claim`, `release`, `write`, `change`, `remove`, `record`) each become a step of
  a `DBCC`, realized by one of the domain's own capabilities. An operation becomes a `DBWF` of contracts
  joined by `then`, `branch` and `end`.
- **Doctrine lives in the policy lanes.** RI-1 kept a separate doctrine file. In RI-2 those rules
  are platform and domain constitutions with their conditions, so construction already applies
  them, and every generated element cites the requirement behind it.
- **Every generated element traces to an answer, and regenerates to identical bytes.** An element
  with no answer behind it is refused. A generated element that differs from its regeneration is
  refused, so nobody edits one.

For review, the machine writes reading views. Each requirement reads as a sentence, generated from
its answer in EARS form ("When a request names n, the domain shall…"). Each operation reads as a table of
its steps and outcomes. People read the views and change only the ledger.

## 7. Two rules that keep behavior analyzable

1. **CEL decides; capabilities compute.** A rule is a condition and never works out a result. A
   result comes from a `DBCT`, and a change to anything outside comes from a `DBCS`.
2. **Workflows never loop.** A workflow is a finite path of contracts, so a checker can find every
   reachable outcome and refuse one that goes unanswered (CP-13, GC-15). Repetition lives inside a
   capability, bounded by a budget the ledger states.

## 8. Collatz, as the first domain

Collatz is a good first test. It remembers nothing, so it needs no `DBCS`. And it needs repetition with
no known bound, which RI-1's blocks never met.

```yaml
purpose: Works out the Collatz sequence of a positive whole number, within a step budget.
owner: the collatz owner
terms:
  - {term: start, means: the whole number a request names}
  - {term: sequence, means: the numbers from the start to 1, each the Collatz step of the one before}
  - {term: step budget, means: the most steps one request may take}
boundary:
  actor: [{actor: caller, authorized_when: "caller.known"}]
  public_operation: [{operation: compute sequence, public_name: collatz.sequence, outcomes: [finished, unfinished, refused]}]
operations:
  operation: [{operation: compute sequence, inputs: {start: whole_number}, answers: [finished, unfinished, refused]}]
  rule:
    - {applies_to: compute sequence, holds: "start > 0", otherwise: {refuse: the start is not a positive whole number}}
    - {applies_to: compute sequence, holds: "start <= 1000000", otherwise: {refuse: the start is larger than this domain accepts}}
  case:
    - {when: compute sequence, request: {start: 6}, then: finished, gives: [6, 3, 10, 5, 16, 8, 4, 2, 1]}
    - {when: compute sequence, request: {start: 0}, then: refused, because: the start is not a positive whole number}
    - {when: compute sequence, request: {start: 27}, budget: 50, then: unfinished, because: 27 takes 111 steps}
capabilities:
  state: []
  computation:
    - {value: sequence, by: collatz_sequence, from: [start], budget: 1000, outcomes: [finished, budget_spent]}
```

What the machine works out from it:

| Generated | From |
|---|---|
| `DBAC_CALLER_V0`, `DBTI_COLLATZ_SEQUENCE_V0`, `DBTE_COLLATZ_SEQUENCE_V0` | The boundary |
| `DBIN_COMPUTE_SEQUENCE_V0`; `DBWF_COMPUTE_SEQUENCE_V0`: check the start, compute, then end `finished`, `unfinished` or `refused` | The operation and its rules |
| Two domain-policy rows and their invariants | The two rules |
| `DBCC_COMPUTE_SEQUENCE_V0`, built from `check` and `form` | The operation's steps |
| `DBCT_COLLATZ_SEQUENCE_V0` contract, and `DBRB` binding it to its component | The computation |
| Three run cases, one of them a planted defect | The cases |

A person writes one thing by hand: the `collatz_sequence` component, which repeats the step and
stops at the budget.

## 9. What RI-2 keeps from RI-1, and what it leaves

| Keep | Leave |
|---|---|
| The owner answers questions and never picks a family or a register | Nine phase documents per change |
| Closed answer shapes, refused rather than interpreted | A new question for every new shape of rule |
| Doctrine as data, cited by what it produces | A separate doctrine file beside the policy lanes |
| Blocks joined by `then`, `branch` and `end` | Whole-operation patterns |
| Cases first; open questions refuse what depends on them | P0 to P6 projected only to satisfy their own rules |
| Business language first, technical names only where the machine needs them | 992 phase rules |
| Every derived element traces to an answer, at 100% completeness | One shared, closed set of side effects for every domain |
| The baseline read through the inspector, and the design pinned to it | — |

## 10. What RI-2 builds, in order

1. **The domain kinds.** The ten domain-behavior kinds and their contracts. For domain policy: a
   constitution and its generated invariant (proposed `DPCN` and `DPIV`), the domain's authority
   (`DPAU`), and the domain profile (`6c`, code to decide).
2. **The ledger's catalog and checker.** Each question's shape in the field language, the term
   check, and reference resolution.
3. **The policy route.** Rule answers into constitution rows, through the invariant compiler.
4. **The behavior route.** The generators for each part, and the block composer for `DBCC`.
5. **Cases into run cases and planted defects.**
6. **Collatz end to end.** The ledger, the generated lanes, construction against the genesis, the
   `collatz_sequence` component, and a run.

## 11. Open questions

1. **A change as a new ledger or a delta.** RI-1 wrote each change's ledger as a delta of the one
   before. A sealed snapshot already holds the previous result, so a delta may suffice.
2. **Edits to generated content.** Architecture Part V lets a human edit turn a generated field into
   an authored one. This proposal refuses any edit, as RI-2 does for invariants. A field that needs
   judgment becomes a question instead.
3. **The reading views.** Which sentences and tables a reviewer needs to approve a ledger without
   reading the generated lanes.
