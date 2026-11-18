# PPIV_EVENTS_TRIGGER_NOTHING_V0 — An event never starts a run

identity: `platform::PPIV_EVENTS_TRIGGER_NOTHING_V0`

**An event records that something happened. It never starts execution.** Only an admitted
interaction starts a run.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EXECUTION_V0` |
| **Requirement** | EX-11 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

If events triggered runs, behavior would start without an interaction anyone admitted, and one run
could set off others no determination governed.

## How construction keeps it

The runtime starts runs only from the interaction boundary.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The runtime's code | No path starts a run from an event |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EVENTS_TRIGGER_NOTHING_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EXECUTION_V0
  requirement: [EX-11]
  form: property
  checked: execution
  discharge:
    structural:
      absent: run_started_by_an_event
```
