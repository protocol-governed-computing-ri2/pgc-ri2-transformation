# PPAU_PLATFORM_V0 — Authority: the platform

identity: `platform::PPAU_PLATFORM_V0`

The platform authority decides the platform's rules and behavior: its constitutions, invariants,
contracts and vocabulary, and every platform behavior artifact. The owner constitutes it at genesis.
It governs everything on the platform side except the profiles that judge the platform, which belong
to the owner.

| | |
|---|---|
| **Kind** | `authority`, code `PPAU` |
| **Lane** | Platform policy |
| **Authority** | The owner, `platform::PPAU_OWNER_V0`, which constitutes it |
| **Proposed by** | The platform architect |
| **Accepted by** | The domain-side party: the owner, until a domain exists |

## The five answers

| Question (`2e` §3.2) | Answer |
|---|---|
| **Who** | The platform authority |
| **Constituted by** | The owner, `platform::PPAU_OWNER_V0` |
| **Subjects** | Every platform policy kind except profiles and authorities, and every platform behavior kind |
| **Decisions only it may make** | Accepting a change to platform policy, and accepting a change to platform behavior |
| **Relations** | The owner above it. Nothing beside it at genesis |

## Machine block

```yaml
envelope:
  identity: platform::PPAU_PLATFORM_V0
  version: 0
  kind: authority
  governance:
    authority: platform::PPAU_OWNER_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [domain_side_party]
declaration:
  who: platform
  constituted_by: platform::PPAU_OWNER_V0
  jurisdiction:
    subjects:
      - kind_vocabulary
      - kind_contract
      - record_field_classification
      - admissibility_table
      - projection_contract
      - platform_constitution
      - platform_invariant
      - placement
      - scheduling
      - state_and_storage
      - recovery
      - platform_capability_transform
      - platform_capability_side_effect
      - external_effects
      - interaction_binding
      - read_operation
      - platform_evidence
      - budget
      - change_and_versioning
    decisions: [accept_platform_policy_change, accept_platform_behavior_change]
  relations:
    above: [platform::PPAU_OWNER_V0]
    beside: []
```
