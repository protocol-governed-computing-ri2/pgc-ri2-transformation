# PPIV_UNANSWERABLE_REFUSED_V0 — An unanswerable question is refused, never answered empty

identity: `platform::PPIV_UNANSWERABLE_REFUSED_V0`

**Inspection refuses a question it cannot answer, and refuses to read malformed or unreadable
material. It never falls back to another source, a partial source or a default.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-9, IN-10 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At every read |
| **Accepted by** | The platform architect |

## Why

An empty answer is what a correct answer often looks like. A read over the wrong material that
returns nothing reports success, and the caller uses it.

## How it refuses

The read tool refuses the read. The record names the operation and what it could not read.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A question about an artifact the snapshot holds | The read tool answers it |
| **Admitted** | A question whose true answer is empty, over well-formed material | The read tool answers it, with an empty answer |
| **Refused** | A question over a projection whose bytes no longer match its digest | The read tool refuses it. The record names the projection |
| **Mutation** | We change the read tool to return an empty answer when a projection fails to read | The refused case now returns empty. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_UNANSWERABLE_REFUSED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_UNANSWERABLE_REFUSED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-9, IN-10]
  form: refusal
  checked: inspection
  refuses_when: question_unanswerable_or_material_unreadable
  discharge:
    observational:
      admitted: answerable_question_over_well_formed_material
      refused:
        - projection_unreadable
      mutation: return_empty_on_read_failure
      attribution: refusal_record_names_this_invariant
```
