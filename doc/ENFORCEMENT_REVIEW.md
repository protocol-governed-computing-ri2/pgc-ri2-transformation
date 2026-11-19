# Enforcement review

This sheet drafts every constitution's decision table from today's invariants. Each row decides
one requirement of the standard. Read a constitution's rows beside its reading view in `views/`,
which shows each requirement's text. Then confirm or edit each row. The rollout reads this sheet
back, writes the tables into the constitutions, and generates one invariant for each row.

**What to review.** Each row answers one question: who catches a violation of this requirement,
and when? The `Sort` column holds the proposed answer:

| Sort | Who catches it | Gap | Count |
|---|---|---|---|
| A | Construction refuses it by reading the artifacts, under `Refused when`, or under a condition still to write | none, or `pending` until written | 93 |
| B | A later activity or a later slice | `pending` | 113 |
| C | Construction's own code, proved by the test in `Proof` | `by_construction` | 89 |
| D | Nobody: it binds the standard's own documents | `not_platform` | 4 |

Agree, or change the letter. Rows whose `Why` starts with "Check" hold a fact I was not sure of.
A row with `test to write` in `Proof` claims C, and EN-1 holds only once that test exists.

| Drafted as | Rows |
|---|---|
| chose a condition | 4 |
| claimed, never evaluated | 16 |
| decided in the pilot | 10 |
| mechanical | 49 |
| property | 220 |
| **Total** | **299** |

## PPCN_ARCHITECTURAL_INVARIANTS_V0 · part `1c`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| AI-1 | Behavior originates in declaration | **B** | `execution` |  | pending | structural |  | waits for execution |
| AI-2 | No ambient authority | **B** | `construction.throughout` |  | pending | structural |  | Capabilities run at execution. Construction's part is CA-2 and CA-3 |
| AI-3 | The activities do not trade places | **C** | `construction.throughout` |  | by_construction | structural | test to write | Construction, sealing and acceptance are separate commands, and none executes |
| AI-4 | Determination precedes effect | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Construction seals only after it admits. A refused proposal leaves the state nothing_proceeded |
| AI-5 | Resolution completes before what depends on it | **A** | `construction.declaration` | `declaration_value_misfits_contract` |  | observational |  | mechanical |
| AI-6 | Absence is not permission | **A** | `construction.throughout` | `kind_absent_or_unregistered` |  | observational |  | Construction admits only listed kinds and fields. Anything unlisted is refused, never allowed by default |
| AI-7 | Refusal dominates | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | One finding refuses the whole proposal |
| AI-8 | Refusal leaves no residue | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | A refused proposal writes no snapshot, only its record |
| AI-9 | Identity is derived, sealing is real | **C** | `sealing` |  | by_construction | structural | baseline: a tampered baseline | Sealing works out the identity from the canonical form, and acceptance computes it again |
| AI-10 | Execution consumes a verified sealed representation | **B** | `acceptance` |  | pending | structural |  | Execution does not exist yet. Acceptance itself is SN-8 and SN-9. It claimed `snapshot_fails_an_acceptance_check`, which nothing evaluates |
| AI-11 | Structure is complete before execution | **B** | `execution` |  | pending | structural |  | waits for execution |
| AI-12 | Nothing enters by discovery | **A** | `construction.admission` | `candidate_differs_from_proposal` |  | observational |  | mechanical |
| AI-13 | Effects occur only through declared surfaces | **B** | `execution` |  | pending | structural |  | waits for execution |
| AI-14 | Every determination is evidenced | **C** | `construction.throughout` |  | by_construction | structural | parity: record checks | Construction writes one record per determination. Check: the record is optional today (--evidence); make it required |
| AI-15 | Evidence is output only | **C** | `construction.throughout` |  | by_construction | structural | test to write | Construction writes evidence/ and never reads it. Test: run with the folder missing and get the same result |
| AI-16 | Evidence is checkable without its producer | **C** | `construction.throughout` |  | by_construction | structural | parity: record checks | The Python reader checks every record that the Rust construction writes |
| AI-17 | Change occurs only by governed transformation | **A** | `construction.throughout` | `identity_kept_while_canonical_form_changed` |  | observational |  | A change in place is refused. Change goes through a proposal against a sealed baseline |

## PPCN_CAPABILITY_V0 · part `3d`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| CP-1 | a capability is reached only through its contract | **B** | `execution` |  | pending | structural |  | waits for execution |
| CP-2 | a capability contract closes its inputs, outputs and outcomes | **A** | `construction.declaration` |  | pending | structural | to write | Check that the capability contract kind requires closed inputs, outputs, outcomes and an effect disposition. If it does, this is mechanical |
| CP-3 | a capability is reached only through its contract | **B** | `execution` |  | pending | structural |  | waits for execution |
| CP-4 | an undeclared or unrouted outcome stops the run | **B** | `execution` |  | pending | structural |  | Routing happens at execution. It claimed `outcome_undeclared_or_unrouted`, which nothing evaluates |
| CP-5 | execution uses only what the snapshot holds | **B** | `execution` |  | pending | structural |  | waits for execution |
| CP-6 | a capability is reached only through its contract | **B** | `execution` |  | pending | structural |  | waits for execution |
| CP-7 | a transform never reaches an effect | **A** | `construction.declaration` | `transform_reaches_an_effecting_capability` |  | observational |  | mechanical |
| CP-8 | effects leave only through declared surfaces | **B** | `execution` |  | pending | structural |  | waits for execution |
| CP-9 | a binding is declared and changes nothing | **B** | `construction.resolution` |  | pending | structural |  | Bindings dispatch at execution |
| CP-10 | any realization of a contract gives the same consequences | **B** | `execution` |  | pending | comparative |  | waits for execution |
| CP-11 | only normative elements govern | **A** | `construction.composition` | `governed_by_names_an_element_without_authority` |  | observational |  | mechanical |
| CP-12 | a capability contract closes its inputs, outputs and outcomes | **B** | `construction.declaration` |  | pending | structural |  | Captured inputs are recorded at execution. Declaring non-determinism becomes a contract field then |
| CP-13 | every reachable outcome has an answer | **B** | `construction.structure` |  | pending | structural |  | Slice 1 has no composed steps. Construction refuses this once the kind exists. It claimed `reachable_outcome_has_no_answer`, which nothing evaluates |

