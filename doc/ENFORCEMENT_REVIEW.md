# Enforcement review

This sheet drafts every constitution's decision table from today's invariants. Each row decides
one requirement of the standard. Read a constitution's rows beside its reading view in `views/`,
which shows each requirement's text. Then confirm or edit each row. The rollout reads this sheet
back, writes the tables into the constitutions, and generates one invariant for each row.

**What to edit.** `Gap` takes `pending`, when a later activity will refuse a violation, or
`not_platform`, when the requirement binds the standard's own documents. `Refused when` takes a
condition that refuses a violation today; a row with one needs no gap. `Title` takes a few plain
words. The `Flag` column says how the row was drafted, and which rows need your judgment.

| Drafted as | Rows |
|---|---|
| chose a condition | 4 |
| claimed, never evaluated | 16 |
| decided in the pilot | 10 |
| mechanical | 49 |
| property | 220 |
| **Total** | **299** |

## PPCN_ARCHITECTURAL_INVARIANTS_V0 · part `1c`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| AI-1 | Behavior originates in declaration | `execution` |  | pending | structural | proposed: waits for execution |
| AI-2 | No ambient authority | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| AI-3 | The activities do not trade places | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| AI-4 | Determination precedes effect | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| AI-5 | Resolution completes before what depends on it | `construction.declaration` | `declaration_value_misfits_contract` |  | observational | mechanical |
| AI-6 | Absence is not permission | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| AI-7 | Refusal dominates | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| AI-8 | Refusal leaves no residue | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| AI-9 | Identity is derived, sealing is real | `sealing` |  | pending | structural | proposed: waits for sealing |
| AI-10 | Execution consumes a verified sealed representation | `acceptance` |  | pending | structural | claimed refusal, nothing evaluates `snapshot_fails_an_acceptance_check` |
| AI-11 | Structure is complete before execution | `execution` |  | pending | structural | proposed: waits for execution |
| AI-12 | Nothing enters by discovery | `construction.admission` | `candidate_differs_from_proposal` |  | observational | mechanical |
| AI-13 | Effects occur only through declared surfaces | `execution` |  | pending | structural | proposed: waits for execution |
| AI-14 | Every determination is evidenced | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| AI-15 | Evidence is output only | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| AI-16 | Evidence is checkable without its producer | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| AI-17 | Change occurs only by governed transformation | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |

## PPCN_CAPABILITY_V0 · part `3d`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| CP-1 | a capability is reached only through its contract | `execution` |  | pending | structural | proposed: waits for execution |
| CP-2 | a capability contract closes its inputs, outputs and outcomes | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| CP-3 | a capability is reached only through its contract | `execution` |  | pending | structural | proposed: waits for execution |
| CP-4 | an undeclared or unrouted outcome stops the run | `execution` |  | pending | structural | claimed refusal, nothing evaluates `outcome_undeclared_or_unrouted` |
| CP-5 | execution uses only what the snapshot holds | `execution` |  | pending | structural | proposed: waits for execution |
| CP-6 | a capability is reached only through its contract | `execution` |  | pending | structural | proposed: waits for execution |
| CP-7 | a transform never reaches an effect | `construction.declaration` | `transform_reaches_an_effecting_capability` |  | observational | mechanical |
| CP-8 | effects leave only through declared surfaces | `execution` |  | pending | structural | proposed: waits for execution |
| CP-9 | a binding is declared and changes nothing | `construction.resolution` |  | pending | structural | judgment: a property checked at construction |
| CP-10 | any realization of a contract gives the same consequences | `execution` |  | pending | comparative | proposed: waits for execution |
| CP-11 | only normative elements govern | `construction.composition` | `governed_by_names_an_element_without_authority` |  | observational | mechanical |
| CP-12 | a capability contract closes its inputs, outputs and outcomes | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| CP-13 | every reachable outcome has an answer | `construction.structure` |  | pending | structural | claimed refusal, nothing evaluates `reachable_outcome_has_no_answer` |

