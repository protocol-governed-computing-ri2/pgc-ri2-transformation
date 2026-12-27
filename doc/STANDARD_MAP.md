# From the designs to the standard

This map says where each section of the retired `design/` went. The standard's `v2` draft took every general rule, and RI-2
keeps its own choices in the documents named here. The move is done (D201). An older record that cites a design, such as "design 3b
§7.1", finds its new home below. Git keeps the text.

## 1. How a section finds its place

**One test decides: would another implementation, with other code and other file formats, still have to obey
it?** The standard forbids component names, module boundaries and folder layouts in normative text (`0z` §4).
So a guarantee moves, and the mechanism that gives it stays.

| Mark | Means |
|---|---|
| **N** | Normative text of the standard |
| **E** | An example or guidance. The standard takes it as non-normative text |
| **R** | RI-2's own choice. It stays in RI-2, outside `design/` |
| **–** | Nothing moves. The section only introduces others, or the target says it already |

A subsection goes with its section unless it has a row of its own.

Three new documents join the standard. Each covers one subject that no document covers today.

| New document | Part | Requirements | Covers |
|---|---|---|---|
| `2g` Composition and Federation | II | `CO-` | Manifests, members, crossings, duties, joining and leaving. `2e` §9 and `6c` §7 keep the definition and point to it |
| `3f` Records and Transactions | III | `RC-` | Records, who changes them, one transaction per run, concurrency, retries, outside effects, erasure. It takes over `3a` §6.3 |
| `3g` Interaction | III | `IA-` | Start paths, grants, events, delivery, waits and deadlines. It takes over `3a` §8 and Change 19 |

## 2. Rulings that shape the text

| Question | Ruling |
|---|---|
| *Atom* | The word goes. The text says atomic workflow, record type and interaction. The invariant I-26 keeps its rule and loses its name |
| *Policy* | Policy says what must hold. `1a` drops "a policy states intent" |
| *Closure* | Keeps the standard's meaning, the governing elements that apply. A specification with every decision made is *complete* |
| *Levels* | The model's levels 0 to 3 keep the word. `1a` §3.1 speaks of four *senses* of governance |
| *Capability* | *Business capability* is what one workflow serves. `3d`'s capability contract becomes the *component contract* |
| *Projection* | Keeps the standard's meaning. What one member keeps of another's facts is a *local copy* |
| *Semantics*, *Semantic Model* | `1b` becomes *The Model*. *Semantics* then names one part of the language |
| The eight state operations | The standard requires that only declared operations of the platform change records. The eight are RI-2's |

**Four more choices came up while mapping.** Each names what I recommend, and the owner decides.

| Choice | Recommendation |
|---|---|
| One event per successful run, a read included (design 3a §7) | N: a run that changes records announces one event. R: a read announces one too |
| Serializable isolation (design 1a §6.4, 3b §7.1) | N: committed runs behave as if they took turns. R: the revision check and the database that give it |
| Partitions, cursors and parking (design 3c §7) | N: each event takes effect once at each path, in commit order for one record, or waits with a named party. R: the partitions and cursors |
| Roads, tracks, lanes and kind codes (design 1a §2.6) | N: road, track, level and category, because the model's rules use them. R: lanes as folders, and every code |

## 3. Part 1 — the model

