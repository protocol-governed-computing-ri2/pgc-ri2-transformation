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
- **Each rule is one constitution row**, and a refusal names the row (D16). The condition language
  states every rule as data.

## 4. What it takes from spec-driven, policy-based and model-driven design

Three families of practice each promise a front end that turns requirements into software. The
domain ledger takes one or two proven techniques from each, in RI-2's own format rather than the
family's notation.

| Family | Technique | Where the ledger uses it |
|---|---|---|
| **Spec-driven design** (Spec Kit, Kiro) | The specification is the source of truth, and design and code follow from it | The ledger is the specification. The machine generates both domain lanes from it, and measures completeness three ways (§6) |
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

**A domain owner writes one document, the domain ledger, and it is the domain's complete source.**
It does for a domain what the platform ledger does for a platform: the owner answers a shared catalog of
questions, and the machine works out both domain lanes. Nobody edits what the machine produces. A
change of mind is a change to the ledger.

The ledger keeps RI-1's ledger route, with one change that stops the catalog growing:

**Every rule is one question, answered in CEL.** RI-1 needed eight question shapes for eight kinds
of rule. RI-2 asks one `rule` question: the operation it applies to, the condition in the CEL
subset, and the refusal the operation gives when the condition fails. A rule only refuses. **An
operation chooses between paths through its routes**, each guarded by its own CEL condition. The
other questions describe structure, and keep closed shapes.

### The ledger's four parts

The ledger has four parts, in the order a designer answers them. The problem comes first, in
business words. Each later part translates it, follows the execution path, and generates its own
kinds. A small domain keeps all four parts in one file. A larger domain may give each part its own
file when a different person owns it, or when it changes on its own rhythm.

| Part | The designer answers | The machine generates |
|---|---|---|
| **Problem, front office**: the end user's view | A new domain or a change to a named one; the functional problem; how the end user interacts, and what they see, enter and update. Nothing else | The domain profile, and the reading views; through the boundary, `DBTI` and `DBTE` |
| **Problem, back office**: the support staff's view | What support staff need from the platform, such as a console log; what the domain keeps for them that the end user never sees | Requests to the platform lanes; `DBCS` contracts |
| **Boundary**: who reaches the domain, and how | The owner and the authority claim; the domains it reads; the actors; what authorizes each one for each operation; the public operations | `DBAC`, `DBTI`, `DBTE`; `DPAU` for an authority |
| **Operations**: what the domain does when asked | Each operation's inputs and outcomes; its rules and routes, in CEL; what it announces; its cases | `DBIN`, `DBWF`, `DBEV`; the domain-policy constitution and its invariants; the run cases and planted defects |
| **Capabilities**: what the domain remembers, works out and writes out | Its state: fields, identity and lifecycle states. Its computations: inputs, outputs, outcomes and budget. Its effects: what it writes out and never reads back | `DBCS` contracts for its state and its effects; `DBCT` contracts for its computations |
| *No part* | Nothing, unless the baseline leaves a choice | `DBCC`, built from blocks; `DBRB`, the bindings and storage layout |

Two lists sit beside the parts. **The terms** grow as the designer speaks: the worker adds each
term the first time the designer uses it, and the designer confirms its meaning. **The open and
parked items** hold what waits: a question nobody has answered yet, or something the designer said
that belongs to a later question.

**People write one kind of content outside the ledger: the code behind each `DBCT` and `DBCS`.** A
person writes each as a WebAssembly module (D22), to the contract the machine generated, and the
component passes its checks before a runtime binding names it (§9). The domain-policy constitution is
generated whole. A rule that needs an argument carries it in its own `reason`.

### Owner, actor and authorization

The ledger keeps three things apart:

- **The owner** decides the ledger. Owning a domain grants no right to call it.
- **The authority claim** states whether the domain is an authority or a concern of one, as the
  standard requires of every domain profile (DP-4). Only a domain that claims authority gets a
  `DPAU`, and it must pass the authority test (DP-3). A concern names the authority it serves.
- **An actor** is whoever calls a public operation. Each actor becomes a `DBAC`, with the way the
  platform identifies it.