## PPCN_CLOSURE_AUTHORITY_V0 · part `2e`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| CA-1 | authority, ownership, scope and concern stay apart | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| CA-2 | every authority comes from a declared act | `construction.composition` | `authority_not_constituted` |  | observational | chose `authority_not_constituted` of `authority_lacks_jurisdiction_over_subject`, `authority_not_constituted` |
| CA-3 | every authority comes from a declared act | `construction.composition` | `two_authorities_claim_one_decision` |  | observational | chose `two_authorities_claim_one_decision` of `authority_not_constituted`, `two_authorities_claim_one_decision` |
| CA-4 | the profile's authority is not the platform's | `construction.composition` | `profile_authority_governs_its_own_subjects` |  | observational | mechanical |
| CA-5 | no delegation exceeds its source | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| CA-6 | authority, ownership, scope and concern stay apart | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| CA-7 | a scope is a stated set | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| CA-8 | governance moves only by declaration | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| CA-9 | governance moves only by declaration | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| CA-10 | a closure is complete before anything is judged | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| CA-11 | an artifact's authority governs its kind | `construction.classification` | `authority_lacks_jurisdiction_over_subject` |  | observational | mechanical |
| CA-12 | a rule refusal and a closure failure look different | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |

## PPCN_CONSTRUCTION_V0 · part `4a`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| GC-1 | construction decides without running anything | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GC-2 | construction decides without running anything | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GC-3 | each obligation relies only on earlier ones | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GC-4 | construction considers only what the proposal lists | `construction.admission` | `candidate_differs_from_proposal` |  | observational | mechanical |
| GC-5 | each obligation relies only on earlier ones | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GC-6 | a refused construction leaves nothing behind | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GC-7 | construction refuses and never repairs | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GC-8 | construction adds no meaning and no authority | `construction.throughout` |  | pending | derivational | judgment: a property checked at construction |
| GC-9 | the same proposal always builds the same snapshot | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GC-10 | the same proposal always builds the same snapshot | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GC-11 | rules about the whole are checked over the whole | `construction.composition` |  | pending | structural | judgment: a property checked at construction |
| GC-12 | every copy of one artifact matches | `construction.composition` |  | pending | structural | claimed refusal, nothing evaluates `copies_of_one_identity_differ` |
| GC-13 | what construction wrote matches what it decided | `construction.verification` |  | pending | derivational | claimed refusal, nothing evaluates `materialized_differs_from_determined` |
| GC-14 | construction adds no meaning and no authority | `construction.throughout` |  | pending | derivational | judgment: a property checked at construction |
| GC-15 | every reachable outcome has an answer | `construction.structure` |  | pending | structural | claimed refusal, nothing evaluates `reachable_outcome_has_no_answer` |

## PPCN_ENFORCEMENT_V0 · part `2f`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| EN-1 | every obligation in force has an invariant | `construction.composition` | `obligation_without_assertion` |  | observational | mechanical |
| EN-2 | every invariant names the obligation it enforces | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EN-3 | an invariant refuses only what its obligation forbids | `construction.throughout` |  | pending | derivational | judgment: a property checked at construction |
| EN-4 | an invariant refuses only what its obligation forbids | `construction.throughout` |  | pending | derivational | judgment: a property checked at construction |
| EN-5 | every refusal invariant can actually refuse | `construction.declaration` | `invariant_form_and_evidence_disagree` |  | observational | mechanical |
| EN-6 | every supplied rule runs, before its effect | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EN-7 | every supplied rule runs, before its effect | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EN-8 | a refusal shows what refused what, and why | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EN-9 | a rule refusal and a closure failure look different | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EN-10 | a refusal is total, final and never a warning | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EN-11 | a refusal is total, final and never a warning | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EN-12 | refusals leave full evidence, and evidence decides nothing | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EN-13 | refusals leave full evidence, and evidence decides nothing | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EN-14 | a refusal shows what refused what, and why | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |

