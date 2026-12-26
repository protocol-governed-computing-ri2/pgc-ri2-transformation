# MODEL_RULES

The rules of the model, as data: 122 rules that every system built on the model keeps. Design `1c` explains the
model, and each rule here has one permanent name.

**A rule binds a specification or a machine.** A specification is what people write and construction
seals. Construction judges each one against the first 81 rules, and names the stages that check a rule
again in a run. The other 41 bind construction, the runtime, the inspector and the process of change. No
specification can break those, so the builder of the machine shows that they hold.

**Each rule names where RI-2 keeps it.** `requirements` lists the requirements of the standard that the rule
carries, each a row of the constitution that restates its part. A rule the standard does not state has a
row of its own name in `platform::PPCN_MODEL_RULES`. `rows` lists any further row, and `laws` lists the
coherence laws of `COHERENCE_LAWS.md` that plant its defects.

**Each row and each law belongs to one rule.** `tools/lanes/check_model_rules.py` checks that. It then says
which rules hold, by which condition or which test and at which stage, and which still wait.

| Entry | What it holds |
|---|---|
| `rule` | The permanent name |
| `binds` | `specification` or `machine` |
| `group` | The subject it belongs to |
| `says` | The requirement |
| `checked_at` | For a specification: each stage at which the model checks the rule |
| `shown_by` | For a machine: how its builder shows the rule. `refusal`: it refuses a planted violation. `structure`: it has no way to do otherwise. `comparison`: two runs, orders or machines agree. `rebuild`: somebody else works the result out again. `proof`: a checked argument over a model |

`own` holds what RI-2 adds as its own convention, and another implementation may choose differently.
`standard_only` holds the requirements that bind the standard's documents, which no system can break.

## Machine block

