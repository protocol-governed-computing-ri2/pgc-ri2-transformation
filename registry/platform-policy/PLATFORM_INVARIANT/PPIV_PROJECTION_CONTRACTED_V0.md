# PPIV_PROJECTION_CONTRACTED_V0 — Every selected projection has a contract

identity: `platform::PPIV_PROJECTION_CONTRACTED_V0`

**Every projection the profile selects has an admitted projection contract. Construction refuses a
profile that selects a projection with no contract.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-1, PJ-3 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, when it derives the projections |
| **Accepted by** | The platform architect |

## Why

Without a contract, a missing element could mean *left out on purpose* or *lost*, and nobody could
tell which. A projection with no contract can only be compared with what someone expected.

## How it refuses

Construction refuses the profile. The profile is part of the closure, so construction refuses the
whole proposal and judges no candidate. The record names the projection.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The local profile, which selects four projections, with their four contracts | Construction admits it |
| **Refused** | The same profile with `execution_plan` added to its projections, and no contract for it | Construction refuses it. The record names `execution_plan` |
| **Mutation** | We change construction to derive projections without looking up their contracts | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_PROJECTION_CONTRACTED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROJECTION_CONTRACTED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-1, PJ-3]
  form: refusal
  checked: construction.projection
  refuses_when: selected_projection_has_no_contract
  discharge:
    observational:
      admitted: every_selected_projection_has_a_contract
      refused:
        - selected_projection_without_contract
      mutation: derive_without_looking_up_contracts
      attribution: refusal_record_names_this_invariant
```
