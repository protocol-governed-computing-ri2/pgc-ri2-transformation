# PPIV_TR_20_V0 — Realization covers everything asked, and nothing else

identity: `platform::PPIV_TR_20_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for TR-20 in
`platform::PPCN_GOVERNED_TRANSFORMATION_V0`. Read TR-20 in part `4d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-20 |
| **Form** | Property |
| **Checked** | `transformation` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_TR_20_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-20]
  form: property
  checked: transformation
  gap: pending
  title: "realization covers everything asked, and nothing else"
  discharge:
    structural:
      absent: tr_20_violation
  provenance:
    derived_from: platform::PPCN_GOVERNED_TRANSFORMATION_V0
    standard_revision: "06749db"
```