## PPCN_CLOSURE_AUTHORITY_V0 · part `2e`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| CA-1 | authority, ownership, scope and concern stay apart | **C** | `construction.throughout` |  | by_construction | structural | test to write | The envelope keeps authority, scope and the rest in separate fields. Construction reads each only from its own field |
| CA-2 | every authority comes from a declared act | **A** | `construction.composition` | `authority_not_constituted` |  | observational |  | chose `authority_not_constituted` of `authority_lacks_jurisdiction_over_subject`, `authority_not_constituted` |
| CA-3 | every authority comes from a declared act | **A** | `construction.composition` | `two_authorities_claim_one_decision` |  | observational |  | chose `two_authorities_claim_one_decision` of `authority_not_constituted`, `two_authorities_claim_one_decision` |
| CA-4 | the profile's authority is not the platform's | **A** | `construction.composition` | `profile_authority_governs_its_own_subjects` |  | observational |  | mechanical |
| CA-5 | no delegation exceeds its source | **B** | `construction.throughout` |  | pending | structural |  | Slice 1 has no delegation |
| CA-6 | authority, ownership, scope and concern stay apart | **A** | `construction.throughout` | `authority_not_constituted` |  | observational |  | Check: an authority must be constituted. A concern classification never is |
| CA-7 | a scope is a stated set | **A** | `construction.throughout` |  | pending | structural | to write | Refuse a scope that is empty or a wildcard |
| CA-8 | governance moves only by declaration | **C** | `construction.throughout` |  | by_construction | structural | parity: every case refiles | Construction ignores folders. Inheritance arrives in a later slice |
| CA-9 | governance moves only by declaration | **B** | `construction.throughout` |  | pending | structural |  | Slice 1 has no import |
| CA-10 | a closure is complete before anything is judged | **C** | `construction.throughout` |  | by_construction | structural | parity: unresolved reference | Construction builds the whole closure before it applies any rule |
| CA-11 | an artifact's authority governs its kind | **A** | `construction.classification` | `authority_lacks_jurisdiction_over_subject` |  | observational |  | mechanical |
| CA-12 | a rule refusal and a closure failure look different | **C** | `construction.throughout` |  | by_construction | structural | test to write | Check: the record must mark a closure failure apart from a rule violation |

## PPCN_CONSTRUCTION_V0 · part `4a`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| GC-1 | construction decides without running anything | **C** | `construction.throughout` |  | by_construction | structural | none needed | Construction never runs a realization, so it cannot judge adequacy |
| GC-2 | construction decides without running anything | **C** | `construction.throughout` |  | by_construction | structural | none needed | Construction reads only declarations and governance |
| GC-3 | each obligation relies only on earlier ones | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Construction's steps run in the standard's order. A later step never feeds an earlier one |
| GC-4 | construction considers only what the proposal lists | **A** | `construction.admission` | `candidate_differs_from_proposal` |  | observational |  | mechanical |
| GC-5 | each obligation relies only on earlier ones | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Construction judges every candidate before it seals anything |
| GC-6 | a refused construction leaves nothing behind | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | A refused construction writes no snapshot |
| GC-7 | construction refuses and never repairs | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Construction refuses and never repairs. No case produces a fixed-up snapshot |
| GC-8 | construction adds no meaning and no authority | **A** | `construction.throughout` |  | pending | derivational | to write | Refuse an authority or governed_by that names an artifact carrying provenance. Same rule as EV-13, EV-14 and GO-9 |
| GC-9 | the same proposal always builds the same snapshot | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same inputs, same identity. Test: construct twice and compare the bytes |
| GC-10 | the same proposal always builds the same snapshot | **C** | `construction.throughout` |  | by_construction | structural | parity: bytes differ from the proposal | Construction reads only the candidates the proposal lists, and its profile |
| GC-11 | rules about the whole are checked over the whole | **C** | `construction.composition` |  | by_construction | structural | parity: every closure case | Closure conditions run once over the whole admitted closure |
| GC-12 | every copy of one artifact matches | **A** | `construction.composition` | `two_candidates_declare_one_identity` |  | observational |  | Construction refuses every second copy, which is stricter than requiring copies to agree. It claimed `copies_of_one_identity_differ`, which nothing evaluates |
| GC-13 | what construction wrote matches what it decided | **C** | `construction.verification` |  | by_construction | derivational | test to write | Check: run acceptance on the snapshot right after sealing it. It claimed `materialized_differs_from_determined`, which nothing evaluates |
| GC-14 | construction adds no meaning and no authority | **B** | `construction.throughout` |  | pending | derivational |  | Slice 1 has no attestation. It arrives with a signed profile |
| GC-15 | every reachable outcome has an answer | **B** | `construction.structure` |  | pending | structural |  | Slice 1 has no composed steps. Same as CP-13. It claimed `reachable_outcome_has_no_answer`, which nothing evaluates |

