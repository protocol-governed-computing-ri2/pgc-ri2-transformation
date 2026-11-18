# PPIV_PROVEN_AGAINST_REAL_STATE_V0 — A transformation is complete only when its result runs

identity: `platform::PPIV_PROVEN_AGAINST_REAL_STATE_V0`

**A transformation is complete only when its system has run against real state and its acceptance
criteria have been observed. Each criterion asserts state, never a returned status. Each refusal the
business declares is discharged by the design, and checked by what the artifacts do.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-22, TR-23 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

Admissible documents, a sufficient design and a clean realization can still produce a system that
does nothing. A declared discharge proves nothing until the refusal fires.

## How construction keeps it

Slice 1's acceptance runs the sealed genesis snapshot and reads its stores.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A business-declared refusal, sent through the realized system | The system refuses it, and the store is unchanged |
| **Structural** | Each acceptance criterion | It reads state, not a status code |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROVEN_AGAINST_REAL_STATE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-22, TR-23]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: declared_refusal_fires_against_real_state
    structural:
      absent: criterion_that_reads_only_status
```
