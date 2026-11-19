# PPIV_GC_14_V0 — Construction adds no meaning and no authority

identity: `platform::PPIV_GC_14_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GC-14 in
`platform::PPCN_CONSTRUCTION_V0`. Read GC-14 in part `4a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-14 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Derivational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GC_14_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-14]
  form: property
  checked: construction.throughout
  gap: pending
  title: "construction adds no meaning and no authority"
  discharge:
    derivational:
      rederive: gc_14_result
  provenance:
    derived_from: platform::PPCN_CONSTRUCTION_V0
    standard_revision: "06749db"
```
