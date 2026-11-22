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
4. **The design process prevents defective design.** Prevention beats a later cure, so a defect dies
   at the ledger, where the designer can fix it.
5. **People own wrong design.** A machine cannot tell that a consistent design solves the wrong
   problem. The owner and the run cases catch that.
6. **The semantic and kinetic models become first-class governed objects.** Each is declared,
   sealed in the snapshot and judged like any other artifact (section 5).
7. **A new domain proves the direction.** A vertical slice of `webmail` exercises both models from
   the problem statement to a running system.
8. **New artifacts start with no prose.** A tool adds the prose once the refactor proves itself
   (section 6).
9. **RI-2 strives for defect-free design.** Section 7 states what RI-2 can claim, and what proves it.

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

### Where each kind of check earns its place

| Check | Value today |
|---|---|
| Catching design mistakes | Construction caught 0 of 11 |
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
- **Inspection:** the inspector can answer "what writes a message?" and "what can move a message to
  trash?" from the sealed snapshot.
- **Enforcement:** construction judges the models, and the runtime refuses a write outside its
  declared action.
- **Dependence between domains:** one domain depends on what another declares (DP-8).
- **Less code:** the platform can serve plain create, read, update and remove from the declarations,
  so those actions need no WebAssembly module.

### Proposed kinds

| Code | Kind | Lane | Category | Declares |
|---|---|---|---|---|
| `DPOT` | object type | domain policy | definitional | Fields and types, identity, store class, owner, lifecycle states |
| `DPLT` | link type | domain policy | definitional | The two object types, cardinality, what happens when one side goes |
| `DBIN` | intent, extended | domain behavior | contractual | Adds what the action does to each object: create, read, update or remove, its state change and the fields it writes |

- **Nouns seal first.** Policy seals before behavior, so every verb can claim the nouns it acts on.
- **Verbs know nouns, and nouns stay ignorant of verbs.** A definitional kind references only
  definitional kinds, so an object type stays stable as actions come and go.
- **`DBIN` carries the action.** Each operation already has one `DBIN`. A separate action kind would
  add a second artifact per operation with little new meaning today.
- **A person decides the models in the ledger.** The machine generates the artifacts, and nobody
  edits them.
- **Each new kind is a vocabulary revision** (`2d` §6): its meaning, category, kind contract,
  registration and an admitting determination.

### When a separate action kind earns its place

A separate kind has real strategic value in four situations:

| Trigger | Why a separate kind helps |
|---|---|
| **Several entrances, one effect** | A web page, a scheduled job and another domain all trash a message. Each has its own request, and all share one declared effect |
| **Composition** | An operation assembles reusable actions, so each law applies to a small unit |
| **Independent change** | A request gains an optional field, and the action's identity and meaning stay put |
| **Exposure between domains** | Another domain depends on a declared action without touching this domain's entrance |

The `webmail` slice needs none of these yet. **RI-2 promotes the action to its own kind when the first
trigger fires.** The move stays cheap: people decide actions in the ledger, so a generator change and
one reseal produce the new kind.

### Coherence laws

| Law | Every design must satisfy | Replaces |
|---|---|---|
| S1 | Each object type has one identity, drawn from its own fields | |
| S2 | Each field has a type from a closed list | R7 |
| S3 | Each link joins two declared object types and states its cardinality | |
| S4 | Each lifecycle state is reachable, and each non-final state has a way out | |
| K1 | Each action touches only declared objects and fields | |
| K2 | Each action's state change is a declared transition, and each transition has an action | |
| K3 | Each action is total: every outcome is routed and reachable | R1, R2, R3, R5 |
| K4 | Each input feeds a declared field or term, and an optional input states its default | R4 |
| K5 | Each declared change has a real capability behind it, and a workflow writes only what its action declares | R6 |
| G1 | Each action names who may call it, and each object names its owner | |
| G2 | An owner holds a domain role, never a platform role | R8 |
| G3 | An action on a record checks that the caller may act on that record | |