| Design section | Goes to | Mark | Notes |
|---|---|---|---|
| 1a §1 Partitioning a system | `1b` §2 | N | Opens the model |
| 1a §1.1 The system as a governed state machine | `1b` §3, §4 | N | Joins the governed transition the standard has |
| 1a §2 The model in five layers | `1b`, new section | N | Business intent and requirements are inputs |
| 1a §2.1 Language | `1b`; `2d` §2 | N | The kinds that hold it in RI-2 stay |
| 1a §2.2 Rules | `1b` §5; `6a` §3.1 | N | A child only narrows |
| 1a §2.3 Specification | `1b`; `3b` §2 | N | |
| 1a §2.4 Execution | `1b`; `3a` §2 | N | |
| 1a §2.5 Binding | `1b`; `3d` §6; `2b` §3 | N | Change 20: *binding* becomes a category |
| 1a §2.6 The structure behind the kind codes | `2b` §2, §5; `2d` §3 | N, R | Codes and lanes stay, in `doc/TERMS.md` |
| 1a §2.7 Three atoms | `1b`; `3g` | N | Without the word *atom* |
| 1a §3 Four questions about a rule | `2f` §2, §5 | N | One accountable source for each requirement |
| 1a §3.1 Proof obligations | `7a` §7.4; `7b` §5.4 | N | Derivational discharge says what a proof must state |
| 1a §4 Two views of one system | `2g` | N | |
| 1a §4.1 Levels of responsibility | `2g` | N | |
| 1a §4.2 Composition and federation | `2g` | N | Change 14 |
| 1a §4.3 Example: registering a user | `doc/WORKED_CASES.md` | E | |
| 1a §4.4 Containment and refinement | `2g`; `1b` | N | |
| 1a §5 Policy encloses behavior | `1b` | N | |
| 1a §5.1 Platform policy and the state operations | `3f` | N | Without the eight names |
| 1a §5.2 Specification and execution | `1b` | N | |
| 1a §6 Atomic workflows and the authority to change records | `3a` | N | |
| 1a §6.1 Steps and operations | `3a` §3 | N | |
| 1a §6.2 The workflow's three ports | `3a`; `5a` §6, §7 | N | |
| 1a §6.3 The ownership rule | `3f` | N | |
| 1a §6.4 One transaction per run | `3f` | N | |
| 1a §6.5 Parallel execution | `3f` | N | |
| 1a §7 Additive decomposition and completeness | `1b` | N | |
| 1a §8 Interaction between independently owned capabilities | `3g` | N | |
| 1a §8.1 State operation calls within a run | `3f` | N | |
| 1a §8.2 When an event starts a workflow | `3g` | N | Changes 19 and 21 |
| 1a §8.3 Validating an interaction | `3g` | N | |
| 1a §8.4 Delivery and recovery | `3g` | N | |
| 1a §9 Recursive normative refinement | `1b`; `6a` §10 | N | |
| 1a §10 Evidence and privacy | `3e` | N | |
| 1a §11 Independent concerns and the size of the vocabulary | `doc/OPEN_RESEARCH.md` | E | Open research. No count enters the standard |
| 1a §12 Deterministic specification by progressive refinement | `4d` §4 | N | |
| 1a §12.1 Closure without invention | `4d` §9.1 | N | Says *complete* |
| 1a §12.2 Checking closure | `4d` §13 | N | |
| 1a §13 The machine-readable model | `pgc-ri2-construction/ARCHITECTURE.md` | R | |
| 1a §14 Snapshot and construction boundary | `3b`; `4a` | N | |
| 1a §14.1 Readiness | `3c` §3 | N | The operation's name stays |
| 1a §14.2 Record lifecycle | `3f` | N | |
| 1a §15 Core invariants | `1c` | N | Section 7 below |
| 1a §16 Where RI-2 stands | `catalogs/MODEL_RULES.md` | R | |
| 1b §1 The whole and its parts | `1a` §4 to §6 | N | |
| 1b §2 Behavior | `1a` §8 | N | |
| 1b §3 State | `1a`, new section | N | Codes and views stay |
| 1b §4 Interaction | `1a`, new section | N | |
| 1b §5 Governance and construction | `1a` §5 to §7 | N | Dossier terms stay |
| 1b §6 People | `1a` §5; `doc/TERMS.md` | N, E | Owner and steward are normative |
| 1b §7 The three sets | `.github/ARCHITECTURE.md` | R | Already there |
| 1b §8 Citing documents | – | – | Retires with `design/` |
| 1b §9 Retired names | `doc/TERMS.md` | R | |
| 1c The Model in Five Layers, whole | `0b`; `1b` §2 | E | `0b` tells one story, and `1b` states the five layers |

## 4. Part 2 — composition

