# PPIV_SM_12_V0 — A stranger can check every record

identity: `platform::PPIV_SM_12_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SM-12 in
`platform::PPCN_SEMANTIC_MODEL_V0`. Read SM-12 in part `1b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SEMANTIC_MODEL_V0` |
| **Requirement** | SM-12 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SM_12_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SEMANTIC_MODEL_V0
  requirement: [SM-12]
  form: property
  checked: construction.throughout
  gap: pending
  title: "a stranger can check every record"
  discharge:
    structural:
      absent: sm_12_violation
  provenance:
    derived_from: platform::PPCN_SEMANTIC_MODEL_V0
    standard_revision: "06749db"
```
