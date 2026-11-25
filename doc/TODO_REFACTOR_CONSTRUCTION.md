# To Do: Refactor Construction

RI-2 turns a designer's ledger into `.md` artifacts, and construction turns those artifacts into a
sealed snapshot. Today a designer can meet a design mistake late, or never. This document records
what an analysis found, what the owner and the analysis agree on, and the work that moves design
mistakes to the ledger.

## 1. What we agree on

1. **The machine block is the final content.** Each `.json` leaf in a snapshot holds exactly the
   machine block of its `.md` artifact, in canonical form.
2. **Construction adds no meaning.** It judges what people and generators declared.
3. **Sealing stays.** Sealing packages the software so that it can be governed. It writes the
   canonical leaves, the execution plan and the root whose digest is the snapshot's identity.
4. **The design process prevents defective design.** Prevention beats a later cure, so a defect of
   any class a coherence law covers dies at the ledger, where the designer can fix it.
5. **People own wrong design.** A machine cannot tell that a consistent design solves the wrong
   problem. The owner and the run cases catch that.
6. **The semantic and kinetic models become first-class governed objects.** Each is declared,
   sealed in the snapshot and judged like any other artifact (section 5).
7. **A new domain proves the direction.** `webmail` grows into a complete sample domain through
   incremental change requests. Its first slice, `CR_0`, exercises both models from the problem
   statement to a running system.
8. **New artifacts start with no prose.** A tool adds the prose once the refactor proves itself
   (section 6).
9. **RI-2 makes design defects progressively preventable,** through explicit, independently checked
   coherence laws (section 7).
10. **Construction keeps its independent refusal authority.** Neither checker takes a generator's
    word for its output.
11. **The release package is the one thing people version and move.** It carries a sealed snapshot
    and its requirements under one digest, and each release links to the one before it (section 10).

Two terms keep this clear:

| Term | Meaning | Who stops it |
|---|---|---|
| **Defective design** | The answers contradict each other, leave a gap, or name something that does not exist | The ledger's rules |
| **Wrong design** | The answers agree with each other, and solve the wrong problem | The owner and the run cases |

## 2. What the analysis found

### The `.md` and the `.json` hold the same governed content

A comparison of all 102 artifacts in the Collatz snapshot found 102 equal. The `.md` also holds the
title, the summary and the reasoning. That prose is 215,607 of the registry's 428,495 characters.
Construction ignores the prose, so prose can drift from its machine block.

### Construction is mostly a validator

| Part of `pgc-ri2-construction` | Lines | Job |
|---|---|---|
| `check`, `conditions`, `fields` | 1,171 | Validate |
| `seal`, `record` | 343 | Write the leaves, the root and the record, and accept a sealed snapshot |
| `plan` | 212 | Turn names into the integer addresses the runtime dispatches on |
| `yaml`, `value`, `main` | 310 | Read the input and run the command |

Speed is not the problem. Validating the genesis takes 0.019 s, and validating and sealing it takes
0.026 s. Validating the Collatz bindings change takes 0.116 s.

### Construction caught none of the design mistakes

A test planted 11 realistic designer mistakes, one at a time, in a scratch copy of the Collatz
ledger. Each ran through the whole chain, to the run cases.

| First layer that stopped the mistake | Mistakes |
|---|---|
| Ledger check | 2 |
| Generators, two of them with a raw `KeyError` | 5 |
| Construction | 0 |
| Component checks and run cases | 0 |
| Nothing: the mistake sealed and passed 24 of 24 run cases | 4 |

This result understates what construction is meant to do. The rows that should judge several of
these mistakes, including GC-15, CP-13 and CP-2, are still `pending`. Of construction's 220 rows, 58
are pending, so construction does not yet evaluate them.

### Where each kind of check earns its place

| Check | Value today |
|---|---|
| Catching design mistakes | Construction caught 0 of 11, with 58 of its 220 rows still pending |
| Catching a hand edit of a generated file | Derivation already catches it for a domain |
| Catching a generator bug | Construction refuses the 6 planted behavior defects. Derivation compares a generator with itself, so it cannot see one |
| Judging hand-written platform policy | Construction refuses the 40 planted platform defects. The Python reference checker is the only other reader |
| Sealing | Essential |
| Recording the decision | Required for conformance (EV-2) |

### The ledger checks shapes more than relations

The ledger check confirms each answer's shape and a few hard-coded references. The domain template
has a slot for declared rules, the `when` fact, and none of its 24 questions uses it.

## 3. The rules the ledger needs

| Rule | The ledger refuses an answer unless | Connects |
|---|---|---|
| R1 | every capability outcome has exactly one ending | O-1, C-2 |
| R2 | every ending leads to a declared outcome | O-1 |
| R3 | every declared outcome can be reached | O-1, O-2, C-3 |
| R4 | every optional input states its default | O-1 |
| R5 | every failed effect shows a declared outcome | C-3, O-1 |
| R6 | every binding names a real capability | M-1, C-2, C-3 |
| R7 | every type comes from a closed list | C-2 |
| R8 | the owner holds a domain role, never a platform role | B-1 |

