# PPIV_READ_SURFACE_REACH_STATED_V0 — A profile says how its read surface is reached

identity: `platform::PPIV_READ_SURFACE_REACH_STATED_V0`

**Construction refuses a platform profile that selects no interaction boundary and leaves
`read_surface.reach` at `not_applicable`.** Such a profile states how a checker reaches its read
surface.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-15 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

A read surface that no checker can reach proves nothing. Leaving out the interaction boundary
decides what the platform has, and leaves open how anyone reads what remains.

## How it refuses

Construction compares the profile's `facilities` with its `read_surface.reach`. The record names
both fields.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The local profile: no interaction boundary, and `reach: local_read_tool_on_same_host` | Construction admits it |
| **Refused** | A profile with no interaction boundary and `reach: not_applicable` | Construction refuses it. The record names both fields |
| **Mutation** | We change construction to skip the comparison | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_READ_SURFACE_REACH_STATED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_READ_SURFACE_REACH_STATED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-15]
  form: refusal
  checked: construction.declaration
  refuses_when: read_surface_reach_unstated
  discharge:
    observational:
      admitted: profile_without_interaction_states_reach
      refused:
        - profile_without_interaction_leaves_reach_open
      mutation: skip_the_comparison
      attribution: refusal_record_names_this_invariant
```