- **An authorization** names an operation, the actors it admits, and a CEL condition over the
  actor and the request. The boundary resolves it before the workflow starts, so a workflow never
  branches on who is asking.

### The questions

| Question | Part | Asks | Shape |
|---|---|---|---|
| `domain` | Problem, front office | A new domain or a change to an existing one, and its name | `new` or `existing`, and a name |
| `problem` | Problem, front office | The functional problem, in the designer's own words, and what it leaves out | Prose, written first |
| `interface` | Problem, front office | How the end user interacts: through what, and what they see, enter and update | Closed shape |
| `platform_support` | Problem, back office | What support staff need from the platform, such as a console log for troubleshooting | Closed shape |
| `application_support` | Problem, back office | What the domain keeps or does for support staff that the end user never sees | Closed shape |
| `owner` | Boundary | Who decides the ledger | A name |
| `authority_claim` | Boundary | Whether the domain is an authority, or a concern of one | `authority` with its basis, or `concern` with the authority it serves |
| `depends_on` | Boundary | Which other domains it reads, through what they declare | Domain and surface |
| `actor` | Boundary | Who may call, and how the platform identifies them | Closed shape |
| `authorization` | Boundary | Which actors an operation admits, and when | `operation`, `actors`, `when` in CEL, `reason` |
| `public_operation` | Boundary | The operations offered from outside, their public names, and the outcomes a caller sees | Closed shape |
| `operation` | Operations | What the domain does when asked: its typed inputs, its outcomes, and its routes | Closed shape; each route has `when` in CEL |
| `rule` | Operations | A condition an operation must meet | `applies_to`, `holds` in CEL, `refuses_with`, `reason` |
| `table` | Operations | A named table of cases a rule looks up | Rows |
| `announces` | Operations | The events an operation announces, and what each carries | Closed shape |
| `case` | Operations | Given a state, a request gives an outcome, for a reason | Domain words; asked right after the problem |
| `state` | Capabilities | What the domain remembers: fields, identity, lifecycle states, and which operation moves between them | Closed shape |
| `computation` | Capabilities | A value the domain works out: inputs, outputs, outcomes and budget | Closed shape |
| `effect` | Capabilities | What the domain writes out and never reads back, such as an append-only log | Closed shape |
| `binding` | — | Where a capability runs or keeps its state, when the baseline offers more than one place | Asked by the machine only |
| `terms` | — | Every term the domain uses, defined once | Term and meaning, added as the designer speaks |
| `open` | — | A question not yet answered | `asks`, `waits_on`, `blocks` |
| `parked` | — | Something the designer said that belongs to a later question | The designer's words, and the question it waits for |

The catalog is PGC-owned. Each question names the requirement of the standard it serves. The
checker refuses a term the ledger has not defined, so the ledger keeps one name for one thing.

**An open question refuses everything that depends on it.** The owner lists what it blocks: answers,
operations or capabilities. The machine follows every reference from them, generates nothing that
depends on the open question, and lists each blocked element in the derivation record. The
completeness report counts the open question as open.

### Authoring a ledger

**The designer decides, a worker helps, and the machine determines.** Three roles take part:

| Role | Who | Does |
|---|---|---|
| **Designer** | A domain expert, an analyst or a team | Supplies the purpose, the cases, the rules and every other decision. The owner accepts what the designer decides |
| **Worker** | A person, a local model or a frontier model | Asks questions, records answers in the ledger's shapes, drafts CEL, and points out gaps and contradictions. It decides nothing |
| **Machine** | PGC's tools and construction | Checks the ledger, asks the inspector, generates both lanes and reports completeness. It never edits the ledger |

**A worker may help find out what the designer means. It never decides what the designer means.**
When a designer says "an account can be suspended", a worker may ask who suspends it, whether it
can come back, and what a suspended account may still do. It writes down only what the designer
answers.

**Every ledger starts as a copy of one template**, `catalogs/DOMAIN_LEDGER_TEMPLATE_V0.md`. The template
lists every question above, in a fixed order, and traces each to the standard. The machine copies
it and fills in only the domain's name and identity. So every domain gets the same questions,
whoever answers them. The template works like the platform template: changing a question makes a new
version, and every ledger moves to it.

