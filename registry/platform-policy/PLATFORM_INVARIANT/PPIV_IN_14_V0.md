# PPIV_IN_14_V0 — Inspection reads the sealed system, never its machinery

identity: `platform::PPIV_IN_14_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for IN-14 in
`platform::PPCN_INSPECTION_V0`. Read IN-14 in part `5b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-14 |
| **Form** | Property |
| **Checked** | `inspection` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IN_14_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-14]
  form: property
  checked: inspection
  gap: pending
  title: "inspection reads the sealed system, never its machinery"
  discharge:
    structural:
      absent: in_14_violation
  provenance:
    derived_from: platform::PPCN_INSPECTION_V0
    standard_revision: "06749db"
```
