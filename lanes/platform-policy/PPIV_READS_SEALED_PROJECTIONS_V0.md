# PPIV_READS_SEALED_PROJECTIONS_V0 — Inspection reads the sealed system, never its machinery

identity: `platform::PPIV_READS_SEALED_PROJECTIONS_V0`

**Inspection reads the sealed snapshot, the projections it carries, and the evidence record. It
never reads construction internals, mechanism state, or a representation not yet sealed.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-7, IN-14 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every read |
| **Accepted by** | The platform architect |

## Why

A reader of internals depends on how the system was made, not on what it is. Its reads work until
the mechanism changes, and no closure governs them.

## How construction keeps it

The read tool takes a snapshot digest and opens only that sealed snapshot and its evidence.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The read tool's code | It imports nothing from construction, and opens no file outside a sealed snapshot or the evidence record |
| **Observation** | The read tool pointed at a construction output that is not sealed | It refuses to read it |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_READS_SEALED_PROJECTIONS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-7, IN-14]
  form: property
  checked: inspection
  discharge:
    observational:
      shows: unsealed_representation_is_refused
    structural:
      absent: read_of_construction_internals
```