A throwaway prototype of these rules, together with the existing ledger check, stopped all 11
mistakes. The real Collatz ledger passed with no false alarm.

| Planted mistake | Stopped today by | Stopped by |
|---|---|---|
| An ending names an outcome the operation lacks | case generator | R2 |
| A capability outcome has no ending | behavior generator, crash | R1 |
| A capability gains an outcome with no route | behavior generator, crash | R1 |
| An operation declares an outcome nothing reaches | **nothing** | R3 |
| A capability takes an input nobody supplies | ledger check | existing check |
| An effect runs after an unknown outcome | ledger check | existing check |
| A binding names a capability that does not exist | binding generator | R6 |
| A type is misspelled | behavior generator | R7 |
| A required input becomes optional with no default | **nothing** | R4 |
| A failed effect shows an unknown outcome | **nothing** | R5 |
| The owner claims to be the platform | **nothing** | R8 |

The prototype has three limits:

- It covers one domain with one operation. It pools outcomes across operations, and a larger domain
  needs each rule per operation.
- R8 only looks for the word "platform". A real rule needs a declared list of roles.
- The 11 mistakes are a sample chosen by hand. They show the pattern and prove no general claim.

R1 to R8 patch the symptoms that this one test found. Section 5 replaces them with general laws over
the semantic and kinetic models.

## 4. What prevention can reach

Construction has 34 distinct refusals. They fall into three groups.

**Form (11).** A correct generator rules these out for a domain:
`candidate_declares_no_identity`, `candidate_has_no_block_or_more_than_one`,
`candidate_differs_from_proposal`, `declaration_field_not_defined_by_kind`,
`declaration_value_misfits_contract`, `envelope_field_missing_or_unlisted`,
`identity_kept_while_canonical_form_changed`, `kind_absent_or_unregistered`,
`proposal_carries_policy_artifact`, `two_candidates_declare_one_identity`,
`version_raised_without_semantic_change`.

**References (8).** A correct ledger and generator rule these out for a domain:
`authority_lacks_jurisdiction_over_subject`, `governance_assertion_missing_where_kind_requires`,
`governed_by_names_an_element_without_authority`, `reference_has_no_exact_match_in_index`,
`reference_outside_category_contract`, `reference_to_superseded_identity`,
`step_input_unresolved`, `transform_reaches_an_effecting_capability`.

**Platform policy (15).** These judge the policy people write by hand, so a domain ledger cannot
prevent them:
`authority_not_constituted`, `classification_misses_the_evidence_floor`, `condition_has_no_home`,
`governing_relation_ends_disagree`, `obligation_without_assertion`,
`placement_role_outside_environment`, `profile_authority_governs_its_own_subjects`,
`projection_contract_misnamed_or_shared`, `read_surface_leaves_a_question_unanswered`,
`read_surface_reach_unstated`, `row_form_and_evidence_disagree`,
`selected_projection_has_no_contract`, `two_authorities_claim_one_decision`,
`vocabulary_and_registry_disagree`, `vocabulary_not_named_by_profile`.

## 5. The semantic and kinetic models

A defect in a design is a failure of coordination among artifacts. Coordination needs something
shared to coordinate on. Palantir's Ontology offers a useful frame: **semantic** elements are the
nouns (objects, properties, links), and **kinetic** elements are the verbs (actions, functions).
The PGC standard already holds the same idea in its transition `S → S′` (`1b` §3, §4).

| Part | Question | Palantir | PGC standard | RI-2 today |
|---|---|---|---|---|
| **Semantic** | What exists? | Objects, properties, links | Governed state `S` | No domain kind declares a business object |
| **Kinetic** | What can change it? | Actions, functions | Transition `S → S′` | Strong machinery (`DBIN`, `DBWF`, `DBCC`, `DBCT`, `DBCS`, `DBRB`, `DBTI`, `DBTE`). A verb need not name the noun it changes |
| **Governance** | Who may, under what rule? | Dynamic security | Closure `C` | The policy lanes, RI-2's strongest part |

This document says "semantic model" and "kinetic model". The standard's `2b` already uses "ontology"
for the governance kinds, and one word keeps one meaning.

### What RI-2 has today

- **The ledger already asks for nouns.** Question C-1 holds a state's fields, identity, lifecycle and
  writers. No generator turns that answer into an artifact.
- **A side effect names its store as a plain word.** Nothing checks that word against a declaration.
- **The runtime holds no governed domain state.** It appends to external places. `PBST` declares store
  classes and one transaction per execution, and the runtime implements neither for a domain.
- **Collatz needs no object.** Its result log is an external effect, so its empty C-1 is correct.
- **The standard asks for more.** A domain declares its stores (`6c` §5). Every store has a declared
  owner, and only a declared, authorized transition writes it (`3a` §6.2).

### What first-class status buys

- **Governance:** a change to a noun is a governed change, with versions and supersession.
- **Inspection:** the inspector can answer "what writes a contact?" and "what can remove a contact?"
  from the sealed snapshot.
- **Enforcement:** construction judges the models, and the runtime refuses a write outside its
  declared action.
