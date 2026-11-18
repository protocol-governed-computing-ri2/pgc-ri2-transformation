# PPIV_JURISDICTION_EXCLUSIVE_V0 — Each authority has decisions of its own

identity: `platform::PPIV_JURISDICTION_EXCLUSIVE_V0`

**Each decision an authority lists in `jurisdiction.decisions` belongs to it alone. Construction
refuses two authorities that claim the same decision.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-3 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

An authority that can make only decisions another authority can also make has no jurisdiction of its
own. It is a name for part of someone else's (`2e` §3.2).

## How it refuses

Construction refuses both authorities, and names the shared decision.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The owner and the platform authority, whose decisions do not overlap | Construction admits both |
| **Refused** | The platform authority also listing `accept_profile_change` | Construction refuses both. The record names `accept_profile_change` |
| **Mutation** | We change construction to skip the overlap check | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_JURISDICTION_EXCLUSIVE_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_JURISDICTION_EXCLUSIVE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-3]
  form: refusal
  checked: construction.composition
  refuses_when: two_authorities_claim_one_decision
  discharge:
    observational:
      admitted: decisions_do_not_overlap
      refused:
        - two_authorities_share_a_decision
      mutation: skip_the_overlap_check
      attribution: refusal_record_names_this_invariant
```
