# PPIV_INSPECTION_APART_FROM_INTERACTION_V0 — Inspection is its own boundary

identity: `platform::PPIV_INSPECTION_APART_FROM_INTERACTION_V0`

**Inspection is reachable without the interaction boundary, and no read operation is admitted as an
interaction there. A profile with no interaction boundary states how its read surface is reached.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-15 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

Routing reads through the interaction boundary subjects every read to a contract written for
proposals. A read surface no party can reach discharges nothing.

## How construction keeps it

The local profile selects no interaction boundary and states `reach: local_read_tool_on_same_host`.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The kind contracts | No interaction contract admits a read operation |
| **Observation** | The local profile | It states how its read surface is reached |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_INSPECTION_APART_FROM_INTERACTION_V0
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
  form: property
  checked: construction.declaration
  discharge:
    observational:
      shows: profile_without_interaction_states_reach
    structural:
      absent: read_operation_admitted_as_interaction
```
