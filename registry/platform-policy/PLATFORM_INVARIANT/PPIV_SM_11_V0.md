# PPIV_SM_11_V0 — Genesis meets its own rules and its profile

identity: `platform::PPIV_SM_11_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SM-11 in
`platform::PPCN_SEMANTIC_MODEL_V0`. Read SM-11 in part `1b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SEMANTIC_MODEL_V0` |
| **Requirement** | SM-11 |
| **Form** | Property |
| **Checked** | `construction.composition` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | parity: clean genesis |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SM_11_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SEMANTIC_MODEL_V0
  requirement: [SM-11]
  form: property
  checked: construction.composition
  gap: by_construction
  title: "genesis meets its own rules and its profile"
  proof: "parity: clean genesis"
  discharge:
    structural:
      absent: sm_11_violation
  provenance:
    derived_from: platform::PPCN_SEMANTIC_MODEL_V0
    standard_revision: "06749db"
```
