# PPCN_ENVIRONMENT_PROFILE_V0 — Constitution: execution environment profiles

identity: `platform::PPCN_ENVIRONMENT_PROFILE_V0`

This constitution sets what an environment profile may do. An environment decides whether, when,
where and how fast execution happens. It never decides what execution means. The same snapshot,
inputs and starting state give the same governed consequences in every conforming environment.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Execution Environment Profiles (`6b`) |
| **Obligations** | EE-1 to EE-8, every requirement of `6b` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Governed consequences never vary with the environment.** Two conforming environments give the same
consequences from the same snapshot, inputs and starting state.

**An environment constrains execution and governs nothing.** It adds no kind, category, authority or
determination point, and exempts nothing.

**An undeclared environment fact changes no consequence.** Only the system declares a governed
input.

**Where an environment leaves state or closure unknown, the answer is refuse**, whatever the cause.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `6b`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for EE-1 gives `platform::PPIV_EE_1_V0`. Read each requirement
in part `6b` of the standard, at the revision this constitution names.

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `placement_role_outside_environment` | A placement uses a role its environment profile does not allow |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_ENVIRONMENT_PROFILE_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 6b
  obligations: [EE-1, EE-2, EE-3, EE-4, EE-5, EE-6, EE-7, EE-8]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_EE_1_V0
    - platform::PPIV_EE_2_V0
    - platform::PPIV_EE_3_V0
    - platform::PPIV_EE_4_V0
    - platform::PPIV_EE_5_V0
    - platform::PPIV_EE_6_V0
    - platform::PPIV_EE_7_V0
    - platform::PPIV_EE_8_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: EE-1, title: "a snapshot means the same on every agent", checked: execution, evidence: comparative, gap: pending, reason: "waits for execution"}
    - {requirement: EE-2, title: "an environment constrains execution and governs nothing", checked: construction.declaration, refuses_when: declaration_field_not_defined_by_kind, evidence: observational, reason: "The environment profile's contract defines no field for a kind, an authority or a determination point"}
    - {requirement: EE-3, title: "an environment constrains execution and governs nothing", checked: construction.declaration, evidence: structural, gap: not_platform, reason: "the text binds the standard"}
    - {requirement: EE-4, title: "an undeclared environment fact changes no consequence", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EE-5, title: "an undeclared environment fact changes no consequence", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EE-6, title: "a snapshot means the same on every agent", checked: execution, evidence: comparative, gap: pending, reason: "waits for execution"}
    - {requirement: EE-7, title: "a closure is complete before anything is judged", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as CA-12"}
    - {requirement: EE-8, title: "an environment constrains execution and governs nothing", checked: construction.declaration, evidence: structural, gap: pending, reason: "Slice 1 runs on one node"}
  conditions:
    - condition: placement_role_outside_environment
      over: candidates
      kind: placement
      each: 'as_list(x.envelope.governance.governed_by).filter(g, g in admitted && admitted[g].envelope.kind == "environment_profile")'
      check: 'x.declaration.roles.all(r, r in admitted[it].declaration.allows_roles)'
      at: declaration.roles
      says: 'it + " does not allow " + join(x.declaration.roles.filter(r, !(r in admitted[it].declaration.allows_roles)), ", ")'
```
