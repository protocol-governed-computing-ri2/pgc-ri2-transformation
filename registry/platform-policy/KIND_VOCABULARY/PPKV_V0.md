# PPKV_V0 — Kind vocabulary

identity: `platform::PPKV_V0`

This artifact lists every kind of artifact the platform admits. Construction refuses any kind not on
the list. The artifact has two parts. The **vocabulary** lists the kinds. The **registry** names the
contract for each kind.

| | |
|---|---|
| **Kind** | `kind_vocabulary`, code `PPKV` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Kind Vocabulary (`2d`) |
| **Seeded from** | Checklist item A-2 |

## What it holds

**Each kind has a full name and a code.** A machine block names its kind by the full name in the
first column below. The four-letter code starts the artifact's identity, so a reader sees the kind
at a glance. Construction may check that the name and the code agree. It never reads a kind from a
code.

**The list is closed.** Construction refuses any kind not on it. To add, remove or change a kind,
the platform architect accepts a new version of this vocabulary.

**The vocabulary accepts no aliases.** Construction refuses a block that names its kind by a code,
an old name or a near spelling. It never corrects one.

**Each kind says whether its artifacts must name what governs them.** Platform policy kinds form the
platform at genesis, so they may write `governed_by: genesis` then, and only then. Every other kind
names the artifacts that govern it.

## The vocabulary

| Kind | Code | Lane | Category | What it covers | Names what governs it |
|---|---|---|---|---|---|
| `platform_profile` | `PPNP` | Platform policy | Normative | What the platform guarantees, including its trust root and read policy | Not at genesis |
| `environment_profile` | `PPEP` | Platform policy | Normative | What the platform needs from the environment it runs in | Not at genesis |
| `kind_vocabulary` | `PPKV` | Platform policy | Definitional | Which kinds exist, and the contract for each | Not at genesis |
| `kind_contract` | `PPKC` | Platform policy | Definitional | The full rules for one kind's declarations | Not at genesis |
| `record_field_classification` | `PPEC` | Platform policy | Definitional | How the platform classifies each field of a record | Not at genesis |
| `admissibility_table` | `PPAD` | Platform policy | Normative | Which sources may supply a value in each role | Not at genesis |
| `projection_contract` | `PPPJ` | Platform policy | Contractual | What one projection carries, from what source, and how | Not at genesis |
| `authority` | `PPAU` | Platform policy | Normative | One authority: who it is, what created it, and what it alone may decide | Not at genesis |
| `platform_constitution` | `PPCN` | Platform policy | Normative | A group of platform rules from one part of the standard | Not at genesis |
| `platform_invariant` | `PPIV` | Platform policy | Normative | One platform rule, with evidence that it can refuse | Not at genesis |
| `placement` | `PBPL` | Platform behavior | Operational | Where work runs and where evidence lives | Yes |
| `scheduling` | `PBSC` | Platform behavior | Operational | When and in what order work runs | Yes |
| `state_and_storage` | `PBST` | Platform behavior | Operational | How the platform holds and stores state | Yes |
| `recovery` | `PBRC` | Platform behavior | Operational | What the platform does after a failure | Yes |
| `platform_capability_transform` | `PBCT` | Platform behavior | Operational | A platform computation that changes nothing | Yes |
| `platform_capability_side_effect` | `PBCS` | Platform behavior | Operational | A platform computation that changes state | Yes |
| `external_effects` | `PBEF` | Platform behavior | Operational | Effects that leave the platform | Yes |
| `interaction_binding` | `PBBD` | Platform behavior | Contractual | How the interaction boundary connects to a protocol | Yes |
| `read_operation` | `PBRO` | Platform behavior | Contractual | One allowed way to read state or evidence | Yes |
| `platform_evidence` | `PBEV` | Platform behavior | Operational | What evidence the platform writes, and how | Yes |
| `budget` | `PBBG` | Platform behavior | Normative | The fuel, memory and output limits on each execution | Yes |
| `change_and_versioning` | `PBUP` | Platform behavior | Operational | How the platform moves to a new version | Yes |
| `actor` | `DBAC` | Domain behavior | Participatory | Who may act, and under what identity | Yes |
| `intent` | `DBIN` | Domain behavior | Contractual | What an actor may ask for, and the input it must supply | Yes |
| `workflow` | `DBWF` | Domain behavior | Operational | The order of capability contracts, and where each outcome goes | Yes |
| `capability_contract` | `DBCC` | Domain behavior | Contractual | One capability's inputs, steps and outcomes | Yes |
| `domain_capability_transform` | `DBCT` | Domain behavior | Operational | A domain computation that changes nothing, called by a contract | Yes |
| `domain_capability_side_effect` | `DBCS` | Domain behavior | Operational | A domain effect on its own state or the outside world | Yes |
| `domain_event` | `DBEV` | Domain behavior | Definitional | A governed fact a workflow announces | Yes |
| `runtime_binding` | `DBRB` | Domain behavior | Operational | How a workflow connects to storage and runtime resources | Yes |
| `transport_ingress` | `DBTI` | Domain behavior | Contractual | How a request comes in through the interaction boundary | Yes |
| `transport_egress` | `DBTE` | Domain behavior | Contractual | How a result goes out through the interaction boundary | Yes |
| `domain_profile` | `DPNP` | Domain policy | Normative | What a domain is, what it owns, and whether it claims authority | Yes |
| `domain_constitution` | `DPCN` | Domain policy | Normative | A domain's rules, one row per rule of its ledger | Yes |
| `domain_invariant` | `DPIV` | Domain policy | Normative | One domain rule, generated from a constitution row | Yes |
| `domain_authority` | `DPAU` | Domain policy | Normative | A domain's own authority, when it claims one | Yes |

