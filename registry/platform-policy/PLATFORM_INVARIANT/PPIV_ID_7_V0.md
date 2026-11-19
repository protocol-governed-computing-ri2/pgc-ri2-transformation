# PPIV_ID_7_V0 — Moving an artifact changes nothing about it

identity: `platform::PPIV_ID_7_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for ID-7 in
`platform::PPCN_IDENTITY_V0`. Read ID-7 in part `4c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-7 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | test to write |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ID_7_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-7]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "moving an artifact changes nothing about it"
  proof: "test to write"
  discharge:
    structural:
      absent: id_7_violation
  provenance:
    derived_from: platform::PPCN_IDENTITY_V0
    standard_revision: "06749db"
```
