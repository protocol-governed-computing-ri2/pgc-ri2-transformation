# PPIV_AMENDMENT_NEVER_NARROWS_V0 — An amendment never states less than it replaces

identity: `platform::PPIV_AMENDMENT_NEVER_NARROWS_V0`

**An amendment is a whole redeclaration of the artifact it replaces. Realization compares the two,
and refuses an amendment that drops anything the earlier declaration held.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-19 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A design may state less than the artifact already holds. Without the comparison, an amendment would
delete by omission.

## How construction keeps it

Realization compares the amended declaration with the baseline's, field by field.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | An amendment that omits one outcome the earlier declaration routed | Realization refuses it and names the outcome |
| **Structural** | Realization's code | No path writes an amendment before comparing it with the declaration it replaces |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AMENDMENT_NEVER_NARROWS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-19]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: narrowing_amendment_is_refused
    structural:
      absent: amendment_written_before_comparison
```
