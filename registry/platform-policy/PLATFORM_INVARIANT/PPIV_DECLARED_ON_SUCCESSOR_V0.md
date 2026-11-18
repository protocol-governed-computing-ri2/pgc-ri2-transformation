# PPIV_DECLARED_ON_SUCCESSOR_V0 — Only the successor records a supersession

identity: `platform::PPIV_DECLARED_ON_SUCCESSOR_V0`

**The successor declares the supersession once, in `supersedes`. Construction works out both sides
from that one field.** No artifact can record itself as superseded, so a predecessor superseded by
nothing cannot be written.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-3, SU-4 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

A relation stated in two places can disagree with itself, and nothing would say which statement
wins.

## How construction keeps it

The machine-block definition gives `supersedes` to the successor's envelope, and defines no field
that marks an artifact as superseded.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The machine-block definition in `platform::PPCN_MACHINE_BLOCK_V0` | It defines `supersedes` and no field that marks an artifact as superseded |
| **Observation** | A predecessor whose envelope adds `superseded_by` | Construction refuses it under `platform::PPIV_ENVELOPE_CLOSED_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DECLARED_ON_SUCCESSOR_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-3, SU-4]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: superseded_marker_on_predecessor_is_refused
    structural:
      absent: field_that_marks_an_artifact_superseded
```
