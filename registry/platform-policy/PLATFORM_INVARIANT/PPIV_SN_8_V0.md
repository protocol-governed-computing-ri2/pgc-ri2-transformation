# PPIV_SN_8_V0 — Acceptance checks the whole snapshot before anything runs

identity: `platform::PPIV_SN_8_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SN-8 in
`platform::PPCN_SNAPSHOT_V0`. Read SN-8 in part `3b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-8 |
| **Form** | Property |
| **Checked** | `acceptance` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | acceptance: every case |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SN_8_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-8]
  form: property
  checked: acceptance
  gap: by_construction
  title: "acceptance checks the whole snapshot before anything runs"
  proof: "acceptance: every case"
  discharge:
    structural:
      absent: sn_8_violation
  provenance:
    derived_from: platform::PPCN_SNAPSHOT_V0
    standard_revision: "06749db"
```
