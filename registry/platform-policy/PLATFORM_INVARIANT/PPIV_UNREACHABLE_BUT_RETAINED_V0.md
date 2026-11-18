# PPIV_UNREACHABLE_BUT_RETAINED_V0 — A superseded artifact leaves execution and stays in the record

identity: `platform::PPIV_UNREACHABLE_BUT_RETAINED_V0`

**Construction leaves a superseded artifact out of every projection execution reads, and keeps it in
the record and open to inspection while any retention condition holds.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-7 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it derives the projections |
| **Accepted by** | The platform architect |

## Why

The record of what a system once held is evidence. Removing it would destroy the answer to *what was
authoritative then*, and no later correctness can recover it.

## How construction keeps it

Each projection contract for execution leaves superseded artifacts out. The canonical form and the
identity index keep them.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A composition in which `V1` supersedes `V0` | `V0` appears in the identity index and in inspection, and in no projection execution reads |
| **Structural** | Construction's code | No path puts a superseded artifact into a projection execution reads |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_UNREACHABLE_BUT_RETAINED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-7]
  form: property
  checked: construction.projection
  discharge:
    observational:
      shows: predecessor_in_record_and_absent_from_execution
    structural:
      absent: path_from_superseded_artifact_to_execution_projection
```
