# PPIV_MB_6_V0 — Moving an artifact changes nothing about it

identity: `platform::PPIV_MB_6_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for MB-6 in
`platform::PPCN_MACHINE_BLOCK_V0`. Read MB-6 in part `2c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-6 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | test to write |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_MB_6_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-6]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "moving an artifact changes nothing about it"
  proof: "test to write"
  discharge:
    structural:
      absent: mb_6_violation
  provenance:
    derived_from: platform::PPCN_MACHINE_BLOCK_V0
    standard_revision: "06749db"
```
