# PPIV_PJ_10_V0 — A projection names its source and gains no authority

identity: `platform::PPIV_PJ_10_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for PJ-10 in
`platform::PPCN_PROJECTION_V0`. Read PJ-10 in part `4b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-10 |
| **Form** | Property |
| **Checked** | `construction.projection` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PJ_10_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-10]
  form: property
  checked: construction.projection
  gap: pending
  title: "a projection names its source and gains no authority"
  discharge:
    structural:
      absent: pj_10_violation
  provenance:
    derived_from: platform::PPCN_PROJECTION_V0
    standard_revision: "06749db"
```
