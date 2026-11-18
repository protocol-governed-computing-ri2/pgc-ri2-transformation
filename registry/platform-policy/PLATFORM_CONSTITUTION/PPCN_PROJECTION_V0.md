# PPCN_PROJECTION_V0 — Constitution: projection

identity: `platform::PPCN_PROJECTION_V0`

This constitution sets how the platform derives projections: the indexes and forms a snapshot
carries so that machines can use governed content without interpreting it. A projection repeats
meaning that is already settled. It never adds meaning of its own.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Projection (`4b`) |
| **Obligations** | PJ-1 to PJ-12, every requirement of `4b` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A projection contract governs every projection.** The profile selects the projections. Each
projection contract states the source, what the projection carries and leaves out, how it is
derived, and when the derivation refuses.

**A derivation reads only its source**, and the same source always gives the same projection.

**A projection claims only what its source entails.** It may leave things out. It never adds or
changes anything, and where the source leaves a value open, the derivation refuses.

**The source governs.** Nobody edits a projection. A fresh derivation reproduces it exactly.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_PROJECTION_CONTRACTED_V0` | PJ-1, PJ-3 | Refusal | Every selected projection has a contract |
| `platform::PPIV_PROJECTION_DETERMINED_V0` | PJ-5 | Refusal | A derivation refuses where its source leaves a value open |
| `platform::PPIV_NOTHING_OMITTED_V0` | PJ-6 | Refusal | A projection carries everything its contract lists |
| `platform::PPIV_DERIVATION_PURE_V0` | PJ-2 | Property | A derivation reads only its source |
| `platform::PPIV_FAITHFUL_V0` | PJ-4, PJ-9, PJ-12 | Property | A projection claims only what its source entails |
| `platform::PPIV_SOURCE_GOVERNS_V0` | PJ-7, PJ-8 | Property | The source governs, and nobody edits a projection |
| `platform::PPIV_PROVENANCE_CARRIED_V0` | PJ-10, PJ-11 | Property | A projection names its source and gains no authority |
| `platform::PPIV_PROJECTION_CONTRACT_NAMED_V0` | PJ-3 | Refusal | One contract per projection, named after it |

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `selected_projection_has_no_contract` | The claimed profile selects a projection no contract defines |
| `projection_contract_misnamed_or_shared` | A projection contract's name differs from its projection |
| `projection_contract_misnamed_or_shared` | Two contracts define one projection |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_PROJECTION_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 4b
  obligations: [PJ-1, PJ-2, PJ-3, PJ-4, PJ-5, PJ-6, PJ-7, PJ-8, PJ-9, PJ-10, PJ-11, PJ-12]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_PROJECTION_CONTRACTED_V0
    - platform::PPIV_PROJECTION_DETERMINED_V0
    - platform::PPIV_NOTHING_OMITTED_V0
    - platform::PPIV_DERIVATION_PURE_V0
    - platform::PPIV_FAITHFUL_V0
    - platform::PPIV_SOURCE_GOVERNS_V0
    - platform::PPIV_PROVENANCE_CARRIED_V0
    - platform::PPIV_PROJECTION_CONTRACT_NAMED_V0
  conditions:
    - condition: selected_projection_has_no_contract
      over: closure
      kind: platform_profile
      let:
        - name: missing
          value: 'x.declaration.projections.filter(p, !(p in artifacts("projection_contract").map(c, c.declaration.projection)))'
      when: 'x.envelope.identity == profile_id'
      check: 'size(missing) == 0'
      at: declaration.projections
      says: '"no admitted projection contract for " + join(missing, ", ")'
    - condition: projection_contract_misnamed_or_shared
      over: closure
      kind: projection_contract
      check: 'identity_name(x.envelope.identity) == upper(x.declaration.projection)'
      at: block.envelope.identity
      says: 'x.envelope.identity + " names " + identity_name(x.envelope.identity) + ", but declares projection " + x.declaration.projection'
    - condition: projection_contract_misnamed_or_shared
      over: closure
      kind: projection_contract
      let:
        - name: owners
          value: 'artifacts("projection_contract").filter(c, c.declaration.projection == x.declaration.projection).map(c, c.envelope.identity)'
      check: 'size(owners) == 1'
      at: declaration.projection
      says: 'x.declaration.projection + " has " + string(size(owners)) + " contracts: " + join(sorted(owners), ", ")'
```
