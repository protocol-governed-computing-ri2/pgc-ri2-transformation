# PPIV_GC_11_V0 — Rules about the whole are checked over the whole

identity: `platform::PPIV_GC_11_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GC-11 in
`platform::PPCN_CONSTRUCTION_V0`. Read GC-11 in part `4a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-11 |
| **Form** | Property |
| **Checked** | `construction.composition` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | parity: every closure case |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GC_11_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-11]
  form: property
  checked: construction.composition
  gap: by_construction
  title: "rules about the whole are checked over the whole"
  proof: "parity: every closure case"
  discharge:
    structural:
      absent: gc_11_violation
  provenance:
    derived_from: platform::PPCN_CONSTRUCTION_V0
    standard_revision: "06749db"
```