- **Dependence between domains:** one domain depends on what another declares (DP-8).
- **Less code:** declared platform capabilities can serve plain create, read, update and remove, so
  those actions need no domain module.

### Proposed kinds

| Code | Kind | Lane | Category | Declares |
|---|---|---|---|---|
| `DPOT` | object type | domain policy | definitional | Fields, their types and roles, the identity definition, store class, store owner, object owner, lifecycle states and transitions |
| `DPLT` | link type | domain policy | definitional | The two object types, cardinality, what happens when one side goes |
| `DBIN` | intent, extended | domain behavior | contractual | Binds one operation to its action: the complete set of affected objects, and for each its change, source and destination states, and written fields |

- **Nouns seal first.** Policy seals before behavior, so every verb can claim the nouns it acts on.
- **Verbs know nouns, and nouns stay ignorant of verbs.** A definitional kind references only
  definitional kinds, so an object type stays stable as actions come and go.
- **`DBIN` carries the action.** Each operation already has one `DBIN`. A separate action kind would
  add a second artifact per operation with little new meaning today.
- **A person decides the models in the ledger.** The machine generates the artifacts, and nobody
  edits them.
- **Each new kind is a vocabulary revision** (`2d` §6): its meaning, category, kind contract,
  registration and an admitting determination.

### Field roles and identity

Each field of an object type holds one role:

| Role | Meaning | Example on `contact` |
|---|---|---|
| Identity | Names the object, and never changes | `contact_id` |
| Attribute | Describes the object, and may change where an action declares it | `email_address` |
| Lifecycle | Holds the object's current state | `state` |

An identity takes one of three forms: a single field, a composite of fields, or a platform-assigned
identifier. The platform records an assigned identifier as a captured input, so a replay gives the
same value (EX-17).

### Operation and action

- An **operation** is a business request that someone outside can invoke.
- An **action** is the declared state change the system performs in response.
- A `DBIN` binds one operation to its action. The first implementation keeps this one-to-one, and
  the design assumes it may later change.
- **An action declares its complete set of affected objects.** Removing a contact group declares
  the group and every membership it ends.
- **The whole action commits as one transaction** (SM-7a). A declaration of each change alone would
  leave the business transaction undeclared.

### Three kinds of owner

| Name | Means | Declared in |
|---|---|---|
| `domain_owner` | The person accountable for the domain's declarations | Ledger B-1 |
| `store_owner` | The authority that controls who writes a store (`3a` §6.2) | `DPOT` |
| `object_owner` | The field or link that identifies who owns one record | `DPOT` |

A `contact` belongs to an account, and the account identifies its owning person. Authorization on
a record answers four questions before the system permits the transition: which record, who owns it,
who is asking, and which operation they invoke.

### Platform-served create, read, update and remove

**Platform-served storage realizes declared domain operations, and adds nothing to them.** It creates
no operation, grants no permission, and makes no state change a domain has not declared. A plain
action therefore still has:

- declared authorization, checked on the record;
- declared fields and transitions;
- one atomic commit;
- an evidence record for every write.

These operations run as declared platform capabilities (`PBCS`), reached through a governed step.
The runtime gains no shortcut, because a runtime originates no behavior (RT-1, RT-11).

### When a separate action kind earns its place

A separate kind has real strategic value in four situations:

| Trigger | Why a separate kind helps |
|---|---|
| **Several entrances, one effect** | A web page, a scheduled job and another domain all remove a contact. Each has its own request, and all share one declared effect |
| **Composition** | An operation assembles reusable actions, so each law applies to a small unit |
| **Independent change** | A request gains an optional field, and the action's identity and meaning stay put |
| **Exposure between domains** | Another domain depends on a declared action without touching this domain's entrance |

The `webmail` slice needs none of these yet. **RI-2 promotes the action to its own kind when the first
trigger fires.** The move stays cheap: people decide actions in the ledger, so a generator change and
one reseal produce the new kind.

### Coherence laws

| Law | Every design must satisfy | Replaces | Home |
|---|---|---|---|
| S1 | Each object type declares exactly one identity. The identity stays stable across every permitted transition, and no mutable field can alter it | | Kind contract |
| S2 | Each field has a type from a closed list | R7 | Kind contract |
| S3 | Each link joins two declared object types and states its cardinality | | Kind contract |
| S4 | Each declared state is reachable from a declared initial state through declared transitions. Each non-final state has an outgoing transition. Final states are declared | | Kind contract |
| K1 | Each action touches only declared objects and fields | | EX-8 |
| K2 | Each action's state change is a declared transition with a source and a destination, and each transition has an action | | Kind contract |
| K3 | Each action is total: every outcome is routed and reachable | R1, R2, R3, R5 | GC-15, CP-13; reachability in the kind contract |
| K4 | Each input feeds a declared field or term, and an optional input states its default | R4 | EX-7 |
| K5 | Each declared change has a real capability behind it, and a workflow writes only what its action declares | R6 | CP-8, EX-9 |
| K6 | Each action declares its complete set of affected objects, and that set commits as one transaction | | SM-7a |
| G1 | Each action names who may call it, and each object type names its store owner | | DP-7, EX-9 |
| G2 | A `domain_owner` holds a domain role, never a platform role | R8 | Kind contract |
| G3 | An action on a record checks that the caller may act on that record | | Kind contract |