The ledger is Markdown, so it reads well on its own. Each question has a heading, a line of facts,
its fields, and one fenced `yaml` block for the answer. The rest of the file holds headings and
fact lines only, and every word of prose sits inside an answer. An answer of `~` is undecided, and
`[]` means none. `pgc-ri2-domains/collatz_conjecture/dossier/CR_0_FULL_DOMAIN_LEDGER_COLLATZ_CONJECTURE.md` is a whole ledger.

#### Three states of a decision

| State | Where it lives | What the machine does with it |
|---|---|---|
| **Confirmed** | The ledger, with an entry in the decision log | Generates from it |
| **Proposed** | The worker's working notes | Ignores it. A proposal never enters the ledger |
| **Open** | The ledger, as `~` or an `open` entry | Generates nothing that depends on it |
| **Parked** | The ledger, as a `parked` entry with the designer's words | Generates nothing from it until the worker brings it back at its question |

**Only the designer's explicit confirmation turns a proposal into a decision.** "That sounds
reasonable" confirms nothing. The worker restates the decision in plain words, and the designer
answers yes or corrects it.

#### The decision log

Each ledger has a decision log beside it, `DECISIONS_<DOMAIN>_V0.md`. The worker adds one entry for
each confirmed answer, or for each item of a list answer:

```yaml
- question: O-2
  entry: {applies_to: compute sequence, holds: "start > 0"}
  answer_digest: <digest of the answer's canonical form>
  designer_said: "The start must be a positive whole number."
  confirmed_by: the collatz designer
  worker: <who recorded it>
```

**The machine refuses a ledger answer with no confirmed entry in the log.** So the rule "a worker
invents no decision" is a check the machine runs, not a promise a worker makes. The log names the
worker for the record, and the worker's name changes nothing the machine decides. The owner accepts
each version of the ledger with one more entry, naming the ledger's digest.

**The log only grows.** A changed answer gets a new entry, and the old entry stays as history. The
machine matches an answer to its entry by question and digest together. Two questions may hold the
same answer, such as `[]`, and each needs its own confirmation. An answer that moves to another
question needs a new entry.

#### Stages, across as many sessions as the designer needs

A ledger fills gradually. Each stage may take its own session, and the ledger stays valid between
them, because every unanswered question is `~`.

| Stage | The designer decides | The worker |
|---|---|---|
| 0. Problem, front office | A new domain or a change, its name, the functional problem in their own words, and how the end user interacts | Asks for the problem first, and assumes nothing beyond it, even for a well-known domain. Asks nothing else in this stage |
| 1. Problem, back office | What support staff need from the platform, and what the domain keeps for them | Keeps the end user's view out of it |
| 2. Cases | Examples: a state, a request, what the end user sees and what is kept, and why. Successes, refusals, edges | Looks for missing cases, asks open questions, and never turns an example into a rule unasked |
| 3. Boundary | Owner, authority claim, other domains it reads, actors, who may call what and when | Translates each decision into its question's shape |
| 4. Operations | Inputs, outcomes, rules, routes and events | Drafts each rule's CEL, explains it back in business words, and records it once confirmed |
| 5. Capabilities | What the domain remembers, works out and writes out, with budgets | Proposes `DBCT` or `DBCS` by observable effect. The machine checks the label |
| 6. Bindings | Each `binding` question the machine reports | Records the answer, or an `open` entry. It never picks a default |

**The worker parks whatever arrives early.** When the designer says something that belongs to a
later stage, the worker records the designer's words as a `parked` item, names the question it
waits for, and tells the designer it will come back then. So the current stage stays on its
subject, and nothing the designer said is lost. Terms are the exception: the worker adds a term in
any stage, the first time the designer uses it.

The machine checks after every stage. It lists each problem, and the designer resolves it in the
next session. The machine also requires each rule to have one case where it holds and one where it
refuses, so a mistranslated rule shows up as a failing case (`tools/generator/generate_cases.py`).

#### Changing an existing domain

