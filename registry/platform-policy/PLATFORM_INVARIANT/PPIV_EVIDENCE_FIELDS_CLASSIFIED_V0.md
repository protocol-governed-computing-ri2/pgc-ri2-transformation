# PPIV_EVIDENCE_FIELDS_CLASSIFIED_V0 — The record classification meets the evidence floor

identity: `platform::PPIV_EVIDENCE_FIELDS_CLASSIFIED_V0`

**The record field classification lists exactly the fields of the determination record this
constitution defines. Every field the definition calls determinative stays determinative.
Construction refuses a classification that leaves out a field, adds one, or calls a determinative
field observational.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-1, EV-5, EV-17, EV-18, EV-19, SM-8, EX-15 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

The standard fixes what evidence must establish: the closure, the rules, what each rule found, the
consequence, the resulting state, the snapshot, the subject, the captured inputs and the path. The
profile declares the classification. This check makes sure the profile's declaration never falls
below what the standard requires.

## How it refuses

Construction compares `platform::PPEC_V0` with the `determination_record` this constitution defines,
and refuses the classification. The record names each field that differs.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `platform::PPEC_V0`, which classifies all sixteen fields as the definition does | Construction admits it |
| **Refused, field left out** | The same classification without `captured_inputs` | Construction refuses it. The record names `captured_inputs` |
| **Refused, wrong class** | The same classification with `closure` marked observational | Construction refuses it. The record names `closure` |
| **Refused, extra field** | The same classification with a field the definition lacks | Construction refuses it |
| **Mutation** | We change construction to skip the comparison | Construction now admits the refused cases. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_EVIDENCE_FIELDS_CLASSIFIED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EVIDENCE_FIELDS_CLASSIFIED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-1, EV-5, EV-17, EV-18, EV-19, SM-8, EX-15]
  form: refusal
  checked: construction.composition
  refuses_when: classification_misses_the_evidence_floor
  discharge:
    observational:
      admitted: classification_matches_the_floor
      refused:
        - required_field_left_out
        - determinative_field_marked_observational
        - undefined_field_added
      mutation: skip_the_floor_comparison
      attribution: refusal_record_names_this_invariant
```
