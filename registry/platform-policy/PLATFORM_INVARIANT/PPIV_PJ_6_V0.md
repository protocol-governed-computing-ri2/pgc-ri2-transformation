# PPIV_PJ_6_V0 — A projection carries everything its contract lists

identity: `platform::PPIV_PJ_6_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for PJ-6 in
`platform::PPCN_PROJECTION_V0`. Read PJ-6 in part `4b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-6 |
| **Form** | Property |
| **Checked** | `construction.projection` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | acceptance: a projection the profile selects is gone |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PJ_6_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-6]
  form: property
  checked: construction.projection
  gap: by_construction
  title: "a projection carries everything its contract lists"
  proof: "acceptance: a projection the profile selects is gone"
  discharge:
    structural:
      absent: pj_6_violation
  provenance:
    derived_from: platform::PPCN_PROJECTION_V0
    standard_revision: "06749db"
```