## PPCN_ENVIRONMENT_PROFILE_V0 · part `6b`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| EE-1 | a snapshot means the same on every agent | `execution` |  | pending | comparative | proposed: waits for execution |
| EE-2 | an environment constrains execution and governs nothing | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| EE-3 | an environment constrains execution and governs nothing | `construction.declaration` |  | not_platform | structural | proposed: the text binds the standard |
| EE-4 | an undeclared environment fact changes no consequence | `execution` |  | pending | structural | proposed: waits for execution |
| EE-5 | an undeclared environment fact changes no consequence | `execution` |  | pending | structural | proposed: waits for execution |
| EE-6 | a snapshot means the same on every agent | `execution` |  | pending | comparative | proposed: waits for execution |
| EE-7 | a closure is complete before anything is judged | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EE-8 | an environment constrains execution and governs nothing | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |

## PPCN_EVIDENCE_V0 · part `3e`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| EV-1 | the record classification meets the evidence floor | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational | mechanical |
| EV-2 | evidence is written as the decision is made | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EV-3 | refusals leave full evidence, and evidence decides nothing | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EV-4 | refusals leave full evidence, and evidence decides nothing | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EV-5 | the record classification meets the evidence floor | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational | mechanical |
| EV-6 | only determinative content must repeat, and only it decides | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EV-7 | only determinative content must repeat, and only it decides | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EV-8 | an attestation names who, what and which property | `acceptance` |  | pending | structural | proposed: waits for acceptance |
| EV-9 | an attestation is a claim, never a proof | `acceptance` |  | pending | structural | proposed: waits for acceptance |
| EV-10 | an attestation names who, what and which property | `acceptance` |  | pending | structural | proposed: waits for acceptance |
| EV-11 | construction adds no meaning and no authority | `construction.throughout` |  | pending | derivational | judgment: a property checked at construction |
| EV-12 | every produced element names its source | `construction.throughout` |  | pending | derivational | judgment: a property checked at construction |
| EV-13 | evidence, attestation and provenance grant nothing | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EV-14 | evidence, attestation and provenance grant nothing | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EV-15 | four identities stay apart | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EV-16 | a stranger can check every record | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EV-17 | the record classification meets the evidence floor | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational | mechanical |
| EV-18 | the record classification meets the evidence floor | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational | mechanical |
| EV-19 | the record classification meets the evidence floor | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational | mechanical |

## PPCN_EXECUTION_V0 · part `3a`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| EX-1 | execution uses only what the snapshot holds | `execution` |  | pending | structural | proposed: waits for execution |
| EX-2 | routing comes from the snapshot alone | `execution` |  | pending | structural | proposed: waits for execution |
| EX-3 | routing comes from the snapshot alone | `execution` |  | pending | structural | proposed: waits for execution |
| EX-4 | routing comes from the snapshot alone | `execution` |  | pending | structural | proposed: waits for execution |
| EX-5 | an undeclared or unrouted outcome stops the run | `execution` |  | pending | structural | claimed refusal, nothing evaluates `outcome_undeclared_or_unrouted` |
| EX-6 | where the declarations are silent, the run refuses | `execution` |  | pending | structural | proposed: waits for execution |
| EX-7 | execution uses only what the snapshot holds | `execution` |  | pending | structural | proposed: waits for execution |
| EX-8 | every change is a governed transition | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EX-9 | only a store's owner writes it | `execution` |  | pending | structural | proposed: waits for execution |
| EX-10 | effects leave only through declared surfaces | `execution` |  | pending | structural | proposed: waits for execution |
| EX-11 | an event never starts a run | `execution` |  | pending | structural | proposed: waits for execution |
| EX-12 | a step's result fits its contract | `execution` |  | pending | structural | claimed refusal, nothing evaluates `step_result_misfits_contract` |
| EX-13 | how a request arrived changes nothing | `execution` |  | pending | structural | proposed: waits for execution |
| EX-14 | where the declarations are silent, the run refuses | `execution` |  | pending | structural | proposed: waits for execution |
| EX-15 | the record classification meets the evidence floor | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational | mechanical |
| EX-16 | a refusal shows what refused what, and why | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| EX-17 | routing comes from the snapshot alone | `execution` |  | pending | structural | proposed: waits for execution |
| EX-18 | an undeclared or unrouted outcome stops the run | `execution` |  | pending | structural | claimed refusal, nothing evaluates `outcome_undeclared_or_unrouted` |

