# PPIV_SN_1_V0 — A sealed snapshot never changes

identity: `platform::PPIV_SN_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SN-1 in
`platform::PPCN_SNAPSHOT_V0`. Read SN-1 in part `3b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-1 |
| **Form** | Property |
| **Checked** | `sealing` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | baseline: a tampered baseline |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SN_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-1]
  form: property
  checked: sealing
  gap: by_construction
  title: "a sealed snapshot never changes"
  proof: "baseline: a tampered baseline"
  discharge:
    structural:
      absent: sn_1_violation
  provenance:
    derived_from: platform::PPCN_SNAPSHOT_V0
    standard_revision: "06749db"
```
