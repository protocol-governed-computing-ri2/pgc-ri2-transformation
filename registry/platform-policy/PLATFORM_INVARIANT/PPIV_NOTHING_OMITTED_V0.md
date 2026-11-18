# PPIV_NOTHING_OMITTED_V0 — A projection carries everything its contract lists

identity: `platform::PPIV_NOTHING_OMITTED_V0`

**A projection carries everything its contract lists in `carries`. Construction refuses a projection
that lacks any of it.** Leaving out what the contract lists in `omits` is correct.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-6 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, when it derives the projections |
| **Accepted by** | The platform architect |

## Why

Every reader of a projection relies on its contract. A projection that silently drops something its
contract promises misleads every reader at once.

## How it refuses

Construction refuses and names the projection and each missing item.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A kind index that carries kind, code, lane, contract and identities | Construction admits it |
| **Refused** | The same kind index without `contract` | Construction refuses it. The record names `kind_index` and `contract` |
| **Mutation** | We change construction to skip the check | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_NOTHING_OMITTED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NOTHING_OMITTED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-6]
  form: refusal
  checked: construction.projection
  refuses_when: projection_lacks_what_its_contract_carries
  discharge:
    observational:
      admitted: projection_carries_everything_listed
      refused:
        - listed_item_missing
      mutation: skip_the_carries_check
      attribution: refusal_record_names_this_invariant
```