## PPCN_GOVERNANCE_V0 · part `2a`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| GS-1 | a governing relation exists only by declaration | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GS-2 | both ends of a governing relation agree | `construction.composition` | `governing_relation_ends_disagree` |  | observational | mechanical |
| GS-3 | nothing exists that was not authorized | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GS-4 | authorization decides existence, prohibition decides occurrence | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GS-5 | every governing element is an ordinary, governed artifact | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GS-6 | every governing element is an ordinary, governed artifact | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GS-7 | every governing element is an ordinary, governed artifact | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GS-8 | rules compose by dominance, in any order | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GS-9 | authority, ownership, scope and concern stay apart | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |

## PPCN_GOVERNED_TRANSFORMATION_V0 · part `4d`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| TR-1 | a dossier records a change and never joins the system | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-2 | governed content lives in declared registers | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-3 | phase rules are declared data, and every one runs | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-3a | every refusal invariant can actually refuse | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| TR-4 | phase rules are declared data, and every one runs | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-5 | governed content lives in declared registers | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-5a | governed content lives in declared registers | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-6 | business language stays apart from bound identity | `transformation` |  | pending | comparative | proposed: waits for transformation |
| TR-7 | business language stays apart from bound identity | `transformation` |  | pending | comparative | proposed: waits for transformation |
| TR-8 | only the rule set decides whether a document proceeds | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-9 | an open question is asked, never guessed | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-10 | human content enters once and survives both ways | `transformation` |  | pending | comparative | proposed: waits for transformation |
| TR-11 | human content enters once and survives both ways | `transformation` |  | pending | comparative | proposed: waits for transformation |
| TR-12 | a person accepts at a declared gate | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-13 | any worker gives the same registers from the same answers | `transformation` |  | pending | comparative | proposed: waits for transformation |
| TR-14 | a projected phase is generated, never hand-written | `transformation` |  | pending | derivational | proposed: waits for transformation |
| TR-15 | a transformation is judged against a frozen baseline | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-15a | genesis meets its own rules and its profile | `construction.admission` | `proposal_carries_policy_artifact` |  | observational | mechanical |
| TR-16 | a claim about the system is read, never asserted | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-17 | realization follows the design alone | `transformation` |  | pending | comparative | proposed: waits for transformation |
| TR-18 | realization follows the design alone | `transformation` |  | pending | comparative | proposed: waits for transformation |
| TR-19 | an amendment never states less than it replaces | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-20 | realization covers everything asked, and nothing else | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-21 | realization covers everything asked, and nothing else | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-22 | a transformation is complete only when its result runs | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-23 | a transformation is complete only when its result runs | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-24 | two readers of a rule set read one declaration | `transformation` |  | pending | structural | proposed: waits for transformation |
| TR-25 | governed content lives in declared registers | `transformation` |  | pending | structural | proposed: waits for transformation |

## PPCN_IDENTITY_V0 · part `4c`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| ID-1 | each artifact declares its own identity | `construction.admission` | `candidate_declares_no_identity` |  | observational | mechanical |
| ID-2 | each artifact declares its own identity | `construction.admission` | `candidate_declares_no_identity` |  | observational | mechanical |
| ID-3 | identity and digests follow meaning, not form | `construction.normalization` |  | pending | structural | judgment: a property checked at construction |
| ID-4 | each identity belongs to one artifact | `construction.composition` | `two_candidates_declare_one_identity` |  | observational | mechanical |
| ID-5 | an amendment never changes what an artifact means | `construction.admission` | `identity_kept_while_canonical_form_changed` |  | observational | mechanical |
| ID-6 | identities carry no order | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| ID-7 | moving an artifact changes nothing about it | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| ID-8 | moving an artifact changes nothing about it | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| ID-9 | moving an artifact changes nothing about it | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| ID-10 | each reference matches one identity exactly | `construction.resolution` | `reference_has_no_exact_match_in_index` |  | observational | mechanical |
| ID-11 | construction considers only what the proposal lists | `construction.admission` | `candidate_differs_from_proposal` |  | observational | mechanical |
| ID-12 | a namespace names, and grants nothing | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| ID-13 | each reference matches one identity exactly | `construction.resolution` | `reference_has_no_exact_match_in_index` |  | observational | mechanical |
| ID-14 | each reference matches one identity exactly | `construction.resolution` | `reference_has_no_exact_match_in_index` |  | observational | mechanical |
| ID-15 | a snapshot's identity comes from its content | `sealing` |  | pending | structural | proposed: waits for sealing |

