# PPIV_IMMUTABLE_V0 — A sealed snapshot never changes

identity: `platform::PPIV_IMMUTABLE_V0`

**Once sealed, a snapshot never changes. A change means constructing a successor with a new
identity.** Nothing patches, appends to or corrects a sealed snapshot. The runtime never modifies,
extends, annotates or repairs an accepted snapshot.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-1, SN-12, RT-4 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At sealing |
| **Accepted by** | The platform architect |

## Why

If a sealed snapshot could change, its identity would name different content over time. Evidence
that cites it would then prove nothing.

## How construction keeps it

The platform writes a snapshot once, and offers no operation that writes into it again.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No path writes into a sealed snapshot |
| **Observation** | A correction to the genesis snapshot | Construction builds a successor. The genesis snapshot and its identity stay as they were |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IMMUTABLE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-1, SN-12, RT-4]
  form: property
  checked: sealing
  discharge:
    observational:
      shows: correction_builds_a_successor_and_leaves_the_original
    structural:
      absent: write_path_into_a_sealed_snapshot
```
