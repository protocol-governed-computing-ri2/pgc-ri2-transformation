# PPIV_CP_1_V0 — A capability is reached only through its contract

identity: `platform::PPIV_CP_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CP-1 in
`platform::PPCN_CAPABILITY_V0`. Read CP-1 in part `3d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-1 |
| **Form** | Property |
| **Checked** | `execution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CP_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-1]
  form: property
  checked: execution
  gap: pending
  title: "a capability is reached only through its contract"
  discharge:
    structural:
      absent: cp_1_violation
  provenance:
    derived_from: platform::PPCN_CAPABILITY_V0
    standard_revision: "06749db"
```
