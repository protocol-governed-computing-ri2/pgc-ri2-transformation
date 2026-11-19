# PPIV_GC_10_V0 — The same proposal always builds the same snapshot

identity: `platform::PPIV_GC_10_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GC-10 in
`platform::PPCN_CONSTRUCTION_V0`. Read GC-10 in part `4a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-10 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | parity: bytes differ from the proposal |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GC_10_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-10]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "the same proposal always builds the same snapshot"
  proof: "parity: bytes differ from the proposal"
  discharge:
    structural:
      absent: gc_10_violation
  provenance:
    derived_from: platform::PPCN_CONSTRUCTION_V0
    standard_revision: "06749db"
```