**S4 judges structure.** It proves that a path exists in the declared graph. A guard may still close
that path for business reasons, and a general checker cannot decide every such case. So each declared
transition needs at least one run case that takes it, and the run cases prove business reachability.
A design may declare several initial states.

### Two classes of rule

| Class | Examples | Governing source |
|---|---|---|
| **Structural coherence** | Identity, valid links, lifecycle soundness, transition completeness | Platform: kind contracts and platform constitution rows |
| **Domain business rules** | Who may change a contact, what a contact must hold | Domain ledger and domain constitution |

**A domain cannot weaken a platform coherence law.** A business rule may only add to it.

### One rule set, independent readers

**The laws live once, and independent readers evaluate them.** The standard requires one declaration
when a rule set has two readers, and requires that their divergence be detectable (TR-24).

| Activity | Reads | Establishes |
|---|---|---|
| **Ledger validation** | The designer's answers, before generation | The declarations satisfy the laws. A refusal names the question |
| **Derivation validation** | The generated artifacts, beside the answers | The generator carried the design faithfully |
| **Construction validation** | The proposal, against the sealed baseline | The proposal is admissible under the governing requirements |

**Both readers evaluate the laws over one neutral model view** of objects, links and actions. The
ledger check builds its view from the answers. Construction builds its view from the artifacts.
Neither calls a generator or shares its assumptions. When the two views of one design differ, a
generator has a bug. Derivation gains the check it lacks today, because it currently compares a
generator only with itself.

### The pilot: `webmail`, starting with `CR_0`

`WEBMAIL_PROBLEM_STATEMENT.md` holds the problem and the strategic plan. Webmail grows into a complete
sample domain through incremental change requests. The person's mail provider keeps the mail. The
service keeps accounts, contacts, identities, signatures and settings. An account stands for one
mailbox.

**`CR_0` is accounts and an address book.** It gives the models real objects to own and has no outside
dependency, so a failure stays easy to isolate. Nothing in it is discarded when real mail arrives in
`CR_1`.

| Model | `CR_0` content, which the ledger dialog settles |
|---|---|
| Objects | `account`, `contact`, `contact_group` |
| Links | A contact belongs to an account. A group belongs to an account. A contact joins groups |
| Actions | Sign in, which creates the account on first use; add, view, change and remove a contact; organize contacts into groups |
| Key rule | Only a record's `object_owner` may read or change it |

`CR_0` forces these platform additions, each as its own governed change:

- a governed domain store, with create, read, update, remove and list;
- one atomic commit across several records;
- authorization on a record, for law G3.

`CR_1` forces four more: reads from outside, credential handling, an outbound path to the provider,
and a separate provider copy for captured inputs, with its own retention rule.

**An address book may hold little lifecycle.** S4 and K2 then get thin evidence from `CR_0`, and their
full test arrives with the mail lifecycle in `CR_2` and `CR_3`. The regression reports this coverage
as it stands.

The `local_unsigned` platform identifies a caller by a declared name. The slice's security cases
therefore test the authorization model. They test neither authentication nor production security.

### What the slice must demonstrate

| Case | Proves |
|---|---|
| A contact keeps its identity when its attributes and state change | S1 |
| A field has an invalid type | S2 |
| A contact names an undeclared account | S3 |
| A link breaks its cardinality | S3 |
| A lifecycle state is unreachable | S4 |
| A non-final state has no exit | S4 |
| An action changes an undeclared field | K1 |
| A transition has no action | K2 |
| An action leaves an outcome unrouted | K3 |
| An optional input has no default | K4 |
| A workflow attempts an undeclared write | K5 |
| A change across several records fails partway through, and no record changes | K6 |
| An unauthorized caller invokes a valid operation | G1, G3 |
| A caller reads another account's contact | G3 |
| A caller tries platform-served storage to bypass authorization or a transition | G3, K2 |

## 6. Prose

**New artifacts hold a title and a machine block until the refactor proves itself.** A tool then
writes the prose from each machine block. This avoids rewriting prose while the design still moves.

A test removed the prose from all 89 platform artifacts in a scratch copy, and the genesis sealed to
the same identity, `db9588c8…`. Prose can leave and return with no change to any snapshot.

| Source of the prose | Files | Characters |
|---|---|---|
| Platform, written by hand | 89 | 207,282, of which kind contracts hold 95,043 and constitutions 58,197 |
| Domain, generated | 14 | 8,468 |

- **Existing prose stays.** Constitutions hold reasoning that a machine cannot rebuild.
- **Workers read only the machine block** of an artifact during the refactor, which saves tokens.
- **The reason for a rule stays in the data,** in a field such as `means`, `reason` or `because`. So
  the new artifacts lose no reasoning.
- **Generated prose is a reading view.** The tool writes it to the gitignored `views/` folder, so it
  cannot drift from its machine block.

## 7. The claim

RI-2 makes design defects progressively preventable through explicit, independently checked
coherence laws. The claim RI-2 can prove is:

> Every design-defect class covered by a declared coherence law is rejected during ledger
> validation, before construction. The regression suite demonstrates this property for each
> declared law. Undeclared defect classes remain outside the guarantee.

The claim leaves out:

- a wrong design, which people and the run cases catch;
- a class of defect that no law covers yet;
- a law that is itself wrong or incomplete;
- a bug inside a component's code, which the checks catch only where the cases reach it;
- the 149 of 325 enforcement rows that are still pending.

### The evidence

Each law has a positive case, a negative case, boundary cases where they apply, and a mutation of its
enforcement.

- **The positive case is a real ledger.** Webmail and Collatz serve, so RI-2 builds no synthetic
  working domain.
- **A negative case is one small edit to a real ledger,** carrying one defect.
- **A weakened law is caught by its negative case.** Both readers share the law, so a weakened law
  weakens both, and only a case that stops being refused reveals it.
- **A broken reader is caught by parity.** One reader then disagrees with the other.

The regression reports four measures, and never one percentage:

| Measure | Meaning |
|---|---|
| Law coverage | The laws that cases exercise |
| Defect detection | The planted defects the laws reject |
| Mutation detection | The weakened or removed checks that the cases reveal |
| Escapes | The defects that reach construction or execution |

Each escape becomes a new law, so the set of preventable defects keeps growing.

## 8. The standard

**The refactor can start with no change to the standard.** The standard already permits new kinds
and already requires most of the kinetic discipline. It is silent on state coherence, so one small
declared revision should follow once `webmail` proves the laws.

### What the standard already requires

| Need | Standard |
|---|---|
| Admit new kinds, with no ontology revision | GO-12, `2d` §6, `6c` §8 |
| K1: write only through declared transitions | EX-8, EX-9, `3a` §6.1 |
| K3: route every outcome | GC-15, EX-18, CP-13 |
| K4: resolve inputs from declared references | EX-7, CP-5 |
| K5: reach effects through declared capabilities | CP-8, CP-9, EX-10 |
| G1: give each store an owner, and authorize its writes | `3a` §6.2, EX-9, DP-7 |
| Commit a transition whole | SM-7a |
| Treat a value read from outside as a captured input | EX-17, CP-12 |

RI-2 has not yet enforced several of these. The rows for GC-15, CP-13, CP-2, EX-8, EX-9, DP-7 and
SM-7a are `pending`. The coherence laws give those rows their first enforcement.

### Where the standard is silent

| Law | What the standard leaves out |
|---|---|
| S1 | `3a` §6 says declarations settle which entities are stored. It leaves open what such a declaration holds, including the entity's identity |
| S3 | Relations between entities, and their cardinality |
| S4, K2 | Lifecycle soundness. The standard requires declared transitions, and sets no test that they form a coherent whole |
| K3, in part | The standard requires a route for each outcome. It leaves open whether each declared outcome must be reachable |
| G3 | Authorization on a record. A rule over `(S, π)` can state it, and no requirement asks for it |

### Why the silence matters

Each row of a platform constitution names a requirement of the standard, and the census requires
each constitution to decide exactly its part's requirements. A profile adds requirements only at an
extension point the standard declares (`6a` §3). So a law with no requirement behind it needs another
home.

### The recommended path

1. **A law with a requirement behind it fills that requirement's pending row.**
2. **A law with none lives in the kind contract of the kind it judges.** The standard permits a new
   kind (GO-12), and the kind's contract defines a valid instance. A breach is the existing refusal
   `declaration_value_misfits_contract`. Kind contracts are platform policy, so a domain cannot
   weaken them.
3. **Each gap becomes a finding against the standard,** with the evidence `webmail` produces.
4. **One declared revision follows the slice.** It covers entity declarations (`6c` §5), state
   coherence (`3a` §6, `4a`) and authorization on a record.
5. **The revision states properties and never forms.** The standard belongs to no realization, so it
   names neither "kinetic", nor `DPOT`, nor the ledger.
6. **The revision joins a planned reseal.** Each platform constitution names the standard's revision,
   so a new revision reseals the genesis.

## 9. The proposed approach

The designer works only with the ledger and the `.md` artifacts. One command does the rest:

```text
problem → ledger (the designer decides) → .md artifacts (the designer reads)
                                               │  build <domain>
                                               ▼
                   a sealed, running snapshot, or a refusal with its cause
```

### Milestones

Each milestone isolates one kind of failure. Collatz stays in the regression at every milestone, and
proves that the models force no object onto a domain that needs none.

| Milestone | Deliverable | Accepted when |
|---|---|---|
| M0 | Rollback point | Every repository carries the tag `pre-refactor` |
| M1 | The `webmail` `CR_0` ledger | The owner has confirmed the problem, boundary, operations, state and terms |
| M2 | Semantic model | `DPOT` and `DPLT` are generated and independently validated |
| M3 | Kinetic integration | `DBIN` correctly references the semantic objects |
| M4 | Coherence laws | Each law passes its positive cases and refuses its negative cases |
| M5 | Ledger prevention | The original 11 mistakes and the expanded mutations stop at the ledger |
| M6 | Stateful slice | The `CR_0` model and transitions pass their run cases |
| M7 | Runtime enforcement | No undeclared or unauthorized state change occurs, through any path |
| M8 | Unified build | One command produces the final sealed executable snapshot |