## PPCN_INSPECTION_V0 · part `5b`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| IN-1 | answering a question changes nothing and runs nothing | `inspection` |  | pending | structural | proposed: waits for inspection |
| IN-2 | answering a question changes nothing and runs nothing | `inspection` |  | pending | structural | proposed: waits for inspection |
| IN-3 | every question is a declared read operation | `inspection` |  | pending | structural | proposed: waits for inspection |
| IN-4 | a read operation says whether it reads or queries | `inspection` |  | pending | structural | proposed: waits for inspection |
| IN-5 | a read operation says whether it reads or queries | `inspection` |  | pending | structural | proposed: waits for inspection |
| IN-6 | the system can answer what it contains, governs, determined and is | `construction.composition` | `read_surface_leaves_a_question_unanswered` |  | observational | mechanical |
| IN-7 | inspection reads the sealed system, never its machinery | `inspection` |  | pending | structural | proposed: waits for inspection |
| IN-8 | the system answers; the caller does not assemble | `inspection` |  | pending | comparative | proposed: waits for inspection |
| IN-9 | an unanswerable question is refused, never answered empty | `inspection` |  | pending | structural | claimed refusal, nothing evaluates `question_unanswerable_or_material_unreadable` |
| IN-10 | an unanswerable question is refused, never answered empty | `inspection` |  | pending | structural | claimed refusal, nothing evaluates `question_unanswerable_or_material_unreadable` |
| IN-11 | the system can answer what it contains, governs, determined and is | `construction.composition` | `read_surface_leaves_a_question_unanswered` |  | observational | mechanical |
| IN-12 | every read proceeds by a determination | `construction.composition` | `governed_by_names_an_element_without_authority` |  | observational | mechanical |
| IN-13 | every question is a declared read operation | `inspection` |  | pending | structural | proposed: waits for inspection |
| IN-14 | inspection reads the sealed system, never its machinery | `inspection` |  | pending | structural | proposed: waits for inspection |
| IN-15 | inspection is its own boundary | `construction.declaration` | `read_surface_reach_unstated` |  | observational | mechanical |
| IN-16 | every read proceeds by a determination | `inspection` |  | pending | structural | proposed: waits for inspection |

## PPCN_KIND_VOCABULARY_V0 · part `2d`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| KV-1 | the profile names the vocabulary | `construction.composition` | `vocabulary_not_named_by_profile` |  | observational | decided in the pilot |
| KV-2 | the vocabulary is closed | `construction.classification` | `kind_absent_or_unregistered` |  | observational | decided in the pilot |
| KV-3 | only the vocabulary admits a kind | `construction.composition` | `vocabulary_and_registry_disagree` |  | observational | decided in the pilot |
| KV-4 | one kind name per machine block | `construction.classification` | `kind_absent_or_unregistered` |  | observational | decided in the pilot |
| KV-5 | no kind read from a name or place | `construction.classification` | `kind_absent_or_unregistered` |  | observational | decided in the pilot |
| KV-6 | vocabulary revisions are governed | `construction.admission` | `proposal_carries_policy_artifact` |  | observational | decided in the pilot |
| KV-7 | aliases never classify | `construction.classification` | `kind_absent_or_unregistered` |  | observational | decided in the pilot |
| KV-8 | a new version needs a new meaning | `construction.admission` | `version_raised_without_semantic_change` |  | observational | decided in the pilot |
| KV-9 | no kind is required | `construction.throughout` |  | not_platform | structural | decided in the pilot |
| KV-10 | the vocabulary says which kinds need governance | `construction.classification` | `governance_assertion_missing_where_kind_requires` |  | observational | decided in the pilot |

