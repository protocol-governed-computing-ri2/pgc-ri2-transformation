# PPIV_IN_16_V0 — Every read proceeds by a determination

identity: `platform::PPIV_IN_16_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for IN-16 in
`platform::PPCN_INSPECTION_V0`. Read IN-16 in part `5b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-16 |
| **Form** | Property |
| **Checked** | `inspection` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IN_16_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-16]
  form: property
  checked: inspection
  gap: pending
  title: "every read proceeds by a determination"
  discharge:
    structural:
      absent: in_16_violation
  provenance:
    derived_from: platform::PPCN_INSPECTION_V0
    standard_revision: "06749db"
```
