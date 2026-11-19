# PPIV_EN_13_V0 — Refusals leave full evidence, and evidence decides nothing

identity: `platform::PPIV_EN_13_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EN-13 in
`platform::PPCN_ENFORCEMENT_V0`. Read EN-13 in part `2f` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-13 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | test to write |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EN_13_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-13]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "refusals leave full evidence, and evidence decides nothing"
  proof: "test to write"
  discharge:
    structural:
      absent: en_13_violation
  provenance:
    derived_from: platform::PPCN_ENFORCEMENT_V0
    standard_revision: "06749db"
```
