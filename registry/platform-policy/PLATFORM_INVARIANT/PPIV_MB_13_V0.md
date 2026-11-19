# PPIV_MB_13_V0 — Construction adds no meaning and no authority

identity: `platform::PPIV_MB_13_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for MB-13 in
`platform::PPCN_MACHINE_BLOCK_V0`. Read MB-13 in part `2c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-13 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Derivational |
| **Proved by** | acceptance: the sealed genesis |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_MB_13_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-13]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "construction adds no meaning and no authority"
  proof: "acceptance: the sealed genesis"
  discharge:
    derivational:
      rederive: mb_13_result
  provenance:
    derived_from: platform::PPCN_MACHINE_BLOCK_V0
    standard_revision: "06749db"
```
