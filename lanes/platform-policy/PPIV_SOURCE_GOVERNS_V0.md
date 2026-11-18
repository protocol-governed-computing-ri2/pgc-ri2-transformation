# PPIV_SOURCE_GOVERNS_V0 — The source governs, and nobody edits a projection

identity: `platform::PPIV_SOURCE_GOVERNS_V0`

**The source governs. Nobody writes into a projection or edits one. Where a projection and its
source disagree, the source wins.** To change a projection, a person changes the source and
construction derives again.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-7, PJ-8 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

An edited projection would carry content nobody authored and no closure admitted.

## How construction keeps it

The platform offers no operation that writes into a projection.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No path writes into a projection |
| **Observation** | A snapshot with one projection edited by hand | Acceptance refuses it. The edited part no longer matches its digest |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SOURCE_GOVERNS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-7, PJ-8]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: edited_projection_fails_acceptance
    structural:
      absent: write_path_into_a_projection
```
