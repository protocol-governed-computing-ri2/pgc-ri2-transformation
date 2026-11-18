# PPIV_NON_EFFECTING_STAYS_PURE_V0 — A transform never reaches an effect

identity: `platform::PPIV_NON_EFFECTING_STAYS_PURE_V0`

**A non-effecting capability produces no effect and never invokes an effecting capability, directly
or through others. Construction refuses a transform whose declared calls reach a side effect.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-7 |
| **Form** | Refusal |
| **Proven by** | Observation and structure |
| **Checked** | At construction, over the whole proposal |
| **Accepted by** | The platform architect |

## Why

A transform declared pure is trusted to change nothing. If it could reach a side effect through
another call, every run that took that path would change the world while the declarations said it
could not.

## How it refuses

Construction follows every call a transform declares, and refuses the transform if any path ends at
an effecting capability. The record names the path.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A transform that calls only other transforms | Construction admits it |
| **Refused** | A transform that calls a transform that calls a side effect | Construction refuses it. The record names the path |
| **Mutation** | We change construction to check direct calls only | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_NON_EFFECTING_STAYS_PURE_V0`, and no other invariant |
| **Structural** | Each transform's component | It imports no effect, so no path from its code reaches the world |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NON_EFFECTING_STAYS_PURE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-7]
  form: refusal
  checked: construction.composition
  refuses_when: transform_reaches_an_effecting_capability
  discharge:
    observational:
      admitted: transform_calls_only_transforms
      refused:
        - transform_reaches_a_side_effect_through_another
      mutation: check_direct_calls_only
      attribution: refusal_record_names_this_invariant
    structural:
      absent: effect_import_in_a_transform_component
```