### The build as a state machine

| Stage | Does |
|---|---|
| 1. Declare | The designer confirms the ledger |
| 2. Derive | Generators write the semantic model, policy, behavior and contracts |
| 3. Validate | Ledger checks, derivation checks, coherence laws and baseline checks run |
| 4. Admit and seal declarations | Construction admits the design and seals policy and behavior |
| 5. Realize | Components are built, checked and bound |
| 6. Final admission and seal | Construction admits the bindings into the executable snapshot |
| 7. Execute and record | The run cases run, and each run writes evidence |

**A declaration can be admitted before its implementation exists. A snapshot runs only after every
binding is admitted.** The runtime already enforces this: it refuses the Collatz behavior snapshot,
which has no bindings.

### Refusals carry their cause

Every refusal carries its originating artifact, the violated requirement, the relevant ledger
references and a failure classification:

| Cause | The refusal points to |
|---|---|
| Invalid designer declaration | The ledger question |
| Generator defect | The generator |
| Stale or inconsistent baseline | The baseline and the proposal |
| Construction or platform defect | The responsible component |

A generator replaces each raw exception with a structured refusal, and keeps the exception as
diagnostic evidence. An implementation failure never reads as a designer's mistake.

### The authoring contract

**The ledger's process stays independent of its worker.** A worker may elicit, organize, translate
and propose. Only answers the designer authorizes enter the ledger. The same approved decisions,
template and baseline produce the same ledger and the same generated artifacts, whoever the worker
is (TR-13).

The decision log already records the designer's words, who confirmed them and which worker recorded
them. It gains an `origin` for each answer:

| Origin | Meaning |
|---|---|
| `designer_supplied` | The designer stated the decision |
| `designer_confirmed_translation` | A worker proposed the wording, and the designer confirmed it |
| `pgc_constraint` | A PGC rule fixes the answer |
| `baseline_fact` | The sealed baseline supplies the answer |

### The work

**M0: Protect the starting point**

- [x] Push `dev/2` in every repository and tag it `pre-refactor`. `instance-1` lacks later work such
      as D30.

**M1: Start from the problem**

- [ ] Add `origin` to the decision log.
- [ ] Write the `CR_0` problem, boundary, operations, state and terms in the `webmail` ledger with
      the owner, before any new kind or tool exists.
- [ ] Add the ledger questions the models need, such as links and field roles, and publish a new
      template version.

**M2 and M3: Declare the models**

- [ ] Write the meaning and kind contracts of `DPOT` and `DPLT`, and the extended `DBIN`, as machine
      blocks with no prose.
- [ ] Build the change request tools: apply a `CR_<n>_DIFF_<NAME>.md`, and merge it into
      `CR_<n>_FULL_…`.
- [ ] Decide item R10 of `ARCHITECTURE_REVIEW.md` with the owner.
- [ ] Revise the kind vocabulary as a platform change request. Carry items R9 to R11 of
      `ARCHITECTURE_REVIEW.md` in the same genesis reseal, because each reseal makes every domain
      redraft (D19).
- [ ] Carry stages P1 and P2 of section 10 in that same reseal.
- [ ] Generate `DPOT`, `DPLT` and the extended `DBIN` from the ledger.
- [ ] Keep Collatz valid with no object types.

**M4 and M5: Prevent defects at the ledger**

- [ ] Confirm that the condition language can state every law. Add only what a law needs.
- [ ] Confirm that a kind contract can hold conditions, and that a breach reports
      `declaration_value_misfits_contract`.
- [ ] Define the neutral model view of objects, links and actions.
- [ ] Have the ledger check build that view from the answers, and construction build it from the
      artifacts.
- [ ] Have derivation compare the two views.
- [ ] State each law once. Fill the pending standard rows, and put the rest in kind contracts.
- [ ] Write each law per operation, so that a domain with several operations works.
- [ ] Declare the list of roles that G2 reads, and the closed list of types that S2 reads.
- [ ] Move the ledger check's hard-coded relations into declared conditions.
- [ ] Add the 11 mistakes and the cases of section 5 as one-edit mutations of the real ledgers.
- [ ] Report the four measures of section 7 in the regression.

**M6 and M7: Build the webmail slice**

- [ ] Add the governed domain store, atomic commit and record authorization to the platform.
- [ ] Serve plain create, read, update and list through declared platform capabilities.
- [ ] Run the slice on the runtime, with run cases that assert the resulting state.
- [ ] Give each declared transition at least one run case that takes it.
- [ ] Prove that platform-served storage cannot bypass authorization or a transition.
- [ ] Serve a small address book page through the existing web edge.

**M8: Reduce the steps a person runs**

- [ ] Replace each raw crash in a generator with a structured refusal.
- [ ] Have each generator write a version from the baseline comparison, so that a change cannot
      trigger the two version refusals. The artifact version revision of section 11 removes this
      item.