## PPCN_ENFORCEMENT_V0 · part `2f`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| EN-1 | every obligation in force has an invariant | **A** | `construction.composition` | `obligation_without_assertion` |  | observational |  | mechanical |
| EN-2 | every invariant names the obligation it enforces | **A** | `construction.throughout` | `declaration_value_misfits_contract` |  | observational |  | The invariant contract requires the requirement field |
| EN-3 | an invariant refuses only what its obligation forbids | **C** | `construction.throughout` |  | by_construction | derivational | experiment A | Generated invariants only cite their requirement. Experiment A refuses a hand edit |
| EN-4 | an invariant refuses only what its obligation forbids | **C** | `construction.throughout` |  | by_construction | derivational | experiment A | A generated invariant has no text of its own that could disagree with the requirement |
| EN-5 | every refusal invariant can actually refuse | **A** | `construction.declaration` | `invariant_form_and_evidence_disagree` |  | observational |  | mechanical |
| EN-6 | every supplied rule runs, before its effect | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Construction applies every condition of the closure to every proposal |
| EN-7 | every supplied rule runs, before its effect | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Same as AI-4 |
| EN-8 | a refusal shows what refused what, and why | **C** | `construction.throughout` |  | by_construction | structural | parity: record checks | Check: the record must name the closure and the authority, not only the proposal and the violations |
| EN-9 | a rule refusal and a closure failure look different | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as CA-12 |
| EN-10 | a refusal is total, final and never a warning | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Same as AI-7 and GC-6 |
| EN-11 | a refusal is total, final and never a warning | **A** | `construction.throughout` |  | pending | structural | to write | The condition-home check moves from the census into construction at step 4 |
| EN-12 | refusals leave full evidence, and evidence decides nothing | **C** | `construction.throughout` |  | by_construction | structural | parity: record checks | Same as AI-14 |
| EN-13 | refusals leave full evidence, and evidence decides nothing | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as AI-15 |
| EN-14 | a refusal shows what refused what, and why | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | A refusal exits with failure and writes no snapshot |

## PPCN_ENVIRONMENT_PROFILE_V0 · part `6b`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| EE-1 | a snapshot means the same on every agent | **B** | `execution` |  | pending | comparative |  | waits for execution |
| EE-2 | an environment constrains execution and governs nothing | **A** | `construction.declaration` | `declaration_field_not_defined_by_kind` |  | observational |  | The environment profile's contract defines no field for a kind, an authority or a determination point |
| EE-3 | an environment constrains execution and governs nothing | **D** | `construction.declaration` |  | not_platform | structural |  | the text binds the standard |
| EE-4 | an undeclared environment fact changes no consequence | **B** | `execution` |  | pending | structural |  | waits for execution |
| EE-5 | an undeclared environment fact changes no consequence | **B** | `execution` |  | pending | structural |  | waits for execution |
| EE-6 | a snapshot means the same on every agent | **B** | `execution` |  | pending | comparative |  | waits for execution |
| EE-7 | a closure is complete before anything is judged | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as CA-12 |
| EE-8 | an environment constrains execution and governs nothing | **B** | `construction.declaration` |  | pending | structural |  | Slice 1 runs on one node |

## PPCN_EVIDENCE_V0 · part `3e`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| EV-1 | the record classification meets the evidence floor | **A** | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational |  | mechanical |
| EV-2 | evidence is written as the decision is made | **C** | `construction.throughout` |  | by_construction | structural | parity: record checks | Construction writes the record in the same run that decides |
| EV-3 | refusals leave full evidence, and evidence decides nothing | **C** | `construction.throughout` |  | by_construction | structural | parity: record checks | Same as AI-14 |
| EV-4 | refusals leave full evidence, and evidence decides nothing | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as AI-15 |
| EV-5 | the record classification meets the evidence floor | **A** | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational |  | mechanical |
| EV-6 | only determinative content must repeat, and only it decides | **C** | `construction.throughout` |  | by_construction | structural | parity: determinative field made observational | The record's time is observational. Its other fields are the same on every run |
| EV-7 | only determinative content must repeat, and only it decides | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as EV-6, from the reading side |
| EV-8 | an attestation names who, what and which property | **B** | `acceptance` |  | pending | structural |  | Slice 1 has no attestation |
| EV-9 | an attestation is a claim, never a proof | **B** | `acceptance` |  | pending | structural |  | Slice 1 has no attestation |
| EV-10 | an attestation names who, what and which property | **B** | `acceptance` |  | pending | structural |  | Slice 1 has no attestation |
| EV-11 | construction adds no meaning and no authority | **B** | `construction.throughout` |  | pending | derivational |  | Slice 1 has no attestation |
| EV-12 | every produced element names its source | **A** | `construction.throughout` |  | pending | derivational | to write | Refuse a generated invariant without provenance. The contract states this only in prose today |
| EV-13 | evidence, attestation and provenance grant nothing | **A** | `construction.throughout` |  | pending | structural | to write | Same as GC-8 |
| EV-14 | evidence, attestation and provenance grant nothing | **A** | `construction.throughout` |  | pending | structural | to write | Same as GC-8 |
| EV-15 | four identities stay apart | **C** | `construction.throughout` |  | by_construction | structural | test to write | Snapshot, record and actor identities take different forms |
| EV-16 | a stranger can check every record | **C** | `construction.throughout` |  | by_construction | structural | parity: record checks | Same as AI-16 |
| EV-17 | the record classification meets the evidence floor | **A** | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational |  | mechanical |
| EV-18 | the record classification meets the evidence floor | **A** | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational |  | mechanical |
| EV-19 | the record classification meets the evidence floor | **A** | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational |  | mechanical |

