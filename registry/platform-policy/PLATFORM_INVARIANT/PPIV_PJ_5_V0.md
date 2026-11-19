# PPIV_PJ_5_V0 — A derivation refuses where its source leaves a value open

identity: `platform::PPIV_PJ_5_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for PJ-5 in
`platform::PPCN_PROJECTION_V0`. Read PJ-5 in part `4b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-5 |
| **Form** | Property |
| **Checked** | `construction.projection` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | acceptance: a projection the profile selects is gone |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PJ_5_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-5]
  form: property
  checked: construction.projection
  gap: by_construction
  title: "a derivation refuses where its source leaves a value open"
  proof: "acceptance: a projection the profile selects is gone"
  discharge:
    structural:
      absent: pj_5_violation
  provenance:
    derived_from: platform::PPCN_PROJECTION_V0
    standard_revision: "06749db"
```
