# PPIV_ROUTING_IS_DATA_V0 — Routing comes from the snapshot alone

identity: `platform::PPIV_ROUTING_IS_DATA_V0`

**A run moves from step to step only on a declared outcome, by routing the sealed snapshot holds.
Payload, environment, accumulated state and the caller's identity never choose a route, and the
structure never changes during a run.** A captured input reaches routing only through the declared
outcome of a deterministic step that evaluates it.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EXECUTION_V0` |
| **Requirement** | EX-2, EX-3, EX-4, EX-17 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

A route computed at run time is a decision nobody declared. Two runs over the same snapshot could
then take different paths for reasons no record shows.

## How construction keeps it

The runtime reads routing as a table from the snapshot, and looks up each outcome in it.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The runtime's code | No path computes a route from payload, environment, state or caller, or edits the structure during a run |
| **Comparative** | The same snapshot and inputs, called by two different callers in two environments | Both runs take the same path |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ROUTING_IS_DATA_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EXECUTION_V0
  requirement: [EX-2, EX-3, EX-4, EX-17]
  form: property
  checked: execution
  discharge:
    structural:
      absent: route_computed_at_run_time
    comparative:
      vary: caller_and_environment
      unchanged: path_taken
```
