# PPIV_REFERENTIAL_CLOSURE_V0 — Nothing refers to a superseded artifact

identity: `platform::PPIV_REFERENTIAL_CLOSURE_V0`

**Where one artifact supersedes another, nothing in the composition names the predecessor, except
the successor's `supersedes` field. Construction refuses the composition if anything else names it,
in the machine block or in the prose.** Construction checks this over the whole composition.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-5, SU-6 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole composition |
| **Accepted by** | The platform architect |

## Why

A retired artifact that something still names still carries weight. Retiring it is complete only
when nothing refers to it, so pointing the referrers at the successor is part of the change that
retires it. Each part of a composition can be clean while the whole is not, so the check runs over
the whole.

## How it refuses

Construction refuses the composition. The record names the predecessor and every artifact that still
names it. Construction searches the prose only to refuse. The prose still decides nothing.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `PPIV_X_V1` supersedes `PPIV_X_V0`, and the constitution lists only `V1` | Construction admits it. `V0` stays in the record |
| **Refused, machine block** | The same, with the constitution still listing `V0` | Construction refuses it. The record names `V0` and the constitution |
| **Refused, prose** | The same, with another artifact's prose still naming `V0` | Construction refuses it. The record names `V0` and that artifact |
| **Mutation** | We change construction to check executable references only | Construction now admits the prose case. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_REFERENTIAL_CLOSURE_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_REFERENTIAL_CLOSURE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-5, SU-6]
  form: refusal
  checked: construction.composition
  refuses_when: reference_to_superseded_identity
  discharge:
    observational:
      admitted: every_referrer_names_the_successor
      refused:
        - block_still_names_predecessor
        - prose_still_names_predecessor
      mutation: check_executable_references_only
      attribution: refusal_record_names_this_invariant
```