Most design work changes a domain that already runs. A change starts from the current ledger, not
the template. The designer says what should change. The machine lists the answers the change
touches and every element that depends on them. The worker asks only about those, and writes the
change as a delta (§7). Each changed answer needs its own confirmed entry in the log.

`doc/DOSSIER_PROCESS_V0.md` §5 gives any worker, human or model, the rules for one session.

### Rules in CEL

`doc/CONDITION_LANGUAGE.md` already fixes the subset, reads an absent field through `get`, stops
`&&` and `||` at the first decisive side, and faults on an error instead of reading it as false. A
domain rule also runs at runtime, against a request, so the language adds three things:

- **Typed inputs.** A rule reads only names the ledger declares: an operation's inputs, a state's
  fields, or the actor. The checker refuses a rule that reads an undeclared name, or compares
  values of different types.
- **An evaluation budget.** Each evaluation runs within a fixed number of steps. An evaluation that
  runs out faults, and the operation refuses the request.
- **One evaluator.** Construction and runtime run the same evaluator crate, and the snapshot
  records its identity. The Python checker stays the reference, and parity keeps it equal.

### Capabilities, by what they can observe

The machine classifies a capability by its observable effect, and never by its name.

- **A `DBCT` reads only its inputs and returns only its outputs.** The same inputs always give the
  same outputs.
- **A `DBCS` covers every other effect:** reading or changing the domain's state, reading the
  clock, drawing a random number, or reaching a network.
- **WebAssembly enforces the line.** A `DBCT` component gets no host imports. A `DBCS` component
  gets only the imports its contract names.

Each contract states its inputs and outputs, its effects, its failure outcomes, its budget,
whether it is deterministic, and whether a repeated call changes anything. A `DBCS` often starts as
a copy of the platform's matching side effect. **The copy inherits no authority.** The domain owner
admits it as the domain's own, and its contract states everything it may do.

**A budget belongs to the computation, and a request may only lower it.** The ledger states the
maximum. When it lets a request lower the budget, the machine adds the request input and a rule
that refuses any value above the maximum, because a request cannot widen a rule.

## 6. What the machine works out

```text
domain ledger: problem, boundary, operations, capabilities
   │ check: each answer fits its shape; each term is defined; each reference resolves;
   │        each rule reads only typed, declared names
   │ ask:   the inspector answers what the baseline offers; each question and answer is recorded
   ▼
rule answers ─────────► domain-policy rows ──► conditions
domain answers ───────► the domain profile, and DPAU for an authority
boundary answers ─────► DBAC, DBTI, DBTE
operation answers ────► DBIN, DBWF, DBEV, with DBCC built from blocks
capability answers ───► DBCS and DBCT contracts, and DBRB
cases ────────────────► run cases and planted defects
   ▼
proposal against the baseline ──► construction ──► sealed snapshot ──► run ──► evidence
```

- **Domain policy follows the platform's pattern.** Each `rule` answer becomes a requirement of the
  domain, such as CC-1. The generated domain constitution decides each one in a row, and the
  rule's CEL becomes the row's condition. The row is the rule, and a refusal names it as
  `collatz_conjecture::DPCN_COLLATZ_CONJECTURE_V0#CC-1`. `tools/generator/generate_policy.py` writes the
  profile and the constitution. A domain arrives policy first: its policy is one change, judged
  by the platform, and its behavior a later change, judged by that policy.
- **Domain behavior is built from blocks.** RI-1's blocks (`check`, `form`, `look up`, `resolve`,
  `read`, `query`, `claim`, `release`, `write`, `change`, `remove`, `record`) each become a step of
  a `DBCC`, realized by one of the domain's own capabilities. An operation becomes a `DBWF` of
  contracts joined by `then`, `branch` and `end`, with one `branch` for each route.
- **The machine works out each binding when the baseline leaves one choice.** Spine rule 8 makes
  every capability's component the domain's own, so that half is always unique. Where the
  baseline offers more than one place to run a capability or keep its state, the machine asks a
  `binding` question and waits for the answer.
- **Doctrine lives in the policy lanes.** RI-1 kept a separate doctrine file. In RI-2 those rules
  are platform and domain constitutions with their conditions, so construction already applies
  them, and every generated element cites the requirement behind it.