| Design section | Goes to | Mark | Notes |
|---|---|---|---|
| 2a §1 Scope | – | – | |
| 2a §2 Two views, one set of domains | `2g` | N | |
| 2a §2.1 Subsystem | `2g` | N | A view, with no authority of its own |
| 2a §2.2 Domain | `6c` §2 | N | |
| 2a §2.3 Federation | `2g` | N | Change 14 |
| 2a §3 Boundaries | `2g`; `6c` §7 | N | |
| 2a §4 Identity | `4c` §5 | N, R | The form of an identity stays |
| 2a §5 Communication | `2g`; `3g` | N | |
| 2a §5.1 Events, joins and time | `3g` | N | |
| 2a §6 Authority | `2e` §3 | N | The consent domain is guidance |
| 2a §7 Federation mechanics | `2g` | N | |
| 2a §7.1 The manifest | `2g` | N | Changes 16 and 18 |
| 2a §7.2 Member acceptance | `2g` | N | |
| 2a §7.3 Events across members | `2g` | N | Changes 15 and 16 |
| 2a §7.4 Service contracts and service requests | `2g`; `3g` | N | |
| 2a §7.5 Erasure across members | `2g`; `3f` | N | Change 17 |
| 2a §7.6 Can the duties all hold? | `2g` | N | |
| 2a §7.7 Join, leave and replace | `2g` | N | RI-2 has built no exit |
| 2a §7.8 Versions | `2g`; `4e` | N | |
| 2a §8 The longitudinal record | `doc/HEALTH_CARE_EXAMPLE.md` | E | Health care example |
| 2a §9 NHC-OS domains | `doc/HEALTH_CARE_EXAMPLE.md` | E | Health care example |
| 2a §10 Trace: newborn enrollment | `doc/HEALTH_CARE_EXAMPLE.md` | E | Health care example |
| 2a §11 The store | `pgc-ri2-snapshot/SPECIFICATION.md` | R | |
| 2a §12 Decisions | `doc/DECISIONS.md` | R | |
| 2a §13 Open questions | `doc/ROADMAP.md` | R | |
| 2a §14 Invariants | `2g` | N | |
| 2b §1 The domain | `6c` §2 to §5 | N | |
| 2b §2 The subdomain | `6c`, new section | N | |
| 2b §2.1 Declaration | `6c` | N, R | The kind stays |
| 2b §2.2 Membership | `6c` | N | |
| 2b §2.3 Default | `doc/DOSSIER_PROCESS.md` | R | |
| 2b §3 Subdomain laws | `6c`; `3f` | N | |
| 2b §4 References across subdomains | `3f` | N | |
| 2b §5 Reads and projections | `3f`; `2g` | N | Says *local copy* across members |
| 2b §6 Promotion to a domain | `6c` §10 | N, E | |
| 2b §7 Example: web_wallet | `doc/WORKED_CASES.md` | E | |
| 2b §8 Open questions | `doc/ROADMAP.md` | R | |
| 2b §9 Invariants | `6c` | N | |
| 2c §1 Three kinds of role | `doc/PROJECT_ROLES.md` | E | |
| 2c §2 Who owns the business plan? | `doc/PROJECT_ROLES.md` | E | |
| 2c §3 Who owns the technical plan? | `doc/PROJECT_ROLES.md` | E | |
| 2c §4 Who governs domains, platforms and federations? | `2e` §3; `doc/PROJECT_ROLES.md` | N, E | An authority names who accepts for it |
| 2c §5 Who delivers the work across domains? | `doc/PROJECT_ROLES.md` | E | |
| 2c §6 Who uses and operates the system? | `doc/PROJECT_ROLES.md` | E | |
| 2c §7 How a decision moves through NHC-OS | `doc/PROJECT_ROLES.md` | E | |
| 2c §8 Where project responsibility ends | `doc/PROJECT_ROLES.md` | E | |
| 2c §9 Principals and roles at run time | `2e` §3.6; `5a` §6 | N | |
| 2c §9.1 Three terms | `1a` §5 | N | |
| 2c §9.2 Sign-in by link | `pgc-ri2-execution/ARCHITECTURE.md` | R | One way to identify a person |
| 2c §9.3 Admission by role | `3g`; `2e` | N | The fixed order, and acts kept apart |
| 2c §9.4 Holdings and the domain owner | `2e` | N, R | Replacing an owner is normative |
| 2c §9.5 The People and roles page | `pgc-ri2-execution/ARCHITECTURE.md` | R | |
| 2c §9.6 The execution record | `3e` | N | |
| 2c §9.7 The cast | `pgc-ri2-conformance/README.md` | R | |

