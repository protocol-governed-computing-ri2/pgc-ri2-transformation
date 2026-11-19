# PPIV_GC_13_V0 — What construction wrote matches what it decided

identity: `platform::PPIV_GC_13_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GC-13 in
`platform::PPCN_CONSTRUCTION_V0`. Read GC-13 in part `4a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-13 |
| **Form** | Property |
| **Checked** | `construction.verification` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Derivational |
| **Proved by** | test to write |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GC_13_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-13]
  form: property
  checked: construction.verification
  gap: by_construction
  title: "what construction wrote matches what it decided"
  proof: "test to write"
  discharge:
    derivational:
      rederive: gc_13_result
  provenance:
    derived_from: platform::PPCN_CONSTRUCTION_V0
    standard_revision: "06749db"
```
