# PPIV_EE_7_V0 — A closure is complete before anything is judged

identity: `platform::PPIV_EE_7_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EE-7 in
`platform::PPCN_ENVIRONMENT_PROFILE_V0`. Read EE-7 in part `6b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENVIRONMENT_PROFILE_V0` |
| **Requirement** | EE-7 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | test to write |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EE_7_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENVIRONMENT_PROFILE_V0
  requirement: [EE-7]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "a closure is complete before anything is judged"
  proof: "test to write"
  discharge:
    structural:
      absent: ee_7_violation
  provenance:
    derived_from: platform::PPCN_ENVIRONMENT_PROFILE_V0
    standard_revision: "06749db"
```