## The categories

**Each kind belongs to exactly one of six semantic categories** (`2b` §3). The category says what
the kind's artifacts are. Its contract says what they may refer to, whether they can carry
authority, and how they stand toward execution. Construction reads these contracts from the
machine block below.

| Category | What it is | May refer to | Carries authority | At run time |
|---|---|---|---|---|
| Definitional | What things are | Definitional | No | Never runs |
| Normative | What must hold, and who may decide | Definitional, normative | Yes, the only category that does | Never runs |
| Contractual | What is exposed | Definitional, normative, contractual | No | Never runs alone |
| Operational | What the platform does | Definitional, normative, contractual, operational | No | Runs |
| Participatory | Who acts | Definitional, normative | No | Takes part through an operational element |
| Evidential | What occurred | Definitional, operational, participatory, evidential | No | Produced by a run |

**Most kinds are authored: people write and accept each artifact.** Platform invariants and every
domain kind are derived. A tool generates each one, from a constitution row or from a domain's
ledger, and nobody edits it. Produced elements, such as projections and records, are not artifact
kinds. They carry their own provenance.

## The registry

**Every kind in the vocabulary has a contract**, named `platform::PPKC_<KIND>_V0` after the kind's
full name in capitals. The machine block below lists each one.

**A kind with a pending contract admits nothing.** The kind exists, but construction refuses every
artifact of that kind until someone accepts its contract. A missing contract never counts as
permission.

## Machine block

