# PPIV_CP_9_V0 — A binding is declared and changes nothing

identity: `platform::PPIV_CP_9_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CP-9 in
`platform::PPCN_CAPABILITY_V0`. Read CP-9 in part `3d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-9 |
| **Form** | Property |
| **Checked** | `construction.resolution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CP_9_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-9]
  form: property
  checked: construction.resolution
  gap: pending
  title: "a binding is declared and changes nothing"
  discharge:
    structural:
      absent: cp_9_violation
  provenance:
    derived_from: platform::PPCN_CAPABILITY_V0
    standard_revision: "06749db"
```
