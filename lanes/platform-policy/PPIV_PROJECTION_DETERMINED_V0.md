# PPIV_PROJECTION_DETERMINED_V0 — A derivation refuses where its source leaves a value open

identity: `platform::PPIV_PROJECTION_DETERMINED_V0`

**Where the source does not settle what a projection must carry, the derivation refuses. It never
supplies a default, picks a reading or infers a value.** Each projection contract lists these cases
in its `refuses_when`.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-5 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, when it derives the projections |
| **Accepted by** | The platform architect |

## Why

A guessed value reaches readers as derived fact, with the authority of everything around it. `4b`
§4.2 calls this the most dangerous failure, because nothing marks the guess.

## How it refuses

Construction refuses. The record names the projection, the condition from its contract, and the
source element.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The genesis proposal, where every value has one reading | Construction derives every projection |
| **Refused** | An artifact holding a bare `yes` where its contract expects a word | The canonical form refuses it under `value_has_more_than_one_reading` |
| **Mutation** | We change the derivation to take the first reading | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_PROJECTION_DETERMINED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROJECTION_DETERMINED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-5]
  form: refusal
  checked: construction.projection
  refuses_when: source_leaves_projection_open
  discharge:
    observational:
      admitted: every_value_has_one_reading
      refused:
        - value_with_two_readings
      mutation: take_the_first_reading
      attribution: refusal_record_names_this_invariant
```