## PPCN_MACHINE_BLOCK_V0 · part `2c`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| MB-1 | each artifact has one machine block, and only the block counts | `construction.reading` | `candidate_has_no_block_or_more_than_one` |  | observational | mechanical |
| MB-2 | each artifact has one machine block, and only the block counts | `construction.reading` | `candidate_has_no_block_or_more_than_one` |  | observational | mechanical |
| MB-3 | identity and digests follow meaning, not form | `construction.normalization` |  | pending | structural | judgment: a property checked at construction |
| MB-4 | the kind defines every declaration field | `construction.declaration` | `declaration_field_not_defined_by_kind` |  | observational | mechanical |
| MB-5 | the envelope holds exactly its listed fields | `construction.reading` | `envelope_field_missing_or_unlisted` |  | observational | mechanical |
| MB-6 | moving an artifact changes nothing about it | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| MB-7 | a namespace names, and grants nothing | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| MB-8 | the envelope names one listed kind | `construction.classification` | `kind_absent_or_unregistered` |  | observational | mechanical |
| MB-9 | the envelope names one listed kind | `construction.classification` | `kind_absent_or_unregistered` |  | observational | mechanical |
| MB-10 | a kind that must name its governance always does | `construction.classification` | `governance_assertion_missing_where_kind_requires` |  | observational | mechanical |
| MB-11 | the declaration fits its kind contract | `construction.declaration` | `declaration_field_not_defined_by_kind` |  | observational | chose `declaration_field_not_defined_by_kind` of `declaration_field_not_defined_by_kind`, `declaration_value_misfits_contract`, `envelope_field_missing_or_unlisted` |
| MB-12 | every declaration field has a role and a disposition | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| MB-13 | construction adds no meaning and no authority | `construction.throughout` |  | pending | derivational | judgment: a property checked at construction |
| MB-14 | adding a kind leaves the machine block alone | `construction.throughout` |  | not_platform | structural | proposed: the text binds the standard |
| MB-15 | only artifacts carry a kind | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |

## PPCN_ONTOLOGY_V0 · part `2b`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| GO-1 | every kind declares one category and its provenance | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GO-2 | an element's provenance is fixed when it comes to exist | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GO-3 | every kind declares one category and its provenance | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GO-4 | relationships never change a category | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GO-5 | an artifact refers only where its category allows | `construction.composition` | `reference_outside_category_contract` |  | observational | mechanical |
| GO-6 | only normative elements govern | `construction.composition` | `governed_by_names_an_element_without_authority` |  | observational | mechanical |
| GO-7 | only normative elements govern | `construction.composition` | `governed_by_names_an_element_without_authority` |  | observational | mechanical |
| GO-8 | only normative elements govern | `construction.composition` | `governed_by_names_an_element_without_authority` |  | observational | mechanical |
| GO-9 | an element's provenance is fixed when it comes to exist | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GO-10 | authority, ownership, scope and concern stay apart | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GO-11 | a namespace names, and grants nothing | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| GO-12 | adding a kind leaves the machine block alone | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |

## PPCN_PLATFORM_PROFILE_V0 · part `6a`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| NP-1 | a profile narrows the family and never widens it | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| NP-2 | a profile narrows the family and never widens it | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| NP-3 | a profile adds no meaning and no facility | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| NP-4 | a profile narrows the family and never widens it | `construction.declaration` |  | not_platform | structural | proposed: the text binds the standard |
| NP-5 | a profile adds no meaning and no facility | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| NP-6 | a profile's own obligations are enforced | `construction.composition` | `placement_role_outside_environment` |  | observational | mechanical |
| NP-7 | a proposal never carries the policy that judges it | `construction.admission` | `proposal_carries_policy_artifact` |  | observational | mechanical |
| NP-8 | a profile decides every item its claims need | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| NP-9 | an amendment never changes what an artifact means | `construction.admission` | `identity_kept_while_canonical_form_changed` |  | observational | mechanical |
| NP-10 | a derived profile names its base and narrows it | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| NP-11 | a profile narrows the family and never widens it | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |
| NP-12 | a profile decides every item its claims need | `construction.declaration` |  | pending | structural | judgment: a property checked at construction |

