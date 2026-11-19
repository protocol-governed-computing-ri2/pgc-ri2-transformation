# PPIV_EE_3_V0 — An environment constrains execution and governs nothing

identity: `platform::PPIV_EE_3_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EE-3 in
`platform::PPCN_ENVIRONMENT_PROFILE_V0`. Read EE-3 in part `6b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENVIRONMENT_PROFILE_V0` |
| **Requirement** | EE-3 |
| **Form** | Property |
| **Checked** | `construction.declaration` |
| **Refused when** | Nothing. The requirement binds the standard, not a platform |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EE_3_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENVIRONMENT_PROFILE_V0
  requirement: [EE-3]
  form: property
  checked: construction.declaration
  gap: not_platform
  title: "an environment constrains execution and governs nothing"
  discharge:
    structural:
      absent: ee_3_violation
  provenance:
    derived_from: platform::PPCN_ENVIRONMENT_PROFILE_V0
    standard_revision: "06749db"
```