- [ ] Build `build <domain>` as the state machine above.
- [ ] Write each construction proposal as a by-product of `build`. The manifest stays, because
      nothing enters construction by discovery (GC-4).
- [ ] Find out whether policy and behavior can seal together. Bindings stay separate, because the
      component checks run against the sealed behavior.
- [ ] Classify each refusal by its cause, and link a designer's defect to its ledger question.

**Treat platform policy the same way**

- [ ] Sort the 15 platform refusals into those a platform ledger rule can prevent and those only
      construction can judge.
- [ ] Add the preventable ones to the platform ledger template.

**After the refactor proves itself**

- [ ] Build the tool that writes a reading view from each machine block.
- [ ] Compare those views with the hand-written prose, and decide which prose to retire.
- [ ] Record the gaps of section 8 as findings, and propose one declared revision of the standard.

### Scope limits

The refactor holds these lines:

1. It adds no separate action kind until a trigger of section 5 fires.
2. It adds no graphical modeling language.
3. It keeps existing prose until generated views have been compared with it.
4. It leaves the standard unchanged until the slice supplies evidence, apart from the artifact
   version revision of section 11.
5. It keeps construction's independent validator.
6. It gives platform-served storage no privileged path.
7. It keeps the semantic model about governed business objects and their transitions. Physical
   database design stays outside it.
8. It builds no synthetic working domain. A test case is one defect in a real ledger.
9. It keeps ledgers, decision logs and runtime digests out of snapshot identity.

### Done when

- [ ] Every defect of a class a law covers stops at the ledger, with the question to fix.
- [ ] A designer goes from an answered ledger to a running domain with one command.
- [ ] Every refusal states its cause, and construction keeps its independent authority.
- [ ] The inspector answers what writes each object and what moves it between states.
- [ ] The `webmail` `CR_0` slice runs from the browser, and its run cases pass.
- [ ] The regression reports law coverage, defect detection, mutation detection and escapes.
- [ ] `regression.sh --clean` passes and reproduces every file.
- [ ] A person copies a release package to an empty folder, then verifies, reads and runs it with
      only the inspector and a runtime.
- [ ] Each change request after the genesis reseal adds one release to an unbroken chain.

## 10. The release package

**A release package is the one thing people version and move.** It holds a sealed snapshot and the
requirements behind it, under one digest. A person needs only the inspector and a conforming runtime
to verify, read and run it.

### Two roots

```text
release package                  release identity, covers everything below
├── predecessor                  the previous release's identity
├── snapshot                     snapshot identity, covers what executes
│   ├── policy and behavior
│   ├── platform profile
│   ├── bindings
│   └── WebAssembly modules
├── requirements                 ledgers, decision logs and change requests
├── reading views                prose written from the machine blocks
├── evidence                     construction, component check and run case records
└── runtime attestations         each tested runtime and its results
```

**The snapshot holds what executes, and the release package holds what explains it.** Two facts
force this split:

- The standard keeps a dossier out of the governed system and out of every baseline (TR-1, `4d`
  §2).
- A ledger inside the snapshot would tie identity to wording. Fixing a typo in a ledger would then
  re-identify a system whose behavior never changed.

The release identity still covers both parts, so one digest proves the whole package.

### How the package meets each goal

| Goal | Decision | Why |
|---|---|---|
| One versioned release | People name a release by its identity | One digest covers the whole package |
| No artifact versions | The release becomes the only version, through a declared standard revision | Section 11, item 5 |
| No upstream strings | The snapshot holds its modules | Today it holds none. Its 3 modules (75,316 bytes) sit in `modules/`, and SN-4 requires execution closure |
| No prose in artifacts | The package carries generated reading views | Section 6 |
| All requirements travel | The package carries every applicable ledger | The profile is already a snapshot leaf |
| A link to the runtime | The snapshot declares what it needs, and the package lists tested runtimes | See below |
| Full history | Each release names its predecessor | See below |

Running and inspecting need no repository. Rebuilding still needs the tools, so the package records
the digest of each tool that produced it.

### The link to the runtime

A runtime digest inside the snapshot would conflict with the standard. One snapshot runs on many
conforming runtimes, and replacing a runtime changes no governed consequence (RT-12, SN-11, `3c`
§10). A runtime patch would also change the identity of every snapshot. So the link has three parts:

1. **The snapshot declares what it requires:** its format, plan version, host imports and profile.
   Its identity covers this declaration.
2. **The runtime declares what it supports,** and refuses a snapshot it cannot honor before anything
   executes.
3. **The package lists each tested runtime,** with its digest and run case results. A deployment may
   choose to accept only the runtimes on that list.

A digest proves which runtime ran. The run cases prove that it conforms.

### The release chain

The snapshots already link through `baseline`, which their identity covers. Today they form a tree:

```text
db9588c8 genesis
├── 1e228c0e evidence change
└── 2377dbd7 policy → d6c3b56f behavior → d9c352e3 bindings
```

**Each change request produces one release, and each release names its predecessor.** One change
request may pass through three seals: policy, behavior and bindings. Those seals remain build stages
inside the release, and the chain links the releases.

