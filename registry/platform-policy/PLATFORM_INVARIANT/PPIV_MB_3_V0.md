# PPIV_MB_3_V0 — Identity and digests follow meaning, not form

identity: `platform::PPIV_MB_3_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for MB-3 in
`platform::PPCN_MACHINE_BLOCK_V0`. Read MB-3 in part `2c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-3 |
| **Form** | Property |
| **Checked** | `construction.normalization` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | format tests |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_MB_3_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-3]
  form: property
  checked: construction.normalization
  gap: by_construction
  title: "identity and digests follow meaning, not form"
  proof: "format tests"
  discharge:
    structural:
      absent: mb_3_violation
  provenance:
    derived_from: platform::PPCN_MACHINE_BLOCK_V0
    standard_revision: "06749db"
```
