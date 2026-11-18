# PPIV_ACCEPTANCE_VERIFIES_V0 — Acceptance checks the whole snapshot before anything runs

identity: `platform::PPIV_ACCEPTANCE_VERIFIES_V0`

**Before anything runs against a snapshot, acceptance checks four things: each part matches its
integrity value, the identity recomputed from the content matches the one the snapshot bears, the
parts present match the parts listed, and the agent conforms to the claimed profile. If any check
fails, acceptance refuses the whole snapshot.** It never accepts the parts that passed.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-8, SN-9, AI-10, RT-3 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At acceptance, before anything runs |
| **Accepted by** | The platform architect |

## Why

A snapshot that fails a check is not damaged goods to work around. Nobody can tie it to what
construction built. Running it would produce evidence of a decision that never happened.

## How it refuses

Acceptance refuses the snapshot, and nothing runs. The record names the failed check and the part.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The genesis snapshot as sealed | Acceptance admits it |
| **Refused, part changed** | The same snapshot with one byte of one part changed | Acceptance refuses it. The record names the part |
| **Refused, identity** | The same snapshot bearing another identity | Acceptance refuses it |
| **Refused, extra part** | The same snapshot with an unlisted part added | Acceptance refuses it. The record names the part |
| **Refused, missing part** | The same snapshot with a listed part removed | Acceptance refuses it. The record names the part |
| **Refused, profile** | An agent that runs several nodes, given a snapshot that claims the single-node profile | Acceptance refuses it |
| **Mutation** | We change acceptance to accept the parts that verified | Acceptance now admits the changed-part case. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_ACCEPTANCE_VERIFIES_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ACCEPTANCE_VERIFIES_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-8, SN-9, AI-10, RT-3]
  form: refusal
  checked: acceptance
  refuses_when: snapshot_fails_an_acceptance_check
  discharge:
    observational:
      admitted: snapshot_as_sealed
      refused:
        - part_changed
        - identity_differs
        - unlisted_part_added
        - listed_part_missing
        - agent_outside_claimed_profile
      mutation: accept_the_parts_that_verified
      attribution: refusal_record_names_this_invariant
```
