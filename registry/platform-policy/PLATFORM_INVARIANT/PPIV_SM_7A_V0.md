# PPIV_SM_7A_V0 — An admitted change never rests half applied

identity: `platform::PPIV_SM_7A_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SM-7a in
`platform::PPCN_SEMANTIC_MODEL_V0`. Read SM-7a in part `1b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SEMANTIC_MODEL_V0` |
| **Requirement** | SM-7a |
| **Form** | Property |
| **Checked** | `execution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SM_7A_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SEMANTIC_MODEL_V0
  requirement: [SM-7a]
  form: property
  checked: execution
  gap: pending
  title: "an admitted change never rests half applied"
  discharge:
    structural:
      absent: sm_7a_violation
  provenance:
    derived_from: platform::PPCN_SEMANTIC_MODEL_V0
    standard_revision: "06749db"
```