## PPCN_EXECUTION_V0 · part `3a`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| EX-1 | execution uses only what the snapshot holds | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-2 | routing comes from the snapshot alone | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-3 | routing comes from the snapshot alone | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-4 | routing comes from the snapshot alone | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-5 | an undeclared or unrouted outcome stops the run | **B** | `execution` |  | pending | structural |  | Execution does not exist yet. It claimed `outcome_undeclared_or_unrouted`, which nothing evaluates |
| EX-6 | where the declarations are silent, the run refuses | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-7 | execution uses only what the snapshot holds | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-8 | every change is a governed transition | **B** | `construction.throughout` |  | pending | structural |  | Transitions happen at execution |
| EX-9 | only a store's owner writes it | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-10 | effects leave only through declared surfaces | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-11 | an event never starts a run | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-12 | a step's result fits its contract | **B** | `execution` |  | pending | structural |  | Execution does not exist yet. It claimed `step_result_misfits_contract`, which nothing evaluates |
| EX-13 | how a request arrived changes nothing | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-14 | where the declarations are silent, the run refuses | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-15 | the record classification meets the evidence floor | **A** | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational |  | mechanical |
| EX-16 | a refusal shows what refused what, and why | **B** | `construction.throughout` |  | pending | structural |  | Outcomes exist at execution |
| EX-17 | routing comes from the snapshot alone | **B** | `execution` |  | pending | structural |  | waits for execution |
| EX-18 | an undeclared or unrouted outcome stops the run | **B** | `execution` |  | pending | structural |  | Execution does not exist yet. It claimed `outcome_undeclared_or_unrouted`, which nothing evaluates |

## PPCN_GOVERNANCE_V0 · part `2a`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| GS-1 | a governing relation exists only by declaration | **C** | `construction.throughout` |  | by_construction | structural | parity: governed by an operational artifact | Construction reads governance only from the governance fields |
| GS-2 | both ends of a governing relation agree | **A** | `construction.composition` | `governing_relation_ends_disagree` |  | observational |  | mechanical |
| GS-3 | nothing exists that was not authorized | **A** | `construction.throughout` | `kind_absent_or_unregistered` |  | observational |  | Same as AI-6 |
| GS-4 | authorization decides existence, prohibition decides occurrence | **B** | `construction.throughout` |  | pending | structural |  | Slice 1 declares no prohibition |
| GS-5 | every governing element is an ordinary, governed artifact | **A** | `construction.throughout` | `reference_has_no_exact_match_in_index` |  | observational |  | A governance reference must resolve to an admitted artifact |
| GS-6 | every governing element is an ordinary, governed artifact | **A** | `construction.throughout` | `envelope_field_missing_or_unlisted` |  | observational |  | Every governing artifact carries its own governance envelope |
| GS-7 | every governing element is an ordinary, governed artifact | **A** | `construction.throughout` | `proposal_carries_policy_artifact` |  | observational |  | Baseline case: a policy artifact after genesis |
| GS-8 | rules compose by dominance, in any order | **C** | `construction.throughout` |  | by_construction | structural | test to write | Findings are sorted, and any finding refuses. Test: shuffle the candidates and get the same report |
| GS-9 | authority, ownership, scope and concern stay apart | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as GO-10 |

## PPCN_GOVERNED_TRANSFORMATION_V0 · part `4d`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| TR-1 | a dossier records a change and never joins the system | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-2 | governed content lives in declared registers | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-3 | phase rules are declared data, and every one runs | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-3a | every refusal invariant can actually refuse | **C** | `construction.throughout` |  | by_construction | structural | test to write | The planted-defect suite. Test: every condition has at least one planted defect |
| TR-4 | phase rules are declared data, and every one runs | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-5 | governed content lives in declared registers | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-5a | governed content lives in declared registers | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-6 | business language stays apart from bound identity | **B** | `transformation` |  | pending | comparative |  | waits for transformation |
| TR-7 | business language stays apart from bound identity | **B** | `transformation` |  | pending | comparative |  | waits for transformation |
| TR-8 | only the rule set decides whether a document proceeds | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-9 | an open question is asked, never guessed | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-10 | human content enters once and survives both ways | **B** | `transformation` |  | pending | comparative |  | waits for transformation |
| TR-11 | human content enters once and survives both ways | **B** | `transformation` |  | pending | comparative |  | waits for transformation |
| TR-12 | a person accepts at a declared gate | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-13 | any worker gives the same registers from the same answers | **B** | `transformation` |  | pending | comparative |  | waits for transformation |
| TR-14 | a projected phase is generated, never hand-written | **B** | `transformation` |  | pending | derivational |  | waits for transformation |
| TR-15 | a transformation is judged against a frozen baseline | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-15a | genesis meets its own rules and its profile | **A** | `construction.admission` | `proposal_carries_policy_artifact` |  | observational |  | mechanical |
| TR-16 | a claim about the system is read, never asserted | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-17 | realization follows the design alone | **B** | `transformation` |  | pending | comparative |  | waits for transformation |
| TR-18 | realization follows the design alone | **B** | `transformation` |  | pending | comparative |  | waits for transformation |
| TR-19 | an amendment never states less than it replaces | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-20 | realization covers everything asked, and nothing else | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-21 | realization covers everything asked, and nothing else | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-22 | a transformation is complete only when its result runs | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-23 | a transformation is complete only when its result runs | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-24 | two readers of a rule set read one declaration | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| TR-25 | governed content lives in declared registers | **B** | `transformation` |  | pending | structural |  | waits for transformation |