## 5. Part 3 — workflows

| Design section | Goes to | Mark | Notes |
|---|---|---|---|
| 3a §1 Definition | `3a` | N | |
| 3a §2 Members | `3a` | N, R | Which kinds and codes stays |
| 3a §3 The workflow artifact | `3a` §3 | N, R | The YAML stays |
| 3a §4 Identity and composition | `4c`; `3a` §9 | N | |
| 3a §5 Triggers | `3g` | N | |
| 3a §6 Authorization and evidence | `3g`; `3e` | N | |
| 3a §7 Commands and events | `3g` | N | The first open choice in section 2 |
| 3a §8 Records | `3f` | N | |
| 3a §9 Concurrency | `3f` | N | |
| 3a §10 Coordination across atomic workflows | `3g` | N | |
| 3a §11 Snapshot and admission | `3b` §8 | N | The sole-input rule says most of it |
| 3a §12 Lifecycle | `4e` | N | |
| 3a §13 Open questions | `doc/ROADMAP.md` | R | |
| 3a §14 Invariants | `3a`; `3f`; `3g` | N | |
| 3b §1 The design in one example | `doc/WORKED_CASES.md` | E | |
| 3b §2 Records | `3f` | N | |
| 3b §2.1 Identity | `3f`; `4c` | N | |
| 3b §2.2 Revision and history | `3f` | N | |
| 3b §2.3 The record's envelope | `pgc-ri2-execution/ARCHITECTURE.md` | R | |
| 3b §3 The eight state operations | `3f` | N, R | The guarantee moves, the eight stay |
| 3b §4 Who does what | `3f` | N | |
| 3b §5 Calling a state operation | `3f` | N, R | The form of the call stays |
| 3b §6 One run, one transaction | `3f` | N | |
| 3b §7 Concurrency | `3f` | N | Committed runs behave as if they took turns |
| 3b §7.1, §7.2, §7.3 The three layers | `pgc-ri2-execution/ARCHITECTURE.md`; `doc/ROADMAP.md` | R | The revision check is built. Partitions for runs, and leases, wait with runtime scaling |
| 3b §7.5, §7.6 Two worked cases | `doc/WORKED_CASES.md` | E | |
| 3b §8 Retries and outside effects | `3f` | N, R | The effect journal stays |
| 3b §9 Asynchronous execution and recovery | `3f`; `3g` | N, R | |
| 3b §10 Storage | `pgc-ri2-execution/ARCHITECTURE.md` | R | |
| 3b §11 Lifecycle: delete, archive, restore, erase | `3f` | N | |
| 3b §12 Earned fuel | `pgc-ri2-execution/ARCHITECTURE.md` | R | `3a` may say that a run's cost is bounded |
| 3b §13 Readiness | `3c` §3 | N | |
| 3b §14 Observable cases | `3f`, conformance | N | |
| 3b §15 Open questions | `doc/ROADMAP.md` | R | |
| 3b §16 Invariants | `3f` | N | |
| 3c §1 Three records | `3g`; `3e` | N | |
| 3c §2 Principles | `3g` | N | |
| 3c §3 The event declaration | `3g` | N | |
| 3c §4 The envelope | `3e` | N, R | The fields stay |
| 3c §5 Receiving an event | `3g` | N | |
| 3c §6 Delivery guarantees | `3g` | N | |
| 3c §7 Parallel listening | `3g` | N | Order per record, and no path skips another path's event |
| 3c §7.1, §7.2, §7.6 Partitions and cursors | `pgc-ri2-execution/ARCHITECTURE.md` | R | One way to give it |
| 3c §8 Where each concern lives | `pgc-ri2-execution/ARCHITECTURE.md` | R | |
| 3c §9 Invariants | `3g` | N | |
| 3d §1 Roles | `3g`; `5a` | N | |
| 3d §2 Ingress: activation paths | `3g`; `5a` §6 | N | |
| 3d §2.3, §3.5 Examples | `doc/WORKED_CASES.md` and `doc/HEALTH_CARE_EXAMPLE.md` | E | |
| 3d §3 Waiting for other events | `3g` | N | |
| 3d §4 Egress: outcomes and outputs | `5a` §7, §9 | N | |
| 3d §5 Values | `2c` §12 | N, R | The field language stays |
| 3d §6 The run's path | `3a` §3; `3e` | N | |
| 3d §7 The execution record | `3e` | N | |
| 3d §8 Open questions | `doc/ROADMAP.md` | R | |
| 3d §9 Invariants | `3g`; `5a` | N | |
| 3e §1 Consent | `2e`; `3g` | N | RI-2 keeps no consent yet |
| 3e §2 How fast each permission can end | `2e`; `3c` | N | RI-2 has built no stop |
| 3e §3 Fitness: why a component is trusted | `3d` §6, §8 | N | |
| 3e §4 Claims, and what proves them | `3e` | N | RI-2 records no obligation yet |
| 3e §5 Who may see what | `3e`; `5b` §11 | N | |
| 3e §6 Who reviews what no machine can show | `3e` §6 | N | |
| 3e §7 What a release takes on trust | `3b` §7; `3e` §6.2 | N | |
| 3e §8 What RI-2 builds today | `catalogs/MODEL_RULES.md` | R | |

