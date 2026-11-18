# PPIV_RUNTIME_ESTABLISHES_NO_CLOSURE_V0 — The runtime never works out what governs

identity: `platform::PPIV_RUNTIME_ESTABLISHES_NO_CLOSURE_V0`

**The runtime evaluates obligations that construction already decided and sealed. It never works out
what governs a subject, and it refuses wherever the sealed obligations leave a question open.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_RUNTIME_V0` |
| **Requirement** | RT-13 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

Working out a closure is construction's job. A runtime that did it would trade places with
construction, and its answer would carry no record of how it was reached (AI-3).

## How construction keeps it

The runtime reads each subject's closure from the snapshot's projections.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The runtime's code | No path resolves governance, follows inheritance or imports, or composes a closure |
| **Observation** | A run whose sealed obligations leave a value open | The run is refused. The runtime does not decide the value |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RUNTIME_ESTABLISHES_NO_CLOSURE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_RUNTIME_V0
  requirement: [RT-13]
  form: property
  checked: execution
  discharge:
    observational:
      shows: open_question_at_run_time_is_refused
    structural:
      absent: closure_established_at_run_time
```