- **Cases become run cases and planted defects.** `tools/generator/generate_cases.py` evaluates each case's
  request against the generated rules and the ingress's authorization, both in CEL, before any
  component exists. A case that expects a refusal must be refused with the message it shows, and
  any other case must pass every rule. Each rule must hold in one case, refuse in another, and
  change some case when removed. A case with a `given` in a domain that remembers nothing runs
  against a planted defect in the capability whose outcome it expects. The tool writes
  `pgc-ri2-domains/<domain>/verification/RUN_CASES_<DOMAIN>_V0.json`, which the component checks and the run read.
- **Every generated element regenerates to identical bytes.** Construction refuses an element with
  no answer behind it, and an element that differs from its regeneration. So nobody edits one.

**The inspector advises; construction decides.** The machine asks the inspector what the baseline
offers, and designs from the answers. Construction judges the finished proposal against the sealed
baseline itself. A design built on a stale answer fails there.

### The derivation record

**`tools/generator/derivation.py` regenerates both domain lanes into a scratch folder and compares each
element with the registry, byte for byte.** It refuses an element that differs from its
regeneration, an element no generator wrote, and an element the registry lacks. Then it writes
one record, `pgc-ri2-domains/<domain>/verification/DERIVATION_<DOMAIN>_V0.json`. The record is provenance, not
evidence (`3e` §2, §7): it says where each element came from, and decides nothing. So it sits
in the domain's `verification/` folder, not in `evidence/`. It holds no time, and the same inputs give the same bytes.

For each generated element, the record holds:

- the element's identity, kind, file and sha256;
- the answers it came from, each by its question and the digest of its answer;
- what governs it, from its envelope;

and, once for the run:

- the ledger's identity, and the sha256 of the ledger, the decision log and the template;
- each generator and each platform artifact it read, by sha256;
- each inspector read, with the digest of its answer. The generators read the binding from the
  registry today, so this list is empty until they read the sealed baseline instead;
- each question that blocks an element, with what it would seed and who it waits on.

### Three measures of completeness

The machine reports three measures, each on its own. **A domain is complete only when all three
are full.**

| Measure | Asks | Full when |
|---|---|---|
| **Declaration** | Has the owner answered everything the domain needs? | Every required question has an answer, and no open question remains |
| **Derivation** | Did the machine generate every element from the answers? | Every element traces to an answer, and nobody wrote one by hand |
| **Verification** | Does the code meet its contracts, and do the cases hold? | Every component passes its checks, and every case passes its run |

RI-1's "100% construction" measured derivation only.

**Verification reads only the component-check records it is given.** A record counts when it
passed, and when the declaration it checked equals the registry's. Verification counts the cases a
counted record ran at the component. A case passes its run only when the runtime runs it end to end.

Collatz today: declaration 20 of 21 (M-1 not yet asked); derivation 12 of 12 elements match their
regeneration, with M-1 blocking; verification 1 of 2 components, 7 of 24 cases at their component
and 0 of 24 cases through their run. The side effect's component and the runtime arrive later in
slice 3. Collatz is not complete, and the machine says so.

## 7. A change is a delta against a pinned predecessor

A domain's first ledger is whole. Each later change is a delta. **A delta names its predecessor
ledger by digest and its baseline snapshot by identity**, and lists the answers it adds, changes
or removes. The machine applies the delta to the predecessor, regenerates both lanes, and proposes
only the elements that changed, as a change proposal against that snapshot. The machine refuses a
delta whose predecessor differs from the ledger the baseline was built from. Applying every delta
in order to the first ledger gives the current one, so the whole ledger stays the complete source.

**The machine may consolidate a chain of deltas once the last one is sealed.** It applies the
deltas to their predecessor and writes one whole ledger. The new ledger names what it replaces:
`consolidates: {predecessor: <digest>, deltas: [<digest>, …], snapshot: <identity>}`. The machine
then regenerates both lanes from it, and every element must match the sealed snapshot byte for
byte. **The machine refuses a consolidation that changes a single byte.** Later deltas name the
consolidated ledger as their predecessor.

