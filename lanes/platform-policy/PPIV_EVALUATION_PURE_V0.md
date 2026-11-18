# PPIV_EVALUATION_PURE_V0 — Evaluating a rule changes nothing

identity: `platform::PPIV_EVALUATION_PURE_V0`

**Evaluating a rule reads governed state and never writes it.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SEMANTIC_MODEL_V0` |
| **Requirement** | SM-6 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A rule that alters what it evaluates makes the determination impossible to repeat.

## How construction keeps it

Rules receive the state and the proposal read-only.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No rule evaluation holds a path that writes governed state |
| **Comparative** | The same rule evaluated twice over the same state and proposal | The state is unchanged, and both results match |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EVALUATION_PURE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SEMANTIC_MODEL_V0
  requirement: [SM-6]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: rule_evaluation_that_writes_state
    comparative:
      vary: number_of_evaluations
      unchanged: state_and_result
```
