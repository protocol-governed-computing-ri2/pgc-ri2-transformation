# PPIV_CP_2_V0 — A capability contract closes its inputs, outputs and outcomes

identity: `platform::PPIV_CP_2_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CP-2 in
`platform::PPCN_CAPABILITY_V0`. Read CP-2 in part `3d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-2 |
| **Form** | Property |
| **Checked** | `construction.declaration` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CP_2_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-2]
  form: property
  checked: construction.declaration
  gap: pending
  title: "a capability contract closes its inputs, outputs and outcomes"
  discharge:
    structural:
      absent: cp_2_violation
  provenance:
    derived_from: platform::PPCN_CAPABILITY_V0
    standard_revision: "06749db"
```