## PPCN_IDENTITY_V0 · part `4c`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| ID-1 | each artifact declares its own identity | **A** | `construction.admission` | `candidate_declares_no_identity` |  | observational |  | mechanical |
| ID-2 | each artifact declares its own identity | **A** | `construction.admission` | `candidate_declares_no_identity` |  | observational |  | mechanical |
| ID-3 | identity and digests follow meaning, not form | **C** | `construction.normalization` |  | by_construction | structural | format tests | The canonical form decides identity, not the file's bytes |
| ID-4 | each identity belongs to one artifact | **A** | `construction.composition` | `two_candidates_declare_one_identity` |  | observational |  | mechanical |
| ID-5 | an amendment never changes what an artifact means | **A** | `construction.admission` | `identity_kept_while_canonical_form_changed` |  | observational |  | mechanical |
| ID-6 | identities carry no order | **C** | `construction.throughout` |  | by_construction | structural | review | Check: our names end in _V0. Does the standard read a version in the name as ordering? |
| ID-7 | moving an artifact changes nothing about it | **C** | `construction.throughout` |  | by_construction | structural | test to write | Construction ignores paths. Test: move a file and get the same identity |
| ID-8 | moving an artifact changes nothing about it | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as ID-7 |
| ID-9 | moving an artifact changes nothing about it | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as ID-7 |
| ID-10 | each reference matches one identity exactly | **A** | `construction.resolution` | `reference_has_no_exact_match_in_index` |  | observational |  | mechanical |
| ID-11 | construction considers only what the proposal lists | **A** | `construction.admission` | `candidate_differs_from_proposal` |  | observational |  | mechanical |
| ID-12 | a namespace names, and grants nothing | **C** | `construction.throughout` |  | by_construction | structural | none needed | Construction reads authority only from the governance field, never from the platform:: prefix |
| ID-13 | each reference matches one identity exactly | **A** | `construction.resolution` | `reference_has_no_exact_match_in_index` |  | observational |  | mechanical |
| ID-14 | each reference matches one identity exactly | **A** | `construction.resolution` | `reference_has_no_exact_match_in_index` |  | observational |  | mechanical |
| ID-15 | a snapshot's identity comes from its content | **C** | `sealing` |  | by_construction | structural | acceptance: the sealed genesis | The snapshot's identity covers every leaf's identity |

## PPCN_INSPECTION_V0 · part `5b`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| IN-1 | answering a question changes nothing and runs nothing | **B** | `inspection` |  | pending | structural |  | waits for inspection |
| IN-2 | answering a question changes nothing and runs nothing | **B** | `inspection` |  | pending | structural |  | waits for inspection |
| IN-3 | every question is a declared read operation | **B** | `inspection` |  | pending | structural |  | waits for inspection |
| IN-4 | a read operation says whether it reads or queries | **B** | `inspection` |  | pending | structural |  | waits for inspection |
| IN-5 | a read operation says whether it reads or queries | **B** | `inspection` |  | pending | structural |  | waits for inspection |
| IN-6 | the system can answer what it contains, governs, determined and is | **A** | `construction.composition` | `read_surface_leaves_a_question_unanswered` |  | observational |  | mechanical |
| IN-7 | inspection reads the sealed system, never its machinery | **B** | `inspection` |  | pending | structural |  | waits for inspection |
| IN-8 | the system answers; the caller does not assemble | **B** | `inspection` |  | pending | comparative |  | waits for inspection |
| IN-9 | an unanswerable question is refused, never answered empty | **B** | `inspection` |  | pending | structural |  | Inspection arrives in a later slice. It claimed `question_unanswerable_or_material_unreadable`, which nothing evaluates |
| IN-10 | an unanswerable question is refused, never answered empty | **B** | `inspection` |  | pending | structural |  | Inspection arrives in a later slice. It claimed `question_unanswerable_or_material_unreadable`, which nothing evaluates |
| IN-11 | the system can answer what it contains, governs, determined and is | **A** | `construction.composition` | `read_surface_leaves_a_question_unanswered` |  | observational |  | mechanical |
| IN-12 | every read proceeds by a determination | **A** | `construction.composition` | `governed_by_names_an_element_without_authority` |  | observational |  | mechanical |
| IN-13 | every question is a declared read operation | **B** | `inspection` |  | pending | structural |  | waits for inspection |
| IN-14 | inspection reads the sealed system, never its machinery | **B** | `inspection` |  | pending | structural |  | waits for inspection |
| IN-15 | inspection is its own boundary | **A** | `construction.declaration` | `read_surface_reach_unstated` |  | observational |  | mechanical |
| IN-16 | every read proceeds by a determination | **B** | `inspection` |  | pending | structural |  | waits for inspection |

## PPCN_KIND_VOCABULARY_V0 · part `2d`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| KV-1 | the profile names the vocabulary | **A** | `construction.composition` | `vocabulary_not_named_by_profile` |  | observational |  | decided in the pilot |
| KV-2 | the vocabulary is closed | **A** | `construction.classification` | `kind_absent_or_unregistered` |  | observational |  | decided in the pilot |
| KV-3 | only the vocabulary admits a kind | **A** | `construction.composition` | `vocabulary_and_registry_disagree` |  | observational |  | decided in the pilot |
| KV-4 | one kind name per machine block | **A** | `construction.classification` | `kind_absent_or_unregistered` |  | observational |  | decided in the pilot |
| KV-5 | no kind read from a name or place | **A** | `construction.classification` | `kind_absent_or_unregistered` |  | observational |  | decided in the pilot |
| KV-6 | vocabulary revisions are governed | **A** | `construction.admission` | `proposal_carries_policy_artifact` |  | observational |  | decided in the pilot |
| KV-7 | aliases never classify | **A** | `construction.classification` | `kind_absent_or_unregistered` |  | observational |  | decided in the pilot |
| KV-8 | a new version needs a new meaning | **A** | `construction.admission` | `version_raised_without_semantic_change` |  | observational |  | decided in the pilot |
| KV-9 | no kind is required | **D** | `construction.throughout` |  | not_platform | structural |  | decided in the pilot |
| KV-10 | the vocabulary says which kinds need governance | **A** | `construction.classification` | `governance_assertion_missing_where_kind_requires` |  | observational |  | decided in the pilot |

