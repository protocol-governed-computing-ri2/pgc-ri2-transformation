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
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Governed consequences never vary with the environment.** Two conforming environments give the same
consequences from the same snapshot, inputs and starting state.

**An environment constrains execution and governs nothing.** It adds no kind, category, authority or
determination point, and exempts nothing.

**An undeclared environment fact changes no consequence.** Only the system declares a governed
input.

**Where an environment leaves state or closure unknown, the answer is refuse**, whatever the cause.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_ENVIRONMENT_ADDS_NO_GOVERNANCE_V0` | EE-2, EE-3, EE-8 | Property | An environment constrains execution and governs nothing |
| `platform::PPIV_AMBIENT_ENVIRONMENT_INERT_V0` | EE-4, EE-5 | Property | An undeclared environment fact changes no consequence |
| `platform::PPIV_PLACEMENT_WITHIN_ENVIRONMENT_V0` | NP-6 | Refusal | A placement uses only the roles its environment allows |
| `platform::PPIV_PORTABLE_V0` | SN-11, RT-5, RT-12, EE-1, EE-6 | Property | A snapshot means the same on every agent. Held by `PPCN_SNAPSHOT_V0` |
| `platform::PPIV_CLOSURE_FIRST_V0` | CA-10, CA-11, SM-4, AI-6, EE-7 | Property | A closure is complete before anything is judged. Held by `PPCN_CLOSURE_AUTHORITY_V0` |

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
    - platform::PPIV_ENVIRONMENT_ADDS_NO_GOVERNANCE_V0
    - platform::PPIV_AMBIENT_ENVIRONMENT_INERT_V0
    - platform::PPIV_PLACEMENT_WITHIN_ENVIRONMENT_V0
```
