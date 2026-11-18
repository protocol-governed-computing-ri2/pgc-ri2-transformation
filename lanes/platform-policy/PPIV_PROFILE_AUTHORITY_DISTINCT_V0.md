# PPIV_PROFILE_AUTHORITY_DISTINCT_V0 — The profile's authority is not the platform's

identity: `platform::PPIV_PROFILE_AUTHORITY_DISTINCT_V0`

**The authority of the claimed profile differs from the authority of every candidate the profile
judges. Construction refuses a profile whose authority also governs a candidate.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-4 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

A profile under the same authority as the platform it judges would be the platform judging itself.
The owner accepts the profile, and the platform authority builds the platform, so the profile stays
external (`6a` §6).

## How it refuses

Construction compares the profile's authority with each candidate's, and refuses the profile. That
is a closure failure, so no candidate is judged.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A profile under the owner, judging a placement under the platform authority | Construction admits it |
| **Refused** | A candidate placed under the owner, the profile's own authority | Construction refuses the profile |
| **Mutation** | We change construction to skip the comparison | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_PROFILE_AUTHORITY_DISTINCT_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROFILE_AUTHORITY_DISTINCT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-4]
  form: refusal
  checked: construction.composition
  refuses_when: profile_authority_governs_its_own_subjects
  discharge:
    observational:
      admitted: profile_and_candidates_under_different_authorities
      refused:
        - candidate_under_the_profile_authority
      mutation: skip_the_authority_comparison
      attribution: refusal_record_names_this_invariant
```
