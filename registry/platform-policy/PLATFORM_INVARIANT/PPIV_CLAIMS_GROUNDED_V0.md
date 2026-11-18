# PPIV_CLAIMS_GROUNDED_V0 — A claim about the system is read, never asserted

identity: `platform::PPIV_CLAIMS_GROUNDED_V0`

**A claim about what the system already provides is read from the baseline through a declared
inspection interface. Truths, beliefs and questions sit in separate registers. The interface answers
about one named artifact, not only by listing.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-16, IN-6 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A belief recorded as a truth is never verified. A question recorded as a truth is answered by
invention.

## How construction keeps it

Grounding reads the baseline's projections through the inspection domain (`5b`).

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Each phase document's declaration | Truths, beliefs and questions have separate registers |
| **Observation** | A belief that names an artifact absent from the baseline | Grounding answers that the artifact is absent, and the phase refuses the belief |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CLAIMS_GROUNDED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-16, IN-6]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: ungrounded_belief_is_refused
    structural:
      absent: belief_in_a_truth_register
```
