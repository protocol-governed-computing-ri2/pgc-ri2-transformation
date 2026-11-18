# PPIV_PROJECTION_CONTRACT_NAMED_V0 — One contract per projection, named after it

identity: `platform::PPIV_PROJECTION_CONTRACT_NAMED_V0`

**Each projection has at most one contract, and the contract's identity carries the projection's
name.** Construction refuses a contract whose name differs from its `projection`, and refuses every
contract that shares a projection with another.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-3 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

Two contracts for one projection give construction two ways to derive it. A name that differs from
the projection sends a reader to the wrong contract.

## How it refuses

Construction compares each contract's identity with its `projection`, and counts the contracts for
each projection.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The four local projection contracts | Construction admits them |
| **Refused, misnamed** | `PPPJ_KIND_LIST_V0` declaring `projection: kind_index` | Construction refuses it, and also refuses `PPPJ_KIND_INDEX_V0`, which shares the projection |
| **Mutation** | We change construction to skip the comparison and the count | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal records | They name `platform::PPIV_PROJECTION_CONTRACT_NAMED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROJECTION_CONTRACT_NAMED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-3]
  form: refusal
  checked: construction.composition
  refuses_when: projection_contract_misnamed_or_shared
  discharge:
    observational:
      admitted: one_contract_per_projection_named_after_it
      refused:
        - contract_name_differs_from_projection
        - two_contracts_for_one_projection
      mutation: skip_comparison_and_count
      attribution: refusal_record_names_this_invariant
```
