# PPIV_ADMISSION_BY_RULES_ALONE_V0 — Only the rule set decides whether a document proceeds

identity: `platform::PPIV_ADMISSION_BY_RULES_ALONE_V0`

**The rule set alone decides whether a phase document proceeds. A quality score never gates, and
scores no value that admission already refuses.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-8 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A score that gates is a second rule set nobody declared. A value both refused and scored counts one
defect twice.

## How construction keeps it

Slice 1 scores nothing. Any later score is declared where the governance lives.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The transformation engine's code | No score reaches the decision to proceed |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ADMISSION_BY_RULES_ALONE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-8]
  form: property
  checked: transformation
  discharge:
    structural:
      absent: score_that_gates
```
