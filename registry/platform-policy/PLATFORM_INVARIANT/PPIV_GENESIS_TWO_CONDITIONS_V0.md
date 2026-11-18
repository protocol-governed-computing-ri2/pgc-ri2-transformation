# PPIV_GENESIS_TWO_CONDITIONS_V0 — Genesis meets its own rules and its profile

identity: `platform::PPIV_GENESIS_TWO_CONDITIONS_V0`

**Genesis is admitted only when the proposed baseline meets the governance it declares, and also
meets the profile it claims. Genesis is exempt from nothing.** Only the first transformation of a
system claims genesis. It declares its grounding registers empty rather than omitting them.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SEMANTIC_MODEL_V0` |
| **Requirement** | SM-11, TR-15a |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

A baseline that declares no rules satisfies itself trivially. The claimed profile is the one
constraint at genesis that the proposal did not write, so it stops self-approval.

## How construction keeps it

Construction judges the genesis closure by its own invariants. The coverage check makes every
obligation of the standard need an invariant, and acceptance checks the snapshot against the claimed
profile.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A genesis closure with an obligation left uncovered | Construction refuses it under `platform::PPIV_OBLIGATION_COVERED_V0`, although the closure is consistent with itself |
| **Structural** | Construction's code | No check is skipped because the proposal has no baseline |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GENESIS_TWO_CONDITIONS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SEMANTIC_MODEL_V0
  requirement: [SM-11, TR-15a]
  form: property
  checked: construction.composition
  discharge:
    observational:
      shows: self_consistent_but_uncovered_genesis_is_refused
    structural:
      absent: check_skipped_at_genesis
```
