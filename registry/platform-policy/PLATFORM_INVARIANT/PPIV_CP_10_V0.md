# PPIV_CP_10_V0 — Any realization of a contract gives the same consequences

identity: `platform::PPIV_CP_10_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CP-10 in
`platform::PPCN_CAPABILITY_V0`. Read CP-10 in part `3d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-10 |
| **Form** | Property |
| **Checked** | `execution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Comparative |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CP_10_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-10]
  form: property
  checked: execution
  gap: pending
  title: "any realization of a contract gives the same consequences"
  discharge:
    comparative:
      vary: cp_10_inputs
      unchanged: cp_10_consequences
  provenance:
    derived_from: platform::PPCN_CAPABILITY_V0
    standard_revision: "06749db"
```