## 6. Part 4, and the rest of `design/`

| Document | Goes to | Mark |
|---|---|---|
| 4a The Dossier Process | `doc/DOSSIER_PROCESS.md`. `4d` §9 already holds its principles: ask, never guess, and a worker decides nothing | R |
| 4b Change Requests | `doc/CHANGE_REQUESTS.md`. The domain modeling rules (§9) join `catalogs/CR_AUTHORING_GUIDELINES.md` | R |
| 4c The Condition Language | `pgc-ri2-snapshot/SPECIFICATION.md`, beside the crate that evaluates it. `2f` §3 gains one rule: a check always ends, and reads only declared input | R, N |
| 4d The Release Package | `pgc-ri2-snapshot/SPECIFICATION.md`. `3b` §7 gains one rule: anyone can verify a release without its producer | R, N |
| `DESIGN.md`, decisions | `doc/DECISIONS.md`, word for word | R |
| `DESIGN.md`, the Spine and Parts III to X | The `ARCHITECTURE.md` of the repository each part describes. What the standard or those files already say goes | R |
| `DESIGN.md`, Parts I and II | `doc/DECISIONS.md`, as history | R |
| `design/README.md` | Goes. The README of `pgc-ri2-transformation` lists the documents | – |

**RI-2's canonical set:** in each repository, a README and an `ARCHITECTURE.md`; the snapshot's
`SPECIFICATION.md`; and in `pgc-ri2-transformation/doc/`, `TERMS`, `DOSSIER_PROCESS`, `CHANGE_REQUESTS`,
`DECISIONS`, `RUNBOOK`, `RELEASES`, `ROADMAP` and `SOTU`, with the examples beside them.

## 7. The 26 invariants

Each keeps its rule and gains a number of the standard. The ones that restate an `AI-` invariant join it.

| Invariants | Home |
|---|---|
| I-01, I-02, I-03, I-06, I-09, I-17, I-18, I-25, I-26 | `1b` and `1c` |
| I-04, I-19 | `3a` |
| I-05, I-11, I-12, I-13, I-14 | `3f` |
| I-07, I-08, I-21 | `3g`, joining AI-2 and AI-13 |
| I-10 | `3b`, joining AI-10 |
| I-15, I-16, I-24 | `2g` |
| I-20 | `3d` |
| I-22, I-23 | `3e`, joining AI-16 |