## PPCN_PROJECTION_V0 · part `4b`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| PJ-1 | every selected projection has a contract | `construction.projection` | `selected_projection_has_no_contract` |  | observational | mechanical |
| PJ-2 | a derivation reads only its source | `construction.projection` |  | pending | structural | judgment: a property checked at construction |
| PJ-3 | every selected projection has a contract | `construction.composition` | `projection_contract_misnamed_or_shared` |  | observational | chose `projection_contract_misnamed_or_shared` of `projection_contract_misnamed_or_shared`, `selected_projection_has_no_contract` |
| PJ-4 | a projection claims only what its source entails | `construction.projection` |  | pending | derivational | judgment: a property checked at construction |
| PJ-5 | a derivation refuses where its source leaves a value open | `construction.projection` |  | pending | structural | claimed refusal, nothing evaluates `source_leaves_projection_open` |
| PJ-6 | a projection carries everything its contract lists | `construction.projection` |  | pending | structural | claimed refusal, nothing evaluates `projection_lacks_what_its_contract_carries` |
| PJ-7 | the source governs, and nobody edits a projection | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| PJ-8 | the source governs, and nobody edits a projection | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| PJ-9 | a projection claims only what its source entails | `construction.projection` |  | pending | derivational | judgment: a property checked at construction |
| PJ-10 | a projection names its source and gains no authority | `construction.projection` |  | pending | structural | judgment: a property checked at construction |
| PJ-11 | a projection names its source and gains no authority | `construction.projection` |  | pending | structural | judgment: a property checked at construction |
| PJ-12 | a projection claims only what its source entails | `construction.projection` |  | pending | derivational | judgment: a property checked at construction |

## PPCN_RUNTIME_V0 · part `3c`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| RT-1 | the runtime holds no domain meaning | `execution` |  | pending | structural | proposed: waits for execution |
| RT-2 | execution uses only what the snapshot holds | `execution` |  | pending | structural | proposed: waits for execution |
| RT-3 | acceptance checks the whole snapshot before anything runs | `acceptance` |  | pending | structural | claimed refusal, nothing evaluates `snapshot_fails_an_acceptance_check` |
| RT-4 | a sealed snapshot never changes | `sealing` |  | pending | structural | proposed: waits for sealing |
| RT-5 | a snapshot means the same on every agent | `execution` |  | pending | comparative | proposed: waits for execution |
| RT-6 | where the declarations are silent, the run refuses | `execution` |  | pending | structural | proposed: waits for execution |
| RT-7 | effects leave only through declared surfaces | `execution` |  | pending | structural | proposed: waits for execution |
| RT-8 | evidence is written as the decision is made | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| RT-9 | where the declarations are silent, the run refuses | `execution` |  | pending | structural | proposed: waits for execution |
| RT-10 | the runtime carries nothing between runs | `execution` |  | pending | structural | proposed: waits for execution |
| RT-11 | the runtime holds no domain meaning | `execution` |  | pending | structural | proposed: waits for execution |
| RT-12 | a snapshot means the same on every agent | `execution` |  | pending | comparative | proposed: waits for execution |
| RT-13 | the runtime never works out what governs | `execution` |  | pending | structural | proposed: waits for execution |

