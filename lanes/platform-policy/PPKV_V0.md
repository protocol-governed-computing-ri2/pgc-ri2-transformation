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

**The vocabulary accepts no aliases.** Construction refuses a block that names its kind by a code, an
old name or a near spelling. It never corrects one.

**Each kind says whether its artifacts must name what governs them.** Platform policy kinds form the
platform at genesis, so they may write `governed_by: genesis` then, and only then. Every other kind
names the artifacts that govern it.

## The vocabulary

| Kind | Code | Lane | What it covers | Names what governs it |
|---|---|---|---|---|
| `platform_profile` | `PPNP` | Platform policy | What the platform guarantees, including its trust root and read policy | Not at genesis |
| `environment_profile` | `PPEP` | Platform policy | What the platform needs from the environment it runs in | Not at genesis |
| `kind_vocabulary` | `PPKV` | Platform policy | Which kinds exist, and the contract for each | Not at genesis |
| `kind_contract` | `PPKC` | Platform policy | The full rules for one kind's declarations | Not at genesis |
| `record_field_classification` | `PPEC` | Platform policy | How the platform classifies each field of a record | Not at genesis |
| `admissibility_table` | `PPAD` | Platform policy | Which sources may supply a value in each role | Not at genesis |
| `projection_contract` | `PPPJ` | Platform policy | What one projection carries, from what source, and how | Not at genesis |
| `authority` | `PPAU` | Platform policy | One authority: who it is, what created it, and what it alone may decide | Not at genesis |
| `platform_constitution` | `PPCN` | Platform policy | A group of platform rules from one part of the standard | Not at genesis |
| `platform_invariant` | `PPIV` | Platform policy | One platform rule, with evidence that it can refuse | Not at genesis |
| `placement` | `PBPL` | Platform behavior | Where work runs and where evidence lives | Yes |
| `scheduling` | `PBSC` | Platform behavior | When and in what order work runs | Yes |
| `state_and_storage` | `PBST` | Platform behavior | How the platform holds and stores state | Yes |
| `recovery` | `PBRC` | Platform behavior | What the platform does after a failure | Yes |
| `platform_capability_transform` | `PBCT` | Platform behavior | A platform computation that changes nothing | Yes |
| `platform_capability_side_effect` | `PBCS` | Platform behavior | A platform computation that changes state | Yes |
| `external_effects` | `PBEF` | Platform behavior | Effects that leave the platform | Yes |
| `interaction_binding` | `PBBD` | Platform behavior | How the interaction boundary connects to a protocol | Yes |
| `read_operation` | `PBRO` | Platform behavior | One allowed way to read state or evidence | Yes |
| `platform_evidence` | `PBEV` | Platform behavior | What evidence the platform writes, and how | Yes |
| `budget` | `PBBG` | Platform behavior | The fuel, memory and output limits on each execution | Yes |
| `change_and_versioning` | `PBUP` | Platform behavior | How the platform moves to a new version | Yes |
| `actor` | `DBAC` | Domain behavior | Who may act, and under what identity | Yes |
| `intent` | `DBIN` | Domain behavior | What an actor may ask for, and the input it must supply | Yes |
| `workflow` | `DBWF` | Domain behavior | The order of capability contracts, and where each outcome goes | Yes |
| `capability_contract` | `DBCC` | Domain behavior | One capability's inputs, steps and outcomes | Yes |
| `domain_capability_transform` | `DBCT` | Domain behavior | A domain computation that changes nothing, called by a contract | Yes |
| `domain_event` | `DBEV` | Domain behavior | A governed fact a workflow announces | Yes |
| `runtime_binding` | `DBRB` | Domain behavior | How a workflow connects to storage and runtime resources | Yes |
| `transport_ingress` | `DBTI` | Domain behavior | How a request comes in through the interaction boundary | Yes |
| `transport_egress` | `DBTE` | Domain behavior | How a result goes out through the interaction boundary | Yes |

The list leaves out domain policy kinds, because their codes are not fixed yet. A later version of
this vocabulary adds them.

## The registry