## PPCN_MACHINE_BLOCK_V0 · part `2c`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| MB-1 | each artifact has one machine block, and only the block counts | **A** | `construction.reading` | `candidate_has_no_block_or_more_than_one` |  | observational |  | mechanical |
| MB-2 | each artifact has one machine block, and only the block counts | **A** | `construction.reading` | `candidate_has_no_block_or_more_than_one` |  | observational |  | mechanical |
| MB-3 | identity and digests follow meaning, not form | **C** | `construction.normalization` |  | by_construction | structural | format tests | Same as ID-3 |
| MB-4 | the kind defines every declaration field | **A** | `construction.declaration` | `declaration_field_not_defined_by_kind` |  | observational |  | mechanical |
| MB-5 | the envelope holds exactly its listed fields | **A** | `construction.reading` | `envelope_field_missing_or_unlisted` |  | observational |  | mechanical |
| MB-6 | moving an artifact changes nothing about it | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as ID-7 |
| MB-7 | a namespace names, and grants nothing | **A** | `construction.throughout` | `envelope_field_missing_or_unlisted` |  | observational |  | The envelope requires each one in its own field |
| MB-8 | the envelope names one listed kind | **A** | `construction.classification` | `kind_absent_or_unregistered` |  | observational |  | mechanical |
| MB-9 | the envelope names one listed kind | **A** | `construction.classification` | `kind_absent_or_unregistered` |  | observational |  | mechanical |
| MB-10 | a kind that must name its governance always does | **A** | `construction.classification` | `governance_assertion_missing_where_kind_requires` |  | observational |  | mechanical |
| MB-11 | the declaration fits its kind contract | **A** | `construction.declaration` | `declaration_field_not_defined_by_kind` |  | observational |  | chose `declaration_field_not_defined_by_kind` of `declaration_field_not_defined_by_kind`, `declaration_value_misfits_contract`, `envelope_field_missing_or_unlisted` |
| MB-12 | every declaration field has a role and a disposition | **A** | `construction.declaration` |  | pending | structural | to write | Check whether the kind contracts give each declaration field a role and a disposition |
| MB-13 | construction adds no meaning and no authority | **C** | `construction.throughout` |  | by_construction | derivational | acceptance: the sealed genesis | Sealing writes only leaves that come from admitted machine blocks |
| MB-14 | adding a kind leaves the machine block alone | **D** | `construction.throughout` |  | not_platform | structural |  | the text binds the standard |
| MB-15 | only artifacts carry a kind | **A** | `construction.declaration` | `declaration_field_not_defined_by_kind` |  | observational |  | A kind field inside a declaration is refused unless its contract defines it |

## PPCN_ONTOLOGY_V0 · part `2b`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| GO-1 | every kind declares one category and its provenance | **A** | `construction.throughout` |  | pending | structural | to write | Check that the vocabulary gives each kind exactly one category |
| GO-2 | an element's provenance is fixed when it comes to exist | **A** | `construction.throughout` |  | pending | structural | to write | Same as EV-12 |
| GO-3 | every kind declares one category and its provenance | **A** | `construction.throughout` |  | pending | structural | to write | Same as GO-1, with the provenance constraint |
| GO-4 | relationships never change a category | **C** | `construction.throughout` |  | by_construction | structural | none needed | Construction reads the category only from the vocabulary |
| GO-5 | an artifact refers only where its category allows | **A** | `construction.composition` | `reference_outside_category_contract` |  | observational |  | mechanical |
| GO-6 | only normative elements govern | **A** | `construction.composition` | `governed_by_names_an_element_without_authority` |  | observational |  | mechanical |
| GO-7 | only normative elements govern | **A** | `construction.composition` | `governed_by_names_an_element_without_authority` |  | observational |  | mechanical |
| GO-8 | only normative elements govern | **A** | `construction.composition` | `governed_by_names_an_element_without_authority` |  | observational |  | mechanical |
| GO-9 | an element's provenance is fixed when it comes to exist | **A** | `construction.throughout` |  | pending | structural | to write | Same as GC-8 |
| GO-10 | authority, ownership, scope and concern stay apart | **C** | `construction.throughout` |  | by_construction | structural | none needed | Construction reads jurisdiction from authorities, never from a category |
| GO-11 | a namespace names, and grants nothing | **A** | `construction.throughout` | `envelope_field_missing_or_unlisted` |  | observational |  | Same as MB-7 |
| GO-12 | adding a kind leaves the machine block alone | **C** | `construction.throughout` |  | by_construction | structural | experiment B | A new kind needs a vocabulary entry and a contract, and nothing else |

