# PPIV_TR_3A_V0 — Every refusal invariant can actually refuse

identity: `platform::PPIV_TR_3A_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for TR-3a in
`platform::PPCN_GOVERNED_TRANSFORMATION_V0`. Read TR-3a in part `4d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-3a |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | test to write |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_TR_3A_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-3a]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "every refusal invariant can actually refuse"
  proof: "test to write"
  discharge:
    structural:
      absent: tr_3a_violation
  provenance:
    derived_from: platform::PPCN_GOVERNED_TRANSFORMATION_V0
    standard_revision: "06749db"
```