```yaml
model_rules:
  - {rule: closed_vocabulary, binds: specification, group: "shape", checked_at: [construction], requirements: [MB-4, MB-5, MB-8, MB-9, MB-10, MB-11, MB-12, MB-15, KV-1, KV-2, KV-3, KV-4, KV-7, KV-10, DP-9], says: "Every declaration uses a kind the vocabulary lists, and only the fields that kind defines"}
  - {rule: declared_identity, binds: specification, group: "shape", checked_at: [construction], requirements: [GO-11, MB-1, MB-2, MB-6, MB-7, KV-5, GC-12, ID-1, ID-2, ID-4, ID-6, ID-7, ID-8, ID-9, ID-12], says: "Each declaration states its own identity and kind, and no two share an identity. File names, folder paths and order decide nothing"}
  - {rule: typed_value, binds: specification, group: "shape", checked_at: [construction], laws: [S2, S8, I1], says: "Every field holds a value of its declared type. A reference names the type it refers to"}
  - {rule: typed_relation, binds: specification, group: "shape", checked_at: [construction], requirements: [EX-20], laws: [S3, A1, U2], says: "Every relation reaches its declared target kind, in its declared count, in both directions"}
  - {rule: resolved_reference, binds: specification, group: "shape", checked_at: [construction], requirements: [ID-10, ID-11, ID-13, ID-14, ID-16, NP-9], says: "Every reference resolves to one declaration in the release, its baseline or its pinned composition"}
  - {rule: whole_aggregate, binds: specification, group: "shape", checked_at: [construction], laws: [E1], says: "Every aggregate holds exactly its declared members"}
  - {rule: admitted_category, binds: specification, group: "shape", checked_at: [construction], requirements: [GO-1, GO-3, GO-4, GO-5], says: "Every track holds only the categories it admits, and every relation obeys its category"}
  - {rule: one_meaning, binds: specification, group: "shape", checked_at: [construction], laws: [M6], says: "A term has one meaning within its subdomain"}
  - {rule: one_source, binds: specification, group: "governance", checked_at: [construction], requirements: [EN-1, EN-2, EN-3, EN-4, TR-24], says: "Each requirement has one accountable source and a complete set of checks, or a declared gap"}
  - {rule: proof_premises_hold, binds: specification, group: "governance", checked_at: [construction], says: "Every premise of a proof the release relies on holds in that release"}
  - {rule: checks_can_refuse, binds: specification, group: "governance", checked_at: [construction], requirements: [EN-5, TR-3a], says: "Each check is shown to refuse a planted violation"}
  - {rule: profile_decides, binds: specification, group: "governance", checked_at: [construction], requirements: [NP-5, NP-6, NP-8, NP-12], says: "A profile decides every item its claims need, and claims only what the platform can enforce"}
  - {rule: declared_authority, binds: specification, group: "governance", checked_at: [construction], requirements: [AI-2, GS-1, GS-3, GS-4, CA-1, CA-2, CA-3, CA-4, CA-6, CA-7, CA-8, CA-9, DP-3, DP-4], says: "Every authority and every governing relation comes from a declared act, over a stated set of subjects"}
  - {rule: both_ends_agree, binds: specification, group: "governance", checked_at: [construction], requirements: [GS-2], says: "A governed declaration names the rules it answers to, and those rules cover it"}
  - {rule: only_rules_govern, binds: specification, group: "governance", checked_at: [construction], requirements: [GS-9, GO-6, GO-7, GO-8, GO-10, CP-11, EV-13, EV-14], says: "Authority comes from normative declarations alone. A name, a contract, a component or a piece of evidence confers none"}
  - {rule: child_narrows_parent, binds: specification, group: "governance", checked_at: [construction], requirements: [NP-1, NP-2, NP-3, NP-4, NP-10, NP-11, EE-3, DP-1, DP-2], rows: [platform_left_unchanged], laws: [P6], says: "A child keeps every constraint of its parent and leaves the parent's declarations unchanged"}
  - {rule: behavior_within_policy, binds: specification, group: "governance", checked_at: [construction], laws: [K12], says: "A unit specifies every capability its constitution requires, and none that its constitution leaves out"}
  - {rule: authority_on_its_road, binds: specification, group: "governance", checked_at: [construction], requirements: [CA-5, DP-10], laws: [G2], says: "Each authority decides only within its jurisdiction. It delegates only what it holds, and stays answerable for it"}
  - {rule: no_invention, binds: specification, group: "governance", checked_at: [construction], requirements: [TR-9], says: "The checker reports every missing or ambiguous decision and supplies no default"}
  - {rule: whole_seal, binds: specification, group: "governance", checked_at: [acceptance], requirements: [AI-9, SN-2, SN-3, SN-5, SN-6, SN-14, GC-13, ID-15], says: "A release identifies every part it seals, and anyone can recompute its identity from those parts"}
  - {rule: complete_release, binds: specification, group: "governance", checked_at: [construction, acceptance], says: "A release runs only when it has all its parts and holds everything a run needs"}
  - {rule: one_workflow_per_capability, binds: specification, group: "ownership", checked_at: [construction], laws: [K13], says: "Each business capability a domain specifies belongs to one atomic workflow"}
  - {rule: one_subdomain, binds: specification, group: "ownership", checked_at: [construction], laws: [M1], says: "Each record type, link type and atomic workflow belongs to one subdomain of its own domain"}
  - {rule: one_owner_per_transition, binds: specification, group: "ownership", checked_at: [construction], laws: [K11], says: "Each transition belongs to one atomic workflow, in the state atom's own subdomain"}
  - {rule: changes_stay_home, binds: specification, group: "ownership", checked_at: [construction, step], requirements: [EX-9], laws: [M2, M3], says: "A workflow changes only its own subdomain's records, and a link type joins only its own subdomain's record types"}
  - {rule: stable_identity, binds: specification, group: "state", checked_at: [construction, step], requirements: [EX-19], laws: [S1], says: "Each record keeps one identity, and no later change alters it"}
  - {rule: live_lifecycle, binds: specification, group: "state", checked_at: [construction], requirements: [EX-21], laws: [S4], says: "A record can reach every declared state, and can leave every state that is not final"}
  - {rule: declared_transition, binds: specification, group: "state", checked_at: [construction, step], requirements: [SM-1, EX-8], laws: [K2], says: "Every change of state is a declared transition"}
  - {rule: state_operations_only, binds: specification, group: "state", checked_at: [construction, step], says: "Only the platform's state operations change records"}
  - {rule: erasable_fields, binds: specification, group: "state", checked_at: [construction], laws: [P1], says: "A workflow erases only fields its record type lets it erase, and no record needs an erased field"}
  - {rule: invariants_hold, binds: specification, group: "state", checked_at: [construction, commit], laws: [S11], says: "Every uniqueness rule and every subdomain condition over records holds after each commit"}
  - {rule: resolved_step, binds: specification, group: "behavior", checked_at: [construction], laws: [K5], says: "Each step resolves to one operation, in a call form the profile admits"}
  - {rule: closed_contract, binds: specification, group: "behavior", checked_at: [construction, step], requirements: [EX-12, CP-1, CP-2, CP-3, CP-6], says: "A contract lists all its inputs, outputs and outcomes, and a result outside that list is refused"}
  - {rule: declared_effects, binds: specification, group: "behavior", checked_at: [construction, step], requirements: [AI-13, EX-10, RT-7, CP-7, CP-8], says: "Every effect passes through a declared side effect, and a transform causes none"}
  - {rule: captured_input, binds: specification, group: "behavior", checked_at: [construction, step], requirements: [EX-17, CP-12, EV-18], says: "The platform records a value that could differ on a second run before anything uses it, and such a value never picks a route by itself"}
  - {rule: check_has_rules, binds: specification, group: "behavior", checked_at: [construction], laws: [K9], says: "At least one condition of the constitution is scoped to each check step"}
  - {rule: inputs_serve_decision, binds: specification, group: "behavior", checked_at: [construction], laws: [K1, K4], says: "A workflow takes only the inputs its decision uses, and an optional input states its value when empty"}
  - {rule: named_key, binds: specification, group: "behavior", checked_at: [construction], laws: [K10], says: "A workflow that changes an existing record names that record in its key"}
  - {rule: declared_reads, binds: specification, group: "behavior", checked_at: [construction, step], laws: [M5], says: "A workflow reads only the state atoms it declares"}
  - {rule: fresh_copy, binds: specification, group: "behavior", checked_at: [construction, step], says: "A decision uses a local copy of another domain's facts only within the copy's stated limit"}
  - {rule: routed_outcome, binds: specification, group: "behavior", checked_at: [construction], requirements: [EX-6, CP-13, GC-15], laws: [K3, K8, S12], says: "Every outcome reaches the caller through a declared result. A step leads to it, or the platform gives it, and no step leads back to an earlier one"}
  - {rule: one_transaction, binds: specification, group: "behavior", checked_at: [construction, commit], requirements: [SM-7a], laws: [K6], says: "A run's changes, outcome and event commit together, inside one subdomain, as if runs took turns"}
  - {rule: retry_once, binds: specification, group: "behavior", checked_at: [start, recovery], says: "A repeated request finds the first committed outcome and changes nothing more. After the time the request names, the platform refuses it"}
  - {rule: safe_outside_effect, binds: specification, group: "behavior", checked_at: [step, recovery], laws: [X1], says: "After a change to an outside system may have happened, the platform reconciles it, retries it safely or ends in an uncertain outcome"}
  - {rule: outside_change_accounted, binds: specification, group: "behavior", checked_at: [construction, recovery, review], laws: [X2], says: "Every outside change a request caused reaches a committed outcome that names it, or stays an open item that the domain owner's office answers for. A workflow whose decision can change between attempts declares an outcome for a change that no longer fits"}
  - {rule: declared_interaction, binds: specification, group: "interaction", checked_at: [construction, step], requirements: [DP-8], says: "All communication between subdomains and between members uses a declared interaction. One member reaches another only by a service request, a reply or a published event"}
  - {rule: one_operation_name, binds: specification, group: "interaction", checked_at: [construction], requirements: [IB-2, IB-5, IB-11, IB-12], laws: [T4], says: "Each operation a caller can name resolves to one ingress, before any request arrives"}
  - {rule: path_has_grant, binds: specification, group: "interaction", checked_at: [construction], laws: [T3, U1], says: "Each start path pairs with one grant of the same name, source and conditions"}
  - {rule: path_fills_inputs, binds: specification, group: "interaction", checked_at: [construction], requirements: [IB-6], laws: [T1, T2, C1], says: "Each path fills every required input from what its trigger carries"}
  - {rule: event_after_commit, binds: specification, group: "interaction", checked_at: [commit], says: "Only a committed run announces its event"}
  - {rule: lasting_event_fields, binds: specification, group: "interaction", checked_at: [construction], laws: [V1, V2, V3, V4], says: "An event carries only declared fields of records its run changed, names its subject among them, and carries no erasable field"}
  - {rule: coherent_wait, binds: specification, group: "interaction", checked_at: [construction], laws: [W1, D1], says: "A join or a deadline waits in a state the record can reach and leave, for a declared time"}
  - {rule: no_lost_arrival, binds: specification, group: "interaction", checked_at: [construction], laws: [W2], says: "For each state in which a trigger can find its record, final states included, its path takes it, a later path starts the workflow, a workflow keeps the fact, or the design says why the fact no longer matters. A reply counts only for the latest request"}
  - {rule: circles_pause, binds: specification, group: "interaction", checked_at: [construction], laws: [W3], says: "Every circle of automatic starts passes through a deadline or a person"}
  - {rule: guard_rechecked, binds: specification, group: "interaction", checked_at: [commit], requirements: [SM-7b], says: "A guard still holds when the run commits"}
  - {rule: interaction_decides_nothing, binds: specification, group: "interaction", checked_at: [construction], says: "Guards and grants only test. Every choice of a change sits in an atomic workflow"}
  - {rule: start_needs_grant, binds: specification, group: "authority to start", checked_at: [construction, start], requirements: [EX-11], laws: [G1], says: "A run starts only through a matching grant, whether a person or a trigger starts it"}
  - {rule: grant_within_policy, binds: specification, group: "authority to start", checked_at: [construction], laws: [U3], says: "Each grant stays within its domain's policy, and its condition is one the constitution states"}
  - {rule: identification_within_boundary, binds: specification, group: "authority to start", checked_at: [construction], laws: [G4], says: "Each identification a domain chooses is one its platform's boundary supports"}
  - {rule: owner_checked, binds: specification, group: "authority to start", checked_at: [construction, start, step], requirements: [IB-16], laws: [G3, S13], says: "A workflow that acts on an owned record checks that the caller owns it, represents its owner or holds a role that allows it"}
  - {rule: known_well_enough, binds: specification, group: "authority to start", checked_at: [construction, start], laws: [G5, G6], says: "The platform has proved every fact about a caller that the grant needs"}
  - {rule: roles_kept_apart, binds: specification, group: "authority to start", checked_at: [role_assignment, start], laws: [G9], says: "No principal holds two roles the constitution separates"}
  - {rule: acts_kept_apart, binds: specification, group: "authority to start", checked_at: [construction, start, step], laws: [G7, G8], says: "The constitution says whether a role holder may act on a record about themselves or a person they represent, and which steps on one record need two principals. The platform refuses what it rules out"}
  - {rule: consent_checked, binds: specification, group: "authority to start", checked_at: [construction, start, step, commit], says: "A use that the constitution ties to consent goes ahead only while the person's consent holds, or under an exception the constitution names. A missing, withdrawn or outdated consent stops it"}
  - {rule: realization_meets_contract, binds: specification, group: "realization", checked_at: [construction, step], requirements: [CP-9], laws: [K7], says: "Each realization meets its contract, and the authorization, effect, recovery and evidence duties that apply"}
  - {rule: one_effective_realization, binds: specification, group: "realization", checked_at: [construction, step], says: "Each required call has one effective realization"}
  - {rule: stated_fitness, binds: specification, group: "realization", checked_at: [construction, review], laws: [B1], says: "Each realization binding states its cost and its basis of fitness for every duty, and the basis shows what the binding claims"}
  - {rule: same_duties_after_replacement, binds: specification, group: "realization", checked_at: [construction], requirements: [CP-10], says: "A replacement component meets every duty of the one it replaces"}
  - {rule: named_trust, binds: specification, group: "realization", checked_at: [construction], requirements: [EV-10], says: "Each declaration that relies on something unproved names it, and names who decided to trust it"}
  - {rule: every_decision_recorded, binds: specification, group: "evidence and privacy", checked_at: [construction, every_later_stage], requirements: [SM-8, AI-14, EN-12, EX-15, RT-8, EV-1, EV-2, EV-3, EV-19], says: "Every determination, run, refused start, governed read, role change and act of the operator leaves a record"}
  - {rule: listed_evidence_fields, binds: specification, group: "evidence and privacy", checked_at: [construction, step], requirements: [EV-5, IB-14], says: "An evidence record holds only the fields the evidence content rule lists"}
  - {rule: disclosed_by_rule, binds: specification, group: "evidence and privacy", checked_at: [construction, step], laws: [S10, P2, P3, P4, P5], says: "A protected value, and anything worked out from it, reaches a party only through a disclosure the constitution permits"}
  - {rule: claim_can_be_settled, binds: specification, group: "evidence and privacy", checked_at: [construction, review], says: "What a verifier may see tells apart the cases its claim needs, and missing proof has a declared consequence"}
  - {rule: protected_input_hidden, binds: specification, group: "evidence and privacy", checked_at: [construction, review], says: "Changing only a protected input changes nothing a verifier sees, apart from permitted disclosures"}
  - {rule: pinned_members, binds: specification, group: "federation", checked_at: [construction], laws: [F1, F2, F5], says: "Each manifest pins one sealed release per member, and builds on the manifest version before it"}
  - {rule: accepted_membership, binds: specification, group: "federation", checked_at: [construction], laws: [F6], says: "Each member's profile accepts the federation"}
  - {rule: compatible_change, binds: specification, group: "federation", checked_at: [construction], laws: [S14], says: "A change keeps everything its dependents use, moves them in the same release, or takes a new name"}
  - {rule: governed_exit, binds: specification, group: "federation", checked_at: [construction], says: "A member leaves only when the manifest answers for each authority, record, duty, proof and identifier it held"}
  - {rule: permitted_crossing, binds: specification, group: "federation", checked_at: [construction, start], requirements: [DP-7], laws: [F3, F4, F7, F8], says: "Each crossing has a published contract or event, the manifest's permission and the receiver's grant"}
  - {rule: duties_hold_together, binds: specification, group: "federation", checked_at: [construction], laws: [F10], says: "A member's rules and the duties of every federation it accepts can all hold at once"}
  - {rule: duty_discharged, binds: specification, group: "federation", checked_at: [review], laws: [F9], says: "Each bound member reports the outcome it owes in time, or the duty stays open with a named party who answers for it"}
  - {rule: every_rule_runs, binds: machine, group: "judging", shown_by: [comparison, refusal], requirements: [SM-2, SM-3, AI-4, AI-5, CA-10, CA-11, EN-6, EN-7, GC-3, GC-5, GC-11, TR-3, TR-8], says: "The machine first settles which rules apply, then runs every one of them, before the effect they govern"}
  - {rule: refusal_dominates, binds: machine, group: "judging", shown_by: [comparison], requirements: [SM-5, SM-5a, AI-7, GS-8], says: "Every applicable rule must hold, in any order, and one refusal decides"}
  - {rule: refusal_is_total, binds: machine, group: "judging", shown_by: [refusal], requirements: [SM-7, AI-8, EN-10, EN-11, GC-6], says: "A refused subject leaves nothing half done, and nothing can set a refusal aside"}
  - {rule: refusal_explains_itself, binds: machine, group: "judging", shown_by: [refusal], requirements: [CA-12, EN-8, EN-9, EN-14, EX-16, TR-4], says: "A refusal names what was refused, the rule, the place and the authority. It stays distinct from a business outcome and from a rule set nobody could establish"}
  - {rule: silence_refuses, binds: machine, group: "judging", shown_by: [refusal], requirements: [SM-4, AI-6, EX-5, EX-14, EX-18, RT-6, RT-9, CP-4, IB-13, EE-7], says: "Where the declarations give no answer, the machine refuses. It never guesses, defaults or continues"}
  - {rule: checking_changes_nothing, binds: machine, group: "judging", shown_by: [structure], requirements: [SM-6], says: "Evaluating a rule changes no governed state"}
  - {rule: same_inputs_same_result, binds: machine, group: "judging", shown_by: [comparison], requirements: [SM-10, SN-11, RT-5, RT-12, EV-6, GC-9, GC-10, TR-13, EE-1, EE-6], says: "The same declarations, state and request give the same result, on any conforming machine"}
  - {rule: construction_only_judges, binds: machine, group: "constructing and sealing", shown_by: [structure], requirements: [AI-3, GC-1, GC-2, GC-7, GC-8], says: "Construction decides without running anything. It adds no meaning and repairs nothing"}
  - {rule: nothing_by_discovery, binds: machine, group: "constructing and sealing", shown_by: [structure, refusal], requirements: [AI-12, GC-4], says: "Construction reads only what the proposal lists and the rules it pins"}
  - {rule: policy_from_outside, binds: machine, group: "constructing and sealing", shown_by: [refusal], requirements: [SN-7, NP-7], says: "No proposal carries the policy that judges it"}
  - {rule: traceable_origin, binds: machine, group: "constructing and sealing", shown_by: [rebuild], requirements: [GO-2, GO-9, MB-13, EV-12], says: "Every derived or produced element names what it came from, and keeps that origin"}
  - {rule: sealed_never_changes, binds: machine, group: "constructing and sealing", shown_by: [structure], requirements: [SN-1, SN-12, RT-4], says: "Nothing modifies a sealed release. A change makes a successor"}
  - {rule: genesis_exempts_nothing, binds: machine, group: "constructing and sealing", shown_by: [refusal], requirements: [SM-11, SN-13, TR-15a, DP-11], says: "A platform's first release meets every rule a later one meets"}
  - {rule: accepted_before_use, binds: machine, group: "running", shown_by: [refusal], requirements: [AI-10, SN-8, SN-9, RT-3], says: "The runtime accepts a release whole, or refuses it whole, before it runs anything"}
  - {rule: runs_only_the_seal, binds: machine, group: "running", shown_by: [structure], requirements: [AI-1, AI-11, EX-1, EX-2, EX-3, EX-4, EX-7, SN-4, SN-10, RT-2, CP-5], says: "Every step, route and input comes from the accepted release and the run's declared inputs"}
  - {rule: runtime_holds_no_meaning, binds: machine, group: "running", shown_by: [structure], requirements: [RT-1, RT-11, RT-13], says: "The runtime holds no business meaning, offers no way to add any, and never works out which rules govern"}
  - {rule: nothing_carried_over, binds: machine, group: "running", shown_by: [structure], requirements: [RT-10], says: "The runtime carries no hidden state from one run to the next"}
  - {rule: environment_decides_nothing, binds: machine, group: "running", shown_by: [comparison], requirements: [EE-2, EE-4, EE-5, EE-8], says: "A fact about the environment changes a result only when a declaration makes it an input"}
  - {rule: arrival_changes_nothing, binds: machine, group: "running", shown_by: [comparison], requirements: [EX-13], says: "How a request arrived never changes what the run does"}
  - {rule: stop_only_narrows, binds: machine, group: "running", shown_by: [structure], says: "An operator can stop a workflow or a component at once. A stop starts, widens and replaces nothing, and it leaves a record"}
  - {rule: edge_holds_no_meaning, binds: machine, group: "running", shown_by: [structure], requirements: [IB-1, IB-3, IB-4, IB-7, IB-8, IB-9, IB-10], says: "The boundary translates protocols. It decides no business question, and no contract depends on a protocol"}
  - {rule: delivery_settles, binds: machine, group: "running", shown_by: [comparison, proof], says: "Each event reaches every start path that takes it and takes effect there once. A delivery that keeps failing is parked, with a named party who answers for it"}
  - {rule: order_per_record, binds: machine, group: "running", shown_by: [comparison, proof], says: "Events about one record reach each receiver in commit order"}
  - {rule: acknowledged_is_durable, binds: machine, group: "running", shown_by: [comparison], says: "The runtime tells a caller only what a restart cannot take back"}
  - {rule: evidence_decides_nothing, binds: machine, group: "evidence and inspection", shown_by: [structure], requirements: [AI-15, EN-13, EV-4, EV-7], says: "No determination reads evidence. A verifier reads it afterwards"}
  - {rule: record_can_be_rechecked, binds: machine, group: "evidence and inspection", shown_by: [rebuild], requirements: [SM-12, AI-16, EV-15, EV-16, EV-17], says: "A stranger can check a record without trusting the machine that wrote it"}
  - {rule: attestation_names_its_claim, binds: machine, group: "evidence and inspection", shown_by: [refusal], requirements: [EV-8, EV-9, EV-11, GC-14], says: "An attestation says who vouches, for what and for which property. It proves nothing and admits nothing"}
  - {rule: inspection_changes_nothing, binds: machine, group: "evidence and inspection", shown_by: [structure], requirements: [IN-1, IN-2], says: "Answering a question changes nothing and runs nothing"}
  - {rule: inspection_reads_the_seal, binds: machine, group: "evidence and inspection", shown_by: [structure], requirements: [IN-7, IN-14, IN-15], says: "Inspection reads sealed releases and their derived parts, through a boundary of its own"}
  - {rule: declared_questions_only, binds: machine, group: "evidence and inspection", shown_by: [refusal], requirements: [IN-3, IN-4, IN-5, IN-13], says: "Every question a reader may ask is a declared read operation"}
  - {rule: whole_answer_or_refusal, binds: machine, group: "evidence and inspection", shown_by: [refusal], requirements: [IN-6, IN-8, IN-9, IN-10, IN-11], says: "A read gives the whole answer or refuses. It never answers empty in place of a refusal"}
  - {rule: derived_follows_source, binds: machine, group: "evidence and inspection", shown_by: [rebuild], requirements: [PJ-1, PJ-2, PJ-3, PJ-4, PJ-5, PJ-6, PJ-7, PJ-8, PJ-9, PJ-10, PJ-11, PJ-12], says: "A derived part, such as an index or a reading view, is worked out from its source alone. It claims no more than its source, and nobody edits it"}
  - {rule: governed_change, binds: machine, group: "changing", shown_by: [refusal], requirements: [SM-9, AI-17, GS-5, GS-6, GS-7, KV-6, TR-1, TR-15, IB-15, DP-5, DP-6], says: "Every change to a declaration, rules included, goes through one governed process, against a fixed baseline"}
  - {rule: standing_is_declared, binds: machine, group: "changing", shown_by: [refusal], requirements: [SM-13, AI-18, CA-13, IN-12, IN-16], says: "Every proposal and every read names its principal, and a declared rule gives that principal standing"}
  - {rule: decisions_are_data, binds: machine, group: "changing", shown_by: [refusal], requirements: [TR-2, TR-5, TR-5a, TR-6, TR-16, TR-25], says: "Each decision sits in a declared field that a machine can address. Facts, beliefs and open questions stay apart"}
  - {rule: person_accepts, binds: machine, group: "changing", shown_by: [structure], requirements: [TR-12], says: "A person accepts at each declared gate. Passing the checks never counts as acceptance"}
  - {rule: generated_from_design, binds: machine, group: "changing", shown_by: [rebuild], requirements: [TR-14, TR-17, TR-18], says: "Each generated artifact follows from the accepted design alone, and nobody edits it"}
  - {rule: change_is_complete, binds: machine, group: "changing", shown_by: [comparison, refusal], requirements: [TR-7, TR-10, TR-11, TR-19, TR-20, TR-21, TR-22, TR-23], says: "A change drops nothing, invents nothing, covers everything asked, and is complete only when its result runs"}
  - {rule: meaning_decides_change, binds: machine, group: "changing", shown_by: [comparison], requirements: [MB-3, KV-8, ID-3, ID-5, SU-11], says: "Canonical forms decide whether meaning changed, and a change of meaning arrives in a new release"}
  - {rule: declared_succession, binds: machine, group: "changing", shown_by: [refusal], requirements: [SU-1, SU-2, SU-3, SU-4, SU-5, SU-6, SU-9, SU-13], says: "A successor names what it replaces and what that invalidates, and nothing else refers to the replaced one"}
  - {rule: history_stays, binds: machine, group: "changing", shown_by: [structure], requirements: [SU-7, SU-8, SU-10, SU-12], says: "A replaced declaration stays readable, past claims stand, and only a recorded human decision deletes"}
own:
  rows: [name_mirrors_its_reference]
  laws: [N1, O1]
standard_only: [GO-12, MB-14, KV-9]
```