## PPCN_PLATFORM_PROFILE_V0 · part `6a`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| NP-1 | a profile narrows the family and never widens it | **B** | `construction.declaration` |  | pending | structural |  | Checking a profile against the whole family needs the master checklist (slice 2) |
| NP-2 | a profile narrows the family and never widens it | **B** | `construction.declaration` |  | pending | structural |  | Same as NP-1 |
| NP-3 | a profile adds no meaning and no facility | **B** | `construction.declaration` |  | pending | structural |  | Same as NP-1 |
| NP-4 | a profile narrows the family and never widens it | **D** | `construction.declaration` |  | not_platform | structural |  | the text binds the standard |
| NP-5 | a profile adds no meaning and no facility | **B** | `construction.declaration` |  | pending | structural |  | Same as NP-1 |
| NP-6 | a profile's own obligations are enforced | **A** | `construction.composition` | `placement_role_outside_environment` |  | observational |  | mechanical |
| NP-7 | a proposal never carries the policy that judges it | **A** | `construction.admission` | `proposal_carries_policy_artifact` |  | observational |  | mechanical |
| NP-8 | a profile decides every item its claims need | **B** | `construction.declaration` |  | pending | structural |  | The master checklist (slice 2) lists every deferred item |
| NP-9 | an amendment never changes what an artifact means | **A** | `construction.admission` | `identity_kept_while_canonical_form_changed` |  | observational |  | mechanical |
| NP-10 | a derived profile names its base and narrows it | **B** | `construction.declaration` |  | pending | structural |  | Slice 1 has no derived profile |
| NP-11 | a profile narrows the family and never widens it | **B** | `construction.declaration` |  | pending | structural |  | Same as NP-1 |
| NP-12 | a profile decides every item its claims need | **B** | `construction.declaration` |  | pending | structural |  | Same as NP-8 |

## PPCN_PROJECTION_V0 · part `4b`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| PJ-1 | every selected projection has a contract | **A** | `construction.projection` | `selected_projection_has_no_contract` |  | observational |  | mechanical |
| PJ-2 | a derivation reads only its source | **C** | `construction.projection` |  | by_construction | structural | acceptance: a projection the profile selects is gone | Sealing derives projections in code from the leaves alone |
| PJ-3 | every selected projection has a contract | **A** | `construction.composition` | `projection_contract_misnamed_or_shared` |  | observational |  | chose `projection_contract_misnamed_or_shared` of `projection_contract_misnamed_or_shared`, `selected_projection_has_no_contract` |
| PJ-4 | a projection claims only what its source entails | **C** | `construction.projection` |  | by_construction | derivational | none needed | Same as PJ-2 |
| PJ-5 | a derivation refuses where its source leaves a value open | **C** | `construction.projection` |  | by_construction | structural | acceptance: a projection the profile selects is gone | Sealing refuses where the source leaves a gap. It claimed `source_leaves_projection_open`, which nothing evaluates |
| PJ-6 | a projection carries everything its contract lists | **C** | `construction.projection` |  | by_construction | structural | acceptance: a projection the profile selects is gone | Acceptance checks every projection the profile selects. It claimed `projection_lacks_what_its_contract_carries`, which nothing evaluates |
| PJ-7 | the source governs, and nobody edits a projection | **C** | `construction.throughout` |  | by_construction | structural | none needed | Projections are regenerated, never compared, so the source always governs |
| PJ-8 | the source governs, and nobody edits a projection | **C** | `construction.throughout` |  | by_construction | structural | test to write | Check: acceptance must derive each projection again and refuse one that was edited |
| PJ-9 | a projection claims only what its source entails | **C** | `construction.projection` |  | by_construction | derivational | test to write | Same as PJ-8 |
| PJ-10 | a projection names its source and gains no authority | **A** | `construction.projection` |  | pending | structural | to write | Check whether a projection's file carries its source and derivation |
| PJ-11 | a projection names its source and gains no authority | **C** | `construction.projection` |  | by_construction | structural | none needed | Construction never reads a projection as an authority |
| PJ-12 | a projection claims only what its source entails | **C** | `construction.projection` |  | by_construction | derivational | none needed | Each projection is derived from the same leaves by one rule |

## PPCN_RUNTIME_V0 · part `3c`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| RT-1 | the runtime holds no domain meaning | **B** | `execution` |  | pending | structural |  | waits for execution |
| RT-2 | execution uses only what the snapshot holds | **B** | `execution` |  | pending | structural |  | waits for execution |
| RT-3 | acceptance checks the whole snapshot before anything runs | **C** | `acceptance` |  | by_construction | structural | acceptance: every case | Acceptance refuses the whole snapshot on any failure. It claimed `snapshot_fails_an_acceptance_check`, which nothing evaluates |
| RT-4 | a sealed snapshot never changes | **C** | `sealing` |  | by_construction | structural | none needed | Acceptance only reads the snapshot |
| RT-5 | a snapshot means the same on every agent | **B** | `execution` |  | pending | comparative |  | waits for execution |
| RT-6 | where the declarations are silent, the run refuses | **B** | `execution` |  | pending | structural |  | waits for execution |
| RT-7 | effects leave only through declared surfaces | **B** | `execution` |  | pending | structural |  | waits for execution |
| RT-8 | evidence is written as the decision is made | **B** | `construction.throughout` |  | pending | structural |  | The runtime arrives in a later slice |
| RT-9 | where the declarations are silent, the run refuses | **B** | `execution` |  | pending | structural |  | waits for execution |
| RT-10 | the runtime carries nothing between runs | **B** | `execution` |  | pending | structural |  | waits for execution |
| RT-11 | the runtime holds no domain meaning | **B** | `execution` |  | pending | structural |  | waits for execution |
| RT-12 | a snapshot means the same on every agent | **B** | `execution` |  | pending | comparative |  | waits for execution |
| RT-13 | the runtime never works out what governs | **B** | `execution` |  | pending | structural |  | waits for execution |