## 8. What it does to the constitutions

RI-2 has made this change (D200).

| What | Effect |
|---|---|
| Every constitution | Names the revision `v2` in place of `06749db`. Each row is read again against the new text |
| New documents | `PPCN_COMPOSITION_AND_FEDERATION`, `PPCN_RECORDS_AND_TRANSACTIONS` and `PPCN_INTERACTION` join the 24 |
| Rows ahead of the standard | Lose their mark. A row that names a rule takes the requirement's number |
| `PPCN_MODEL_RULES` | Keeps two rows of RI-2's own, `name_mirrors_its_reference` and `proof_premises_hold`, and the conditions that join a whole release |
| `check_census.py` | Reads the new ranges, and refuses until each requirement has its row |
| `MODEL_RULES.md`, the laws and the refusal reports | Name the new requirements |
| Genesis | Moves once, at the end. Every release is rebased, and the regression runs. No contract names a design or a requirement, so I expect each approval to hold |

Where each row that runs ahead goes:

| Document | Rows |
|---|---|
| `1b`, `2b`, `2c` | `typed_value`, `whole_aggregate`, `one_meaning` |
| `2e` | `roles_kept_apart`, `acts_kept_apart`, `consent_checked` |
| `2f` | `check_has_rules` |
| `2g` | `declared_interaction`, `pinned_members`, `accepted_membership`, `duties_hold_together`, `duty_discharged`, `governed_exit`, `fresh_copy` |
| `2d` | KV-8 |
| `3a` | `one_workflow_per_capability`, `resolved_step`, `inputs_serve_decision`, `named_key` |
| `3b` | `complete_release` |
| `3c` | `stop_only_narrows`, `acknowledged_is_durable` |
| `3d` | `one_effective_realization`, `stated_fitness` |
| `3e` | `claim_can_be_settled`, `protected_input_hidden`, `disclosed_by_rule` |
| `3f` | `one_owner_per_transition`, `state_operations_only`, `erasable_fields`, `invariants_hold`, `declared_reads`, `retry_once`, `safe_outside_effect`, `outside_change_accounted`, EX-19, EX-20, EX-21 |
| `3g` | `path_has_grant`, `event_after_commit`, `lasting_event_fields`, `coherent_wait`, `interaction_decides_nothing`, `grant_within_policy`, `no_lost_arrival`, `circles_pause`, `delivery_settles`, `order_per_record`, `known_well_enough`, EX-11 |
| `4c` | ID-5, ID-16 |
| `4e` | `compatible_change`, SU-11, SU-13 |
| `5a` | `identification_within_boundary`, IB-16 |
| `6a` | `platform_left_unchanged`, NP-9 |
| `6c` | `one_subdomain`, `behavior_within_policy` |
| `7a` | `proof_premises_hold` |

## 9. The order of the work

1. **Parts I to VI, one part at a time,** on the standard's `v2-draft`. Each part ends with the owner's
   review of the whole part. The changes 14 to 19 of the proposal land in the part they name.
2. **Part VII, last of the normative parts.** Each new requirement states how it is shown, in the
   conformance section of its own document, while it is written. Part VII then takes proof obligations, and
   its text is read against all the rest.
3. **RI-2 follows once,** in one change: the constitutions, the citations in code and templates, any rule the
   text adds, the new homes of section 6, and the regression. `design/` goes in that change.
4. **Part 0 is written, and the standard keeps no annex.** The standard's `0b` takes in design 1c. The health care example, the
   project roles, the worked cases and the open research stay in RI-2, and move to `doc/` before `design/` goes.
5. **Instance 10 is cut, then `v2`.**

**What may still change RI-2.** `MODEL_RULES.md` lists 13 rules that hold in part or wait. A few
wait only for wording, which the new text supplies. RI-2 declares the others as open, as it does today: consent,
the operator's stop, a governed exit, a hidden protected input, local copies, equal duties after a
replacement, and those that need a second platform or runtime. A rule nobody has met before stops the draft until the owner decides whether RI-2 builds it.