Consolidation is optional. A short chain reads well as deltas, and a long one reads better whole.
Nobody consolidates before the seal, because an unjudged delta folded into the ledger would give
the domain two sources during the change. Git keeps the replaced ledger and deltas, and the
`consolidates` field names them by digest, so anyone can still check the chain.

## 8. Two rules that keep behavior analyzable

1. **CEL decides; capabilities compute.** A rule refuses and a route chooses. Neither works out a
   result. A result comes from a `DBCT`, and every other effect comes from a `DBCS`.
2. **Workflows never loop.** A workflow is a finite path of contracts, so a checker can find every
   reachable outcome and refuse one that goes unanswered (CP-13, GC-15). Repetition lives inside a
   capability, bounded by its budget.

## 9. Component checks

**A runtime binding names only a component that passed its checks.** The component checks run
each component against its contract, in `pgc-ri2-execution` (D20), and write a record named by its
digest. The generator writes each `DBRB` from a passing record, and the `DBRB` names that record as
provenance. Construction admits the binding on its declaration alone, and never reads evidence
(AI-15). The derivation measure proves each binding matches a passing record. These checks are part of running any domain. They are not standard conformance, which waits
for a declared set of domains (D10):

| Check | Passes when |
|---|---|
| Interface | The component's exports match the contract's inputs, outputs and outcomes |
| Imports | A `DBCT` imports nothing. A `DBCS` imports only what its contract names |
| Budget | The component stops within its budget and reports the contract's outcome for it |
| Determinism | A `DBCT` run twice on the same inputs gives identical bytes |
| Cases | Every case for the component's operations holds |
| Identity | The component is named by its digest, and the `DBRB` binds that digest |

**Each component is a core WebAssembly module with one fixed interface (D22).** It exports
`memory`, `alloc(len)` and `run(ptr, len)`, and takes and returns canonical JSON. The host runs it
in the `wasmi` interpreter and meters it in fuel, so the budget check counts fuel. The imports
check reads the module's import list before the host runs it. A planted defect builds from the
component's own crate with a feature. Collatz's `planted_loop` makes each step return to the start,
and the component must report `loop_detected` (run case 9).

## 10. Collatz, as the first domain

The first domain is `collatz_conjecture`. Its ledger is
`pgc-ri2-domains/collatz_conjecture/dossier/CR_0_FULL_DOMAIN_LEDGER_COLLATZ_CONJECTURE.md`, with its decision log beside it.
The ledger is the only source of what the designer decided. This section says why the domain is a
good first test, and what the machine should generate from it.

It is small, and it still reaches every part:

- **A web page** where a person enters a number and a step cap, and sees the sequence and a graph.
  That gives the interface and the boundary real work.
- **Repetition with no known bound.** A computation repeats the step inside a step budget, and
  guards against a loop. RI-1's blocks never met this.
- **An append-only result log** that the domain writes and never reads back. That is a side effect,
  so the domain needs its own `DBCS` beside its `DBCT`.
- **Refusals with one message**, so rules and cases come in pairs.

What the machine should generate, and from which questions:

| Generated | From |
|---|---|
| The domain profile | P-1, B-1, B-2, B-3 |
| `DBTI` and `DBTE` for the web page | P-3, B-6 |
| `DBAC` for whoever may use the page | B-4, B-5 |
| `DBIN` and `DBWF`: check the entries, compute, then show the sequence, stop at the step budget, stop at a loop, or refuse | O-1, O-2 |
| The domain-policy constitution and its rows | O-2 |
| A `DBCT` that works out the sequence and its largest value within the step budget, and detects a loop | C-2 |
| A `DBCS` that appends each run that reaches 1 to the result log | P-5, C-3 |
| `DBCC`, built from blocks | O-1 |
| `DBRB`, with a `binding` question for the log's folder when the baseline offers more than one place | M-1 |
| Run cases and planted defects, including one for the loop | O-5 |

People write two components by hand: the computation, and the append to the result log. Until both
pass their checks, the domain is open on verification.

## 11. What RI-2 keeps from RI-1, and what it leaves