## PPCN_SEMANTIC_MODEL_V0 · part `1b`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| SM-1 | every change is a governed transition | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-2 | the decision comes before the change | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-3 | every supplied rule runs, before its effect | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-4 | a closure is complete before anything is judged | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-5 | rules compose by dominance, in any order | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-5a | rules compose by dominance, in any order | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-6 | evaluating a rule changes nothing | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-7 | a refusal is total, final and never a warning | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-7a | an admitted change never rests half applied | `execution` |  | pending | structural | proposed: waits for execution |
| SM-7b | the decision comes before the change | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-8 | the record classification meets the evidence floor | `construction.composition` | `classification_misses_the_evidence_floor` |  | observational | mechanical |
| SM-9 | every change is a governed transition | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-10 | only determinative content must repeat, and only it decides | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SM-11 | genesis meets its own rules and its profile | `construction.composition` |  | pending | structural | judgment: a property checked at construction |
| SM-12 | a stranger can check every record | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |

## PPCN_SNAPSHOT_V0 · part `3b`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| SN-1 | a sealed snapshot never changes | `sealing` |  | pending | structural | proposed: waits for sealing |
| SN-2 | a snapshot's identity comes from its content | `sealing` |  | pending | structural | proposed: waits for sealing |
| SN-3 | a snapshot's identity comes from its content | `sealing` |  | pending | structural | proposed: waits for sealing |
| SN-4 | execution uses only what the snapshot holds | `execution` |  | pending | structural | proposed: waits for execution |
| SN-5 | a snapshot says what it holds and what it claims | `sealing` |  | pending | derivational | proposed: waits for sealing |
| SN-6 | a snapshot says what it holds and what it claims | `sealing` |  | pending | derivational | proposed: waits for sealing |
| SN-7 | a proposal never carries the policy that judges it | `construction.admission` | `proposal_carries_policy_artifact` |  | observational | mechanical |
| SN-8 | acceptance checks the whole snapshot before anything runs | `acceptance` |  | pending | structural | claimed refusal, nothing evaluates `snapshot_fails_an_acceptance_check` |
| SN-9 | acceptance checks the whole snapshot before anything runs | `acceptance` |  | pending | structural | claimed refusal, nothing evaluates `snapshot_fails_an_acceptance_check` |
| SN-10 | execution uses only what the snapshot holds | `execution` |  | pending | structural | proposed: waits for execution |
| SN-11 | a snapshot means the same on every agent | `execution` |  | pending | comparative | proposed: waits for execution |
| SN-12 | a sealed snapshot never changes | `sealing` |  | pending | structural | proposed: waits for sealing |
| SN-13 | the first snapshot meets every snapshot rule | `acceptance` |  | pending | structural | proposed: waits for acceptance |
| SN-14 | a snapshot says what it holds and what it claims | `sealing` |  | pending | derivational | proposed: waits for sealing |

## PPCN_SUPERSESSION_V0 · part `4e`

| Requirement | Title | Checked | Refused when | Gap | Evidence | Flag |
|---|---|---|---|---|---|---|
| SU-1 | supersession never moves a reference | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SU-2 | supersession never moves a reference | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SU-3 | only the successor records a supersession | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SU-4 | only the successor records a supersession | `construction.throughout` |  | pending | structural | judgment: a property checked at construction |
| SU-5 | nothing refers to a superseded artifact | `construction.composition` | `reference_to_superseded_identity` |  | observational | mechanical |
| SU-6 | nothing refers to a superseded artifact | `construction.composition` | `reference_to_superseded_identity` |  | observational | mechanical |
| SU-7 | a superseded artifact leaves execution and stays in the record | `construction.projection` |  | pending | structural | judgment: a property checked at construction |
| SU-8 | only a recorded human decision deletes | `transformation` |  | pending | structural | proposed: waits for transformation |
| SU-9 | a supersession lists everything it invalidates | `construction.composition` |  | pending | derivational | judgment: a property checked at construction |
| SU-10 | a superseded profile leaves past claims as they were | `acceptance` |  | pending | structural | proposed: waits for acceptance |
| SU-11 | an amendment never changes what an artifact means | `construction.admission` | `identity_kept_while_canonical_form_changed` |  | observational | mechanical |
| SU-12 | only a recorded human decision deletes | `transformation` |  | pending | structural | proposed: waits for transformation |