### One rule set, two readers

**The laws live once, as conditions in a platform constitution.** The standard requires one
declaration when a rule set has two readers (TR-24). The ledger check evaluates those conditions over
a draft of the generated artifacts, so the designer sees a refusal at the question that caused it.
Construction evaluates the same conditions when it seals. A domain then passes construction unless a
generator has a bug.

### The pilot: a vertical slice of `webmail`

Roundcube, an open-source webmail client under GPL-3.0-or-later, is the functional reference. RI-2
reads its feature list and behavior, and copies no code, skin or name.

Roundcube is an IMAP client, so its mail lives in an outside server. A direct copy would leave the
semantic model with nothing to own. **The slice owns its mailboxes**, and carries mail between
accounts of one system. IMAP and SMTP arrive later, as external effects.

| Model | Slice content |
|---|---|
| Objects | `account`, `folder`, `message`, `mail_item` (one person's copy of a message) |
| Links | A folder belongs to an account. A mail item sits in a folder and points to a message |
| Lifecycle of `mail_item` | `unread` → `read`; `unread` or `read` → `trashed` |
| Actions | `create_account`, `send_message`, `list_folder`, `open_message`, `trash_message` |
| Key rule | Only an item's owner may read or change it |

The slice forces these platform additions, each as its own governed change:

- a governed domain store, with create, read, update and list;
- one atomic commit across several records, because a send writes a message and two or more items;
- authorization on a record, for law G3;
- the send time as a captured input, because a determination never reads the clock.

The `local_unsigned` platform identifies a caller by a declared name. The slice therefore
demonstrates the design, and provides no real login security.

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

**RI-2 strives for defect-free design.** The claim RI-2 can prove is narrower:

> Every declared class of design defect stops at the ledger, before anything seals.

Three things prove it:

- each coherence law has at least one planted defect that it stops;
- the regression reports the laws, their defects and any escape;
- each defect that escapes becomes a new law, so the set of preventable defects keeps growing.

The claim leaves out four things:

- a wrong design, which people and the run cases catch;
- a class of defect that no law covers yet;
- a bug inside a component's code, which the checks catch only where the cases reach it;
- the 149 of 325 enforcement rows that are still pending.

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
| Treat the send time as a captured input | EX-17, CP-12 |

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
extension point the standard declares (`6a` §3). So a law with no requirement behind it has no home
in a platform constitution today.

### The recommended path

1. **The slice states these laws in each generated domain constitution.** A domain may add
   obligations that contradict nothing already applicable (DP-2).
2. **Each gap becomes a finding against the standard,** with the evidence `webmail` produces.
3. **One declared revision follows the slice.** It covers entity declarations (`6c` §5), state
   coherence (`3a` §6, `4a`) and authorization on a record.
4. **The revision states properties and never forms.** The standard belongs to no realization, so it
   names neither "kinetic", nor `DPOT`, nor the ledger.
5. **The revision joins a planned reseal.** Each platform constitution names the standard's revision,
   so a new revision reseals the genesis.

## 9. The proposed approach

The designer works only with the ledger and the `.md` artifacts. One command does the rest:

```text
problem → ledger (the designer decides) → .md artifacts (the designer reads)
                                               │  build <domain>
                                               ▼
                   a sealed, running snapshot, or a refusal that names the ledger question
```

### Protect the starting point

- [ ] Push `dev/2` in every repository and tag it `pre-refactor`. That tag is the rollback point.
      `instance-1` lacks later work such as D30.

### Start from the problem

- [ ] Write the `webmail` problem, boundary, operations, state and terms in its ledger with the
      owner, before any new kind or tool exists.
- [ ] Add the ledger questions the models need, such as links, and publish a new template version.

### Declare the models

- [ ] Write the meaning and kind contracts of `DPOT` and `DPLT`, and the extended `DBIN`, as machine
      blocks with no prose.
- [ ] Revise the kind vocabulary. Batch this genesis reseal with R9 to R11, because each reseal makes
      every domain redraft (D19).
- [ ] Generate `DPOT`, `DPLT` and the extended `DBIN` from the ledger.
- [ ] Keep Collatz valid with no object types.

### Prevent defects at the ledger

- [ ] Confirm that the condition language can state every law. Add only what a law needs.
- [ ] Confirm that a domain constitution's conditions can run before sealing, for the laws with no
      requirement in the standard.
- [ ] State the laws once, as conditions in a platform constitution. Code holds no rules.
- [ ] Have the ledger check evaluate those conditions over a draft of the generated artifacts.
- [ ] Write each law per operation, so that a domain with several operations works.
- [ ] Declare the list of roles that G2 reads, and the closed list of types that S2 reads.
- [ ] Move the ledger check's hard-coded relations into declared conditions.
- [ ] Add the 11 mistakes to the domain's ledger defects, and plant one defect for each new law.

### Build the webmail slice

- [ ] Add the governed domain store, atomic commit and record authorization to the platform.
- [ ] Have the platform serve plain create, read, update and list from the declarations.
- [ ] Run the slice on the runtime, with run cases that assert the resulting state.
- [ ] Serve a small webmail page through the existing web edge.

### Make generators refuse cleanly

- [ ] Replace each raw crash in a generator with a refusal that names the ledger question.
- [ ] Have each generator write a version from the baseline comparison, so that a change cannot
      trigger the two version refusals.

### Reduce the steps a person runs

- [ ] Build `build <domain>`: generate, validate, seal, check the components, bind, seal, run the
      cases and write the derivation record.
- [ ] Write each construction proposal as a by-product of `build`. The manifest stays, because
      nothing enters construction by discovery (GC-4).
- [ ] Find out whether policy and behavior can seal together. Bindings stay separate, because the
      component checks run against the sealed behavior.
- [ ] Translate any refusal from construction into the ledger question behind it, through the
      provenance each generated artifact carries.

### Treat platform policy the same way

- [ ] Sort the 15 platform refusals into those a platform ledger rule can prevent and those only
      construction can judge.
- [ ] Add the preventable ones to the platform ledger template.

### After the refactor proves itself

- [ ] Build the tool that writes a reading view from each machine block.
- [ ] Compare those views with the hand-written prose, and decide which prose to retire.
- [ ] Record the gaps of section 8 as findings, and propose one declared revision of the standard.
- [ ] Move the laws from the domain constitutions to the platform once the revision lands.

### Done when

- [ ] Every planted design mistake stops at the ledger, with the question to fix.
- [ ] A designer goes from an answered ledger to a running domain with one command.
- [ ] A refusal from construction on a domain means a generator bug, never a design mistake.
- [ ] The inspector answers what writes each object and what moves it between states.
- [ ] The `webmail` slice runs from the browser, and its run cases pass.
- [ ] Each coherence law has a planted defect, and the regression reports zero escapes.
- [ ] `regression.sh --clean` passes and reproduces every file.

## 10. Still open

1. **The domain validator.** A generator cannot vouch for its own output, so the recommended design
   keeps the validator as a silent gate. If the owner chooses to trust the generator, the domain
   validator can go, and RI-2 gives up its GC conformance claim for domains.
2. **Prose drift.** Construction ignores the prose around a machine block. Generated views solve this
   for new artifacts. Hand-written platform prose still has no check that it agrees with its block.
3. **The Collatz baseline.** Collatz builds on the genesis, so its snapshot leaves out
   `PBEV_LOCAL_UNSIGNED_V1`, the evidence hash-chain change sealed in `1e228c0e…`. The owner decides
   whether Collatz should build on that change.
4. **The order of work.** The next step on record is the change request tools and R11. The owner
   decides whether they come before this refactor or join it.