| Keep | Leave |
|---|---|
| The owner answers questions and never picks a family or a register | Nine phase documents per change |
| Closed answer shapes, refused rather than interpreted | A new question for every new shape of rule |
| Doctrine as data, cited by what it produces | A separate doctrine file beside the policy lanes |
| Blocks joined by `then`, `branch` and `end` | Whole-operation patterns |
| Cases first; open questions refuse what depends on them | P0 to P6 projected only to satisfy their own rules |
| Business language first, technical names only where the machine needs them | 992 phase rules |
| Every derived element traces to an answer | One completeness number |
| Each change as a delta of the ledger before it | One shared, closed set of side effects for every domain |
| The baseline read through the inspector, and the design pinned to it | — |

## 12. What RI-2 builds, in order

Slice 2 builds steps 1 to 7, and closes when Collatz is designed, generated and sealed. The
next slice builds steps 8 to 10, which make it run:

1. **The domain kinds.** The ten domain-behavior kinds and their contracts. For domain policy: the
   constitution (`DPCN`), the domain's authority
   (`DPAU`), and the domain profile (`6c`, code to decide).
2. **The ledger template, its checker and the decision log.** Each question's shape in the field
   language, the template check, the term check, reference resolution, open-question
   propagation, and the check that every answer has a confirmed entry. Then a dry run on paper:
   one RI-1 domain that keeps state, such as the book catalog, taken through the stages to test
   the questions. Nothing is built from it.
3. **Rules in CEL.** Typed inputs, the evaluation budget, and one evaluator crate shared by
   construction and runtime.
4. **The policy route.** Rule answers into constitution rows.
5. **The behavior route.** The generators for each part, the block composer for `DBCC`, and the
   binding work-out.
6. **The derivation record and the three measures.**
7. **Cases into run cases and planted defects.**
8. **Component checks.**
9. **Collatz end to end.** The ledger, the generated lanes, construction against the genesis, the
   `collatz_sequence` component, its checks, and a run.
10. **A change to Collatz as a delta** against its pinned predecessor.

Later slices take a domain that keeps state, with its own `DBCS`, and then an RI-1 domain carried
over through its ledger. They also run the neutrality test: one designer and one domain, with a
person, a local model and a frontier model as workers. The workers may ask different questions.
The test passes when all three reach the same ledger and log, and no worker added a decision the
designer did not confirm.

## 13. Decisions

1. **The ledger is the complete source.** The machine generates both lanes from it, including the
   domain-policy constitution. Nobody edits a generated element. A field that needs judgment
   becomes a question.
2. **The machine works out `DBRB` only when the baseline leaves one choice.** Otherwise it asks a
   `binding` question.
3. **A change is a delta against a pinned predecessor.**

## 14. Principles

1. **The machine invents no decision.** Every generated element traces to an answer, a doctrine
   requirement or the baseline. Where none decides, the machine asks.
2. **The ledger is the one source of truth.** No file, prose or setting beside it decides
   anything.
3. **The machine reports completeness honestly.** It reports the three measures apart, and counts
   every open question as open.
4. **Every freedom of the code is accounted for.** A component does only what its contract states,
   and the component checks prove it.
5. **No worker decides.** A worker of any strength asks, records and translates. Only a confirmed
   designer decision enters the ledger, and the machine checks each one. A stronger worker may
   find more gaps, and it gains no authority by finding them.

## 15. Open questions

1. **The reading views.** Which sentences and tables a reviewer needs to approve a ledger without
   reading the generated lanes.
2. **Where the component checks run.** Decided (D20, amended): in `pgc-ri2-execution`, never in
   construction. The generator writes a `DBRB` only from a passing record, and the derivation
   measure proves the match. Construction never reads the record (AI-15).
3. **The domain profile's code** (`6c`).
4. **Whether the ledger enters the snapshot.** As a leaf, the ledger travels with what it
   produced, and a consolidation becomes a change proposal that alters only the ledger leaf.
   Outside it, the ledger stays in `pgc-ri2-domains`, the snapshot holds only what
   construction judges, and the derivation record links the two by digest. Consolidation then
   never touches the snapshot. The leaning is outside.
