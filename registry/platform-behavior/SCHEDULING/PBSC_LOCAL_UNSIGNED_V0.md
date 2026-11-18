# PBSC_LOCAL_UNSIGNED_V0 — Scheduling: local unsigned

identity: `platform::PBSC_LOCAL_UNSIGNED_V0`

This artifact describes how the platform schedules executions, the unit in which it orders writes,
and whether one execution runs independent steps at the same time, for the local platform. It
describes behavior. The two profiles judge it.

| | |
|---|---|
| **Kind** | `scheduling`, code `PBSC` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` and `platform::PPEP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, items C2-1, C2-2, C2-3 |

## Schedule

**The platform runs one execution at a time, on its one worker.** A second execution waits until the
first ends. (C2-1)

## Write order

**The platform orders writes by whole store.** Each store takes the writes of one execution at a
time. (C2-2)

## Steps within an execution

**An execution runs its steps one after another.** The platform never runs two steps of one
execution at the same time. (C2-3)

## Machine block

```yaml
envelope:
  identity: platform::PBSC_LOCAL_UNSIGNED_V0
  version: 0
  kind: scheduling
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by:
      - platform::PPNP_LOCAL_UNSIGNED_V0
      - platform::PPEP_LOCAL_UNSIGNED_V0
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  schedule: serial_one_worker
  write_order_unit: whole_store
  independent_steps: never
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C2-1, C2-2, C2-3]
```
