# PPIV_READ_SURFACE_SUFFICIENT_V0 — The system can answer what it contains, governs, determined and is

identity: `platform::PPIV_READ_SURFACE_SUFFICIENT_V0`

**Construction refuses a platform with a read surface whose read operations leave one of four
questions unanswered: what it contains, what governs what, what it determined, and what it is. One
read operation that answers what it contains takes an identity, so the surface can answer about one
named artifact.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-6, IN-11 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole proposal |
| **Accepted by** | The platform architect |

## Why

A system that cannot answer one of these questions cannot be checked against the obligations that
depend on it. A surface that can only list leaves every rule about one artifact inexpressible.

## How it refuses

Where the profile selects the inspection read surface, construction gathers every admitted read
operation, the baseline's included, and checks its `answers` and `inputs`. It refuses every read
operation in the proposal, or every candidate when the proposal holds none. The record names each
question left open.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The local genesis, with its five read operations | Construction admits them |
| **Refused** | The local genesis without `PBRO_GOVERNANCE_OF_V0` | Construction refuses the remaining read operations. The record names what governs what |
| **Refused** | The local genesis whose only contents read takes a kind and no identity | Construction refuses the read operations. The record names the named-artifact question |
| **Mutation** | We change construction to skip the check | Construction now admits both refused cases. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal records | They name `platform::PPIV_READ_SURFACE_SUFFICIENT_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_READ_SURFACE_SUFFICIENT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-6, IN-11]
  form: refusal
  checked: construction.composition
  refuses_when: read_surface_leaves_a_question_unanswered
  discharge:
    observational:
      admitted: every_question_answered
      refused:
        - question_left_open
        - no_read_about_a_named_artifact
      mutation: skip_the_check
      attribution: refusal_record_names_this_invariant
```
