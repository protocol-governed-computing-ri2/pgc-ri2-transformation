# PPIV_EN_7_V0 — Every supplied rule runs, before its effect

identity: `platform::PPIV_EN_7_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EN-7 in
`platform::PPCN_ENFORCEMENT_V0`. Read EN-7 in part `2f` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-7 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | parity: every refusal case |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EN_7_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-7]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "every supplied rule runs, before its effect"
  proof: "parity: every refusal case"
  discharge:
    structural:
      absent: en_7_violation
  provenance:
    derived_from: platform::PPCN_ENFORCEMENT_V0
    standard_revision: "06749db"
```
