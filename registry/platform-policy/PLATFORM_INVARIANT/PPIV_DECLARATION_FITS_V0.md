# PPIV_DECLARATION_FITS_V0 — The declaration fits its kind contract

identity: `platform::PPIV_DECLARATION_FITS_V0`

**Every value in a declaration fits the definition its kind contract gives it. Construction refuses
a declaration that leaves out a required field, holds a value the contract does not allow, or
points a reference at the wrong kind.** Construction checks every value before anything that
depends on the artifact proceeds.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-11, AI-5 |
| **Form** | Refusal |
| **Proven by** | Observation and structure |
| **Checked** | At construction, after it confirms the kind |
| **Accepted by** | The platform architect |

## Why

Machine Block §16 admits a block only when its declaration satisfies its kind contract (§9). The
standard gives this condition no number of its own, so the invariant cites MB-11 and AI-5, which
§16 and §9 rest on.

`platform::PPIV_ELEMENT_OWNED_V0` makes sure the contract defines every field. This invariant makes
sure every value fits that definition. A field with an owner but a wrong value still means nothing
anyone accepted. For example, `acceptance_location: anywhere` names a field the placement contract
defines, but `anywhere` is none of the answers the contract allows. A later program would have to
guess what it means.

## How it refuses

Construction refuses the artifact. The refusal record names each field that misfits, the value as
written, and what the contract allows.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `platform::PBPL_LOCAL_UNSIGNED_V0`, whose every value fits the placement contract | Construction admits it |
| **Refused, value not allowed** | The same placement with `acceptance_location: anywhere` | Construction refuses it. The record names `acceptance_location`, `anywhere`, and the allowed answers |
| **Refused, required field missing** | The same placement without `isolation` | Construction refuses it. The record names `isolation` as required |
| **Refused, wrong kind** | An invariant whose `constitution` names a `platform_invariant` | Construction refuses it. The contract requires a `platform_constitution` |
| **Refused, list too short** | A constitution with an empty `invariants` list | Construction refuses it. The contract requires at least one |
| **Mutation** | We change construction to check field names only, never values | Construction now admits every refused case. `platform::PPIV_ELEMENT_OWNED_V0` still passes, which shows this invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_DECLARATION_FITS_V0`, and no other invariant |
| **Structural** | Construction's code | Every path from the declaration step to composition passes through the value check. No path skips it |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DECLARATION_FITS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-11, AI-5]
  form: refusal
  checked: construction.declaration
  refuses_when: declaration_value_misfits_contract
  discharge:
    observational:
      admitted: every_value_fits_contract
      refused:
        - value_outside_allowed_answers
        - required_field_missing
        - reference_to_wrong_kind
        - list_shorter_than_minimum
      mutation: check_field_names_only
      attribution: refusal_record_names_this_invariant
    structural:
      absent: path_from_declaration_to_composition_that_skips_value_check
```
