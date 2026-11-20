# PPIV_IB_5_V0 — Construction settles the boundary before any request

identity: `platform::PPIV_IB_5_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for IB-5 in
`platform::PPCN_INTERACTION_BOUNDARY_V0`. Read IB-5 in part `5a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INTERACTION_BOUNDARY_V0` |
| **Requirement** | IB-5 |
| **Form** | Property |
| **Checked** | `construction.resolution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IB_5_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INTERACTION_BOUNDARY_V0
  requirement: [IB-5]
  form: property
  checked: construction.resolution
  gap: pending
  title: "construction settles the boundary before any request"
  discharge:
    structural:
      absent: ib_5_violation
  provenance:
    derived_from: platform::PPCN_INTERACTION_BOUNDARY_V0
    standard_revision: "06749db"
```
