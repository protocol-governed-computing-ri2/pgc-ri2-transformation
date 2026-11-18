# PPIV_EXECUTION_CLOSURE_V0 — Execution uses only what the snapshot holds

identity: `platform::PPIV_EXECUTION_CLOSURE_V0`

**Everything execution needs is in the snapshot. Execution fetches, downloads and discovers nothing,
and takes no behavior from configuration, defaults, the environment or an earlier snapshot.** An
interaction may choose among what the snapshot declares. It never adds to it. Execution never builds
a step, route or handler from a payload or the environment. Each step takes its inputs from declared
references, never by search or inference. The runtime reads only the accepted snapshot, the
interaction and declared governed state.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-4, SN-10, AI-1, AI-11, EX-1, EX-7, RT-2, CP-5 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

If execution could reach outside the snapshot, the snapshot would stop being the authority. It would
become a default that something else may override.

## How construction keeps it

The runtime reads behavior only from the accepted snapshot. It refuses a reach outside it (AI-12).

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | The snapshot run on an agent whose environment supplies only compute and storage | The results match a run in the usual environment |
| **Structural** | The runtime's code | No path leads from execution to behavior outside the accepted snapshot |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EXECUTION_CLOSURE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-4, SN-10, AI-1, AI-11, EX-1, EX-7, RT-2, CP-5]
  form: property
  checked: execution
  discharge:
    observational:
      shows: run_where_the_environment_supplies_nothing_gives_the_same_results
    structural:
      absent: path_from_execution_to_behavior_outside_the_snapshot
```
