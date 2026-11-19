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
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A projection contract governs every projection.** The profile selects the projections. Each
projection contract states the source, what the projection carries and leaves out, how it is
derived, and when the derivation refuses.

**A derivation reads only its source**, and the same source always gives the same projection.

**A projection claims only what its source entails.** It may leave things out. It never adds or
changes anything, and where the source leaves a value open, the derivation refuses.

**The source governs.** Nobody edits a projection. A fresh derivation reproduces it exactly.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `4b`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for PJ-1 gives `platform::PPIV_PJ_1_V0`. Read each requirement
in part `4b` of the standard, at the revision this constitution names.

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
    - platform::PPIV_PJ_1_V0
    - platform::PPIV_PJ_2_V0
    - platform::PPIV_PJ_3_V0
    - platform::PPIV_PJ_4_V0
    - platform::PPIV_PJ_5_V0
    - platform::PPIV_PJ_6_V0
    - platform::PPIV_PJ_7_V0
    - platform::PPIV_PJ_8_V0
    - platform::PPIV_PJ_9_V0
    - platform::PPIV_PJ_10_V0
    - platform::PPIV_PJ_11_V0
    - platform::PPIV_PJ_12_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: PJ-1, title: "every selected projection has a contract", checked: construction.projection, refuses_when: selected_projection_has_no_contract, evidence: observational}
    - {requirement: PJ-2, title: "a derivation reads only its source", checked: construction.projection, evidence: structural, gap: by_construction, proof: "acceptance: a projection the profile selects is gone", reason: "Sealing derives projections in code from the leaves alone"}
    - {requirement: PJ-3, title: "every selected projection has a contract", checked: construction.composition, refuses_when: projection_contract_misnamed_or_shared, evidence: observational, reason: "chose `projection_contract_misnamed_or_shared` of `projection_contract_misnamed_or_shared`, `selected_projection_has_no_contract"}
    - {requirement: PJ-4, title: "a projection claims only what its source entails", checked: construction.projection, evidence: derivational, gap: by_construction, proof: "none needed", reason: "Same as PJ-2"}
    - {requirement: PJ-5, title: "a derivation refuses where its source leaves a value open", checked: construction.projection, evidence: structural, gap: by_construction, proof: "acceptance: a projection the profile selects is gone", reason: "Sealing refuses where the source leaves a gap. It claimed `source_leaves_projection_open`, which nothing evaluates"}
    - {requirement: PJ-6, title: "a projection carries everything its contract lists", checked: construction.projection, evidence: structural, gap: by_construction, proof: "acceptance: a projection the profile selects is gone", reason: "Acceptance checks every projection the profile selects. It claimed `projection_lacks_what_its_contract_carries`, which nothing evaluates"}
    - {requirement: PJ-7, title: "the source governs, and nobody edits a projection", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "none needed", reason: "Projections are regenerated, never compared, so the source always governs"}
    - {requirement: PJ-8, title: "the source governs, and nobody edits a projection", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Check: acceptance must derive each projection again and refuse one that was edited"}
    - {requirement: PJ-9, title: "a projection claims only what its source entails", checked: construction.projection, evidence: derivational, gap: by_construction, proof: "test to write", reason: "Same as PJ-8"}
    - {requirement: PJ-10, title: "a projection names its source and gains no authority", checked: construction.projection, evidence: structural, gap: pending, reason: "A condition is still to write. Check whether a projection's file carries its source and derivation"}
    - {requirement: PJ-11, title: "a projection names its source and gains no authority", checked: construction.projection, evidence: structural, gap: by_construction, proof: "none needed", reason: "Construction never reads a projection as an authority"}
    - {requirement: PJ-12, title: "a projection claims only what its source entails", checked: construction.projection, evidence: derivational, gap: by_construction, proof: "none needed", reason: "Each projection is derived from the same leaves by one rule"}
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