## PPCN_SEMANTIC_MODEL_V0 · part `1b`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| SM-1 | every change is a governed transition | **A** | `construction.throughout` | `proposal_carries_policy_artifact` |  | observational |  | Same as GS-7 |
| SM-2 | the decision comes before the change | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Same as AI-4 |
| SM-3 | every supplied rule runs, before its effect | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Same as EN-6 |
| SM-4 | a closure is complete before anything is judged | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as CA-12 |
| SM-5 | rules compose by dominance, in any order | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Any finding refuses. No rule admits anything |
| SM-5a | rules compose by dominance, in any order | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Same as SM-5 |
| SM-6 | evaluating a rule changes nothing | **C** | `construction.throughout` |  | by_construction | structural | none needed | The condition language has no way to change anything |
| SM-7 | a refusal is total, final and never a warning | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Same as GC-6 |
| SM-7a | an admitted change never rests half applied | **B** | `execution` |  | pending | structural |  | waits for execution |
| SM-7b | the decision comes before the change | **C** | `construction.throughout` |  | by_construction | structural | parity: every refusal case | Construction builds the closure against the baseline it changes |
| SM-8 | the record classification meets the evidence floor | **A** | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational |  | mechanical |
| SM-9 | every change is a governed transition | **A** | `construction.throughout` | `proposal_carries_policy_artifact` |  | observational |  | Same as GS-7 |
| SM-10 | only determinative content must repeat, and only it decides | **C** | `construction.throughout` |  | by_construction | structural | test to write | Same as GC-9 |
| SM-11 | genesis meets its own rules and its profile | **C** | `construction.composition` |  | by_construction | structural | parity: clean genesis | Construction judges genesis against its own closure and its claimed profile |
| SM-12 | a stranger can check every record | **B** | `construction.throughout` |  | pending | structural |  | Conformance checking arrives in slice 2 |

## PPCN_SNAPSHOT_V0 · part `3b`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| SN-1 | a sealed snapshot never changes | **C** | `sealing` |  | by_construction | structural | baseline: a tampered baseline | Snapshots are named by their digest, so any change gives a different one |
| SN-2 | a snapshot's identity comes from its content | **C** | `sealing` |  | by_construction | structural | acceptance: the sealed genesis | Acceptance computes the identity from every leaf |
| SN-3 | a snapshot's identity comes from its content | **C** | `sealing` |  | by_construction | structural | format tests | Same as SN-2 |
| SN-4 | execution uses only what the snapshot holds | **B** | `execution` |  | pending | structural |  | waits for execution |
| SN-5 | a snapshot says what it holds and what it claims | **C** | `sealing` |  | by_construction | derivational | acceptance: the profile names a discharge acceptance cannot perform | The self-description lists leaves, integrity, provenance and profile |
| SN-6 | a snapshot says what it holds and what it claims | **C** | `sealing` |  | by_construction | derivational | acceptance: the sealed genesis | Check: the identity covers the self-description |
| SN-7 | a proposal never carries the policy that judges it | **A** | `construction.admission` | `proposal_carries_policy_artifact` |  | observational |  | mechanical |
| SN-8 | acceptance checks the whole snapshot before anything runs | **C** | `acceptance` |  | by_construction | structural | acceptance: every case | Acceptance checks integrity, identity, totality and profile. It claimed `snapshot_fails_an_acceptance_check`, which nothing evaluates |
| SN-9 | acceptance checks the whole snapshot before anything runs | **C** | `acceptance` |  | by_construction | structural | acceptance: every case | Same as RT-3. It claimed `snapshot_fails_an_acceptance_check`, which nothing evaluates |
| SN-10 | execution uses only what the snapshot holds | **B** | `execution` |  | pending | structural |  | waits for execution |
| SN-11 | a snapshot means the same on every agent | **B** | `execution` |  | pending | comparative |  | waits for execution |
| SN-12 | a sealed snapshot never changes | **C** | `sealing` |  | by_construction | structural | baseline: a baseline artifact changed in place | Change goes through a successor snapshot |
| SN-13 | the first snapshot meets every snapshot rule | **C** | `acceptance` |  | by_construction | structural | acceptance: the sealed genesis | Genesis passes the same acceptance as any snapshot |
| SN-14 | a snapshot says what it holds and what it claims | **C** | `sealing` |  | by_construction | derivational | format tests | Check: the specification states what the whole digest covers |

## PPCN_SUPERSESSION_V0 · part `4e`

| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |
|---|---|---|---|---|---|---|---|---|
| SU-1 | supersession never moves a reference | **A** | `construction.throughout` | `reference_to_superseded_identity` |  | observational |  | Baseline case: a candidate that still names the superseded artifact |
| SU-2 | supersession never moves a reference | **C** | `construction.throughout` |  | by_construction | structural | none needed | Construction has no deletion or renaming. Only a declared supersession supersedes |
| SU-3 | only the successor records a supersession | **A** | `construction.throughout` |  | pending | structural | to write | Check: baseline case "a supersession of an identity the baseline lacks" may already cover it |
| SU-4 | only the successor records a supersession | **A** | `construction.throughout` |  | pending | structural | to write | Check: same baseline case as SU-3 |
| SU-5 | nothing refers to a superseded artifact | **A** | `construction.composition` | `reference_to_superseded_identity` |  | observational |  | mechanical |
| SU-6 | nothing refers to a superseded artifact | **A** | `construction.composition` | `reference_to_superseded_identity` |  | observational |  | mechanical |
| SU-7 | a superseded artifact leaves execution and stays in the record | **B** | `construction.projection` |  | pending | structural |  | Projections that execution consumes arrive with execution |
| SU-8 | only a recorded human decision deletes | **B** | `transformation` |  | pending | structural |  | waits for transformation |
| SU-9 | a supersession lists everything it invalidates | **B** | `construction.composition` |  | pending | derivational |  | Slice 1 has no composition across parties |
| SU-10 | a superseded profile leaves past claims as they were | **B** | `acceptance` |  | pending | structural |  | Slice 1 has no superseded profile |
| SU-11 | an amendment never changes what an artifact means | **A** | `construction.admission` | `identity_kept_while_canonical_form_changed` |  | observational |  | mechanical |
| SU-12 | only a recorded human decision deletes | **B** | `transformation` |  | pending | structural |  | waits for transformation |