| Kind | Contract |
|---|---|
| `kind_contract` | `platform::PPKC_KIND_CONTRACT_V0` |
| `kind_vocabulary` | `platform::PPKC_KIND_VOCABULARY_V0` |
| `platform_profile` | `platform::PPKC_PLATFORM_PROFILE_V0` |
| `environment_profile` | `platform::PPKC_ENVIRONMENT_PROFILE_V0` |
| `record_field_classification` | `platform::PPKC_RECORD_FIELD_CLASSIFICATION_V0` |
| `admissibility_table` | `platform::PPKC_ADMISSIBILITY_TABLE_V0` |
| `projection_contract` | `platform::PPKC_PROJECTION_CONTRACT_V0` |
| `authority` | `platform::PPKC_AUTHORITY_V0` |
| `placement` | `platform::PPKC_PLACEMENT_V0` |
| `platform_constitution` | `platform::PPKC_PLATFORM_CONSTITUTION_V0` |
| `platform_invariant` | `platform::PPKC_PLATFORM_INVARIANT_V0` |
| Every other kind | Pending |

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
    - {kind: platform_profile, code: PPNP, lane: platform_policy, governance_assertion: genesis_may_omit}
    - {kind: environment_profile, code: PPEP, lane: platform_policy, governance_assertion: genesis_may_omit}
    - {kind: kind_vocabulary, code: PPKV, lane: platform_policy, governance_assertion: genesis_may_omit}
    - {kind: kind_contract, code: PPKC, lane: platform_policy, governance_assertion: genesis_may_omit}
    - {kind: record_field_classification, code: PPEC, lane: platform_policy, governance_assertion: genesis_may_omit}
    - {kind: admissibility_table, code: PPAD, lane: platform_policy, governance_assertion: genesis_may_omit}
    - {kind: projection_contract, code: PPPJ, lane: platform_policy, governance_assertion: genesis_may_omit}
    - {kind: authority, code: PPAU, lane: platform_policy, governance_assertion: genesis_may_omit}
    - {kind: platform_constitution, code: PPCN, lane: platform_policy, governance_assertion: genesis_may_omit}
    - {kind: platform_invariant, code: PPIV, lane: platform_policy, governance_assertion: genesis_may_omit}
    - {kind: placement, code: PBPL, lane: platform_behavior, governance_assertion: required}
    - {kind: scheduling, code: PBSC, lane: platform_behavior, governance_assertion: required}
    - {kind: state_and_storage, code: PBST, lane: platform_behavior, governance_assertion: required}
    - {kind: recovery, code: PBRC, lane: platform_behavior, governance_assertion: required}
    - {kind: platform_capability_transform, code: PBCT, lane: platform_behavior, governance_assertion: required}
    - {kind: platform_capability_side_effect, code: PBCS, lane: platform_behavior, governance_assertion: required}
    - {kind: external_effects, code: PBEF, lane: platform_behavior, governance_assertion: required}
    - {kind: interaction_binding, code: PBBD, lane: platform_behavior, governance_assertion: required}
    - {kind: read_operation, code: PBRO, lane: platform_behavior, governance_assertion: required}
    - {kind: platform_evidence, code: PBEV, lane: platform_behavior, governance_assertion: required}
    - {kind: budget, code: PBBG, lane: platform_behavior, governance_assertion: required}
    - {kind: change_and_versioning, code: PBUP, lane: platform_behavior, governance_assertion: required}
    - {kind: actor, code: DBAC, lane: domain_behavior, governance_assertion: required}
    - {kind: intent, code: DBIN, lane: domain_behavior, governance_assertion: required}
    - {kind: workflow, code: DBWF, lane: domain_behavior, governance_assertion: required}
    - {kind: capability_contract, code: DBCC, lane: domain_behavior, governance_assertion: required}
    - {kind: domain_capability_transform, code: DBCT, lane: domain_behavior, governance_assertion: required}
    - {kind: domain_event, code: DBEV, lane: domain_behavior, governance_assertion: required}
    - {kind: runtime_binding, code: DBRB, lane: domain_behavior, governance_assertion: required}
    - {kind: transport_ingress, code: DBTI, lane: domain_behavior, governance_assertion: required}
    - {kind: transport_egress, code: DBTE, lane: domain_behavior, governance_assertion: required}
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
    - {kind: scheduling, contract: pending}
    - {kind: state_and_storage, contract: pending}
    - {kind: recovery, contract: pending}
    - {kind: platform_capability_transform, contract: pending}
    - {kind: platform_capability_side_effect, contract: pending}
    - {kind: external_effects, contract: pending}
    - {kind: interaction_binding, contract: pending}
    - {kind: read_operation, contract: pending}
    - {kind: platform_evidence, contract: pending}
    - {kind: budget, contract: pending}
    - {kind: change_and_versioning, contract: pending}
    - {kind: actor, contract: pending}
    - {kind: intent, contract: pending}
    - {kind: workflow, contract: pending}
    - {kind: capability_contract, contract: pending}
    - {kind: domain_capability_transform, contract: pending}
    - {kind: domain_event, contract: pending}
    - {kind: runtime_binding, contract: pending}
    - {kind: transport_ingress, contract: pending}
    - {kind: transport_egress, contract: pending}
  pending_contract_admits: nothing
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [A-2]
```
