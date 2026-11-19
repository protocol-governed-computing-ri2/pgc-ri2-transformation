# PPIV_EE_6_V0 — A snapshot means the same on every agent

identity: `platform::PPIV_EE_6_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EE-6 in
`platform::PPCN_ENVIRONMENT_PROFILE_V0`. Read EE-6 in part `6b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENVIRONMENT_PROFILE_V0` |
| **Requirement** | EE-6 |
| **Form** | Property |
| **Checked** | `execution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Comparative |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EE_6_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENVIRONMENT_PROFILE_V0
  requirement: [EE-6]
  form: property
  checked: execution
  gap: pending
  title: "a snapshot means the same on every agent"
  discharge:
    comparative:
      vary: ee_6_inputs
      unchanged: ee_6_consequences
  provenance:
    derived_from: platform::PPCN_ENVIRONMENT_PROFILE_V0
    standard_revision: "06749db"
```