```yaml
envelope:
  identity: platform::PPKV_V0
  version: 0
  kind: kind_vocabulary
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2d
  aliases: none
  naming_convention: identity_starts_with_code
  vocabulary:
    - {kind: platform_profile, code: PPNP, lane: platform_policy, governance_assertion: genesis_may_omit, category: normative, provenance_values: [authored]}
    - {kind: environment_profile, code: PPEP, lane: platform_policy, governance_assertion: genesis_may_omit, category: normative, provenance_values: [authored]}
    - {kind: kind_vocabulary, code: PPKV, lane: platform_policy, governance_assertion: genesis_may_omit, category: definitional, provenance_values: [authored]}
    - {kind: kind_contract, code: PPKC, lane: platform_policy, governance_assertion: genesis_may_omit, category: definitional, provenance_values: [authored]}
    - {kind: record_field_classification, code: PPEC, lane: platform_policy, governance_assertion: genesis_may_omit, category: definitional, provenance_values: [authored]}
    - {kind: admissibility_table, code: PPAD, lane: platform_policy, governance_assertion: genesis_may_omit, category: normative, provenance_values: [authored]}
    - {kind: projection_contract, code: PPPJ, lane: platform_policy, governance_assertion: genesis_may_omit, category: contractual, provenance_values: [authored]}
    - {kind: authority, code: PPAU, lane: platform_policy, governance_assertion: genesis_may_omit, category: normative, provenance_values: [authored]}
    - {kind: platform_constitution, code: PPCN, lane: platform_policy, governance_assertion: genesis_may_omit, category: normative, provenance_values: [authored]}
    - {kind: platform_invariant, code: PPIV, lane: platform_policy, governance_assertion: genesis_may_omit, category: normative, provenance_values: [derived]}
    - {kind: placement, code: PBPL, lane: platform_behavior, governance_assertion: required, category: operational, provenance_values: [authored]}
    - {kind: scheduling, code: PBSC, lane: platform_behavior, governance_assertion: required, category: operational, provenance_values: [authored]}
    - {kind: state_and_storage, code: PBST, lane: platform_behavior, governance_assertion: required, category: operational, provenance_values: [authored]}
    - {kind: recovery, code: PBRC, lane: platform_behavior, governance_assertion: required, category: operational, provenance_values: [authored]}
    - {kind: platform_capability_transform, code: PBCT, lane: platform_behavior, governance_assertion: required, category: operational, provenance_values: [authored]}
    - {kind: platform_capability_side_effect, code: PBCS, lane: platform_behavior, governance_assertion: required, category: operational, provenance_values: [authored]}
    - {kind: external_effects, code: PBEF, lane: platform_behavior, governance_assertion: required, category: operational, provenance_values: [authored]}
    - {kind: interaction_binding, code: PBBD, lane: platform_behavior, governance_assertion: required, category: contractual, provenance_values: [authored]}
    - {kind: read_operation, code: PBRO, lane: platform_behavior, governance_assertion: required, category: contractual, provenance_values: [authored]}
    - {kind: platform_evidence, code: PBEV, lane: platform_behavior, governance_assertion: required, category: operational, provenance_values: [authored]}
    - {kind: budget, code: PBBG, lane: platform_behavior, governance_assertion: required, category: normative, provenance_values: [authored]}
    - {kind: change_and_versioning, code: PBUP, lane: platform_behavior, governance_assertion: required, category: operational, provenance_values: [authored]}
    - {kind: actor, code: DBAC, lane: domain_behavior, governance_assertion: required, category: participatory, provenance_values: [derived]}
    - {kind: intent, code: DBIN, lane: domain_behavior, governance_assertion: required, category: contractual, provenance_values: [derived]}
    - {kind: workflow, code: DBWF, lane: domain_behavior, governance_assertion: required, category: operational, provenance_values: [derived]}
    - {kind: capability_contract, code: DBCC, lane: domain_behavior, governance_assertion: required, category: contractual, provenance_values: [derived]}
    - {kind: domain_capability_transform, code: DBCT, lane: domain_behavior, governance_assertion: required, category: operational, provenance_values: [derived]}
    - {kind: domain_capability_side_effect, code: DBCS, lane: domain_behavior, governance_assertion: required, category: operational, provenance_values: [derived]}
    - {kind: domain_event, code: DBEV, lane: domain_behavior, governance_assertion: required, category: definitional, provenance_values: [derived]}
    - {kind: runtime_binding, code: DBRB, lane: domain_behavior, governance_assertion: required, category: operational, provenance_values: [derived]}
    - {kind: transport_ingress, code: DBTI, lane: domain_behavior, governance_assertion: required, category: contractual, provenance_values: [derived]}
    - {kind: transport_egress, code: DBTE, lane: domain_behavior, governance_assertion: required, category: contractual, provenance_values: [derived]}
    - {kind: domain_profile, code: DPNP, lane: domain_policy, governance_assertion: required, category: normative, provenance_values: [derived]}
    - {kind: domain_constitution, code: DPCN, lane: domain_policy, governance_assertion: required, category: normative, provenance_values: [derived]}
    - {kind: domain_invariant, code: DPIV, lane: domain_policy, governance_assertion: required, category: normative, provenance_values: [derived]}
    - {kind: domain_authority, code: DPAU, lane: domain_policy, governance_assertion: required, category: normative, provenance_values: [derived]}
  categories:
    - {category: definitional, may_reference: [definitional], grants_authority: no_authority, runs: not_executable}
    - {category: normative, may_reference: [definitional, normative], grants_authority: grants_authority, runs: not_executable}
    - {category: contractual, may_reference: [definitional, normative, contractual], grants_authority: no_authority, runs: not_independently_executable}
    - {category: operational, may_reference: [definitional, normative, contractual, operational], grants_authority: no_authority, runs: executable}
    - {category: participatory, may_reference: [definitional, normative], grants_authority: no_authority, runs: through_an_operational_element}
    - {category: evidential, may_reference: [definitional, operational, participatory, evidential], grants_authority: no_authority, runs: produced_by_execution}
  registry:
    - {kind: platform_profile, contract: platform::PPKC_PLATFORM_PROFILE_V0}
    - {kind: environment_profile, contract: platform::PPKC_ENVIRONMENT_PROFILE_V0}
    - {kind: kind_vocabulary, contract: platform::PPKC_KIND_VOCABULARY_V0}
    - {kind: kind_contract, contract: platform::PPKC_KIND_CONTRACT_V0}
    - {kind: record_field_classification, contract: platform::PPKC_RECORD_FIELD_CLASSIFICATION_V0}
    - {kind: admissibility_table, contract: platform::PPKC_ADMISSIBILITY_TABLE_V0}
    - {kind: projection_contract, contract: platform::PPKC_PROJECTION_CONTRACT_V0}
    - {kind: authority, contract: platform::PPKC_AUTHORITY_V0}
    - {kind: platform_constitution, contract: platform::PPKC_PLATFORM_CONSTITUTION_V0}
    - {kind: platform_invariant, contract: platform::PPKC_PLATFORM_INVARIANT_V0}
    - {kind: placement, contract: platform::PPKC_PLACEMENT_V0}
    - {kind: scheduling, contract: platform::PPKC_SCHEDULING_V0}
    - {kind: state_and_storage, contract: platform::PPKC_STATE_AND_STORAGE_V0}
    - {kind: recovery, contract: platform::PPKC_RECOVERY_V0}
    - {kind: platform_capability_transform, contract: platform::PPKC_PLATFORM_CAPABILITY_TRANSFORM_V0}
    - {kind: platform_capability_side_effect, contract: platform::PPKC_PLATFORM_CAPABILITY_SIDE_EFFECT_V0}
    - {kind: external_effects, contract: platform::PPKC_EXTERNAL_EFFECTS_V0}
    - {kind: interaction_binding, contract: platform::PPKC_INTERACTION_BINDING_V0}
    - {kind: read_operation, contract: platform::PPKC_READ_OPERATION_V0}
    - {kind: platform_evidence, contract: platform::PPKC_PLATFORM_EVIDENCE_V0}
    - {kind: budget, contract: platform::PPKC_BUDGET_V0}
    - {kind: change_and_versioning, contract: platform::PPKC_CHANGE_AND_VERSIONING_V0}
    - {kind: actor, contract: platform::PPKC_ACTOR_V0}
    - {kind: intent, contract: platform::PPKC_INTENT_V0}
    - {kind: workflow, contract: platform::PPKC_WORKFLOW_V0}
    - {kind: capability_contract, contract: platform::PPKC_CAPABILITY_CONTRACT_V0}
    - {kind: domain_capability_transform, contract: platform::PPKC_DOMAIN_CAPABILITY_TRANSFORM_V0}
    - {kind: domain_event, contract: platform::PPKC_DOMAIN_EVENT_V0}
    - {kind: runtime_binding, contract: platform::PPKC_RUNTIME_BINDING_V0}
    - {kind: transport_ingress, contract: platform::PPKC_TRANSPORT_INGRESS_V0}
    - {kind: transport_egress, contract: platform::PPKC_TRANSPORT_EGRESS_V0}
    - {kind: domain_capability_side_effect, contract: platform::PPKC_DOMAIN_CAPABILITY_SIDE_EFFECT_V0}
    - {kind: domain_profile, contract: platform::PPKC_DOMAIN_PROFILE_V0}
    - {kind: domain_constitution, contract: platform::PPKC_DOMAIN_CONSTITUTION_V0}
    - {kind: domain_invariant, contract: platform::PPKC_DOMAIN_INVARIANT_V0}
    - {kind: domain_authority, contract: platform::PPKC_DOMAIN_AUTHORITY_V0}
  pending_contract_admits: nothing
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [A-2]
```
