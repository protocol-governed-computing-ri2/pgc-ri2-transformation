# PPIV_NO_PARTIAL_REST_V0 — An admitted change never rests half applied

identity: `platform::PPIV_NO_PARTIAL_REST_V0`

**An admitted transition never comes to rest having applied only part of what its determination
allows. Where a run can stop partway, the profile declares the resulting state.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SEMANTIC_MODEL_V0` |
| **Requirement** | SM-7a |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

A half-applied change leaves a state that no determination permitted.

## How construction keeps it

The profile's `partial_application` declares what happens. The local profile says `never_resumed`:
an interrupted run is refused whole.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A run interrupted after its first write | The platform refuses the run, and the state is as it was before the run |
| **Structural** | The runtime's code | No path leaves part of a transition applied |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NO_PARTIAL_REST_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SEMANTIC_MODEL_V0
  requirement: [SM-7a]
  form: property
  checked: execution
  discharge:
    observational:
      shows: interrupted_run_leaves_the_prior_state
    structural:
      absent: partly_applied_transition_at_rest
```
