# PPIV_AUTHORITY_CONSTITUTED_V0 — Every authority comes from a declared act

identity: `platform::PPIV_AUTHORITY_CONSTITUTED_V0`

**Every authority is an admitted `authority` artifact that answers the five questions of `2e` §3.2.
Exactly one authority is constituted at genesis. Every other authority names the authority whose act
created it, and no authority creates itself.** Construction refuses an authority that breaks any of
these.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-2, CA-3 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

An authority that exists because it was needed, named or found first is one nobody constituted. Its
decisions would carry a right nobody granted.

## How it refuses

Construction refuses the authority. The record names what is missing or circular.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `platform::PPAU_OWNER_V0`, constituted at genesis, and `platform::PPAU_PLATFORM_V0`, constituted by the owner | Construction admits both |
| **Refused, self-made** | An authority whose `constituted_by` names itself | Construction refuses it |
| **Refused, two roots** | A second authority with `constituted_by: genesis` | Construction refuses both roots |
| **Mutation** | We change construction to accept any `constituted_by` | Construction now admits the refused cases. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_AUTHORITY_CONSTITUTED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AUTHORITY_CONSTITUTED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-2, CA-3]
  form: refusal
  checked: construction.composition
  refuses_when: authority_not_constituted
  discharge:
    observational:
      admitted: one_root_and_a_constituted_authority
      refused:
        - authority_constitutes_itself
        - second_genesis_root
      mutation: accept_any_constituting_act
      attribution: refusal_record_names_this_invariant
```
