# PPIV_INVARIANT_FORM_KEPT_V0 — Each invariant's evidence fits its form

identity: `platform::PPIV_INVARIANT_FORM_KEPT_V0`

**Construction refuses an invariant whose evidence breaks its form.** A refusal names the condition
it refuses and holds the full observational case. A property names no condition and holds
structural, comparative or derivational evidence.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-5 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

A refusal without its admitted, refused, mutation and attribution cases cannot show that it refuses.
A property proven only by watching a run shows only that one run went well.

## How it refuses

Construction reads `form`, `refuses_when` and `discharge` together, and refuses the invariant where
they disagree. The record names the part that breaks the form.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A refusal with `refuses_when` and all four observational cases | Construction admits it |
| **Refused** | A refusal whose observation holds only `shows` | Construction refuses it. The record names the missing cases |
| **Refused** | A property whose only evidence is an observation | Construction refuses it |
| **Mutation** | We change construction to read `form` alone | Construction now admits both refused cases. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_INVARIANT_FORM_KEPT_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_INVARIANT_FORM_KEPT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-5]
  form: refusal
  checked: construction.declaration
  refuses_when: invariant_form_and_evidence_disagree
  discharge:
    observational:
      admitted: refusal_with_full_observational_case
      refused:
        - refusal_with_property_evidence
        - property_with_observation_only
      mutation: read_form_alone
      attribution: refusal_record_names_this_invariant
```
