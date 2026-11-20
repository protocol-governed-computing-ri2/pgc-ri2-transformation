# PPIV_IB_15_V0 — No system builds itself through its own boundary

identity: `platform::PPIV_IB_15_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for IB-15 in
`platform::PPCN_INTERACTION_BOUNDARY_V0`. Read IB-15 in part `5a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INTERACTION_BOUNDARY_V0` |
| **Requirement** | IB-15 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | test to write |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IB_15_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INTERACTION_BOUNDARY_V0
  requirement: [IB-15]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "no system builds itself through its own boundary"
  proof: "test to write"
  discharge:
    structural:
      absent: ib_15_violation
  provenance:
    derived_from: platform::PPCN_INTERACTION_BOUNDARY_V0
    standard_revision: "06749db"
```