**The chain starts after the refactor's one genesis reseal.** A reseal re-identifies every
descendant. From then on, each fix arrives as a new change request on top of the chain.

**The package holds the link between a snapshot and its record.** A construction record names the
snapshot it sealed, so a snapshot cannot name its own record without a cycle.

**A published head makes the chain tamper-evident.** Someone who rewrites every link produces a
chain that still verifies. So each release publishes its identity outside the package, in a signed
tag. The `signed_federated` platform can later sign each release itself.

### What this packaging requires

| Rule | Requirement |
|---|---|
| RP1 | The snapshot holds every module as a component leaf |
| RP2 | The runtime loads modules only from the accepted snapshot |
| RP3 | The snapshot declares what it requires of a runtime, and the runtime refuses a mismatch before executing |
| RP4 | Snapshot identity covers only governed content |
| RP5 | The package root lists each member by digest, and verification refuses a missing, altered or unlisted member |
| RP6 | The release identity covers each record's determinative part, so a rebuild reproduces it (D30) |
| RP7 | Each release names one predecessor, and each system has one head |
| RP8 | Each change request produces exactly one release |
| RP9 | The chain leaves out operational records, provider copies and credentials |
| RP10 | A governed deletion may remove a member's content and keeps its digest (SU-8, SU-12) |
| RP11 | Each release publishes its identity outside the package |
| RP12 | A public copy may withhold decision logs, which hold people's names and words, and keeps their digests |
| RP13 | Construction re-admits every artifact for each release, and each release reruns every run case |
| RP14 | The package lists each changed artifact, and the verifier recomputes that list from the two release roots |

### Stages

| Stage | Deliverable | Joins | Accepted when |
|---|---|---|---|
| P1 | Modules as component leaves | The genesis reseal | The run cases pass with `modules/` deleted |
| P2 | The declared runtime requirement | The genesis reseal | A runtime lacking a required import refuses before executing |
| P3 | The release package and its verifier | After M8 | The package verifies and runs from an empty folder, and any altered member is refused |
| P4 | The inspector reads the package | After P3 | The inspector traces an artifact back to its ledger question |
| P5 | The release chain | The first change request after P3 | Altering a past release breaks verification, and construction refuses a second head |
| P6 | Runtime attestations | After P5 | The package lists each tested runtime with its results |

## 11. Still open

The owner decides each item when the work reaches it.

1. **Prose drift.** Construction ignores the prose around a machine block. Generated views solve this
   for new artifacts. Hand-written platform prose still has no check that it agrees with its block.
2. **The Collatz baseline.** Collatz builds on the genesis, so its snapshot leaves out
   `PBEV_LOCAL_UNSIGNED_V1`, the evidence hash-chain change sealed in `1e228c0e…`. The owner decides
   whether Collatz should build on that change.
3. **One chain or several.** A chain has one head per system. The recommended design gives Collatz
   and `webmail` a chain each, both starting from one platform release. The owner decides.
4. **Hand-written platform prose in the package.** Constitutions and kind contracts hold 153,240
   characters of reasoning that no ledger holds. The owner decides whether the package carries that
   prose as it stands, or the reasoning moves into machine-block fields during the genesis reseal.
5. **Artifact versions.** The direction is to remove them and let the release carry the only version.
   Today 102 artifacts declare version 0 and one declares version 1. A declared standard revision
   changes the envelope (`2c`), identity (`4c` §2.4, ID-5), supersession (`4e`) and KV-8.
   - **An artifact keeps its name when its content changes.** The previous release holds the earlier
     content.
   - **Construction re-admits the whole package for every release,** so no tool has to work out
     which artifacts a change affects. Today construction judges each changed artifact alone, and
     reruns only the composition rules over every leaf. That rerun takes 0.07 s for 107 leaves.
   - **The policy in force judges the change, and the resulting policy judges the whole package.** A
     stricter rule that refuses an older artifact stops the release until someone fixes it.
   - **Every release reruns every run case.** Re-admission proves that each artifact still satisfies
     the rules. The run cases prove that behavior still holds when something it refers to changes
     meaning.
   - **The package lists each changed artifact** for the owner and auditors. The verifier recomputes
     that list from the two release roots.
   - **Three refusals retire:** `identity_kept_while_canonical_form_changed`,
     `version_raised_without_semantic_change` and `reference_to_superseded_identity`.
   - **This item decides before the genesis reseal.** The registry holds 576 names with a `_V<n>`
     suffix, and a later removal would force a second reseal.
6. **A requirement seed.** A machine could write a seed from each ledger that holds only the answers
   generators read, with no wording, names or reasoning. Its digest then changes only when a
   requirement changes, so the release can cover it and the inspector can read it.
   - **Today's seeds fall short.** Only platforms have them. Each repeats the question wording and
     records the digest of the whole ledger, so a typo in the ledger changes the seed.
   - **One test proves a seed complete.** Any edit outside the seed leaves every generated artifact
     unchanged.
   - **A seed inside the snapshot counts as a projection of the ledger.** The ledger itself stays a
     dossier (TR-1).
