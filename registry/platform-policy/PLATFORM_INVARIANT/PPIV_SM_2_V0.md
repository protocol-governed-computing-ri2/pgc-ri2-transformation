# PPIV_SM_2_V0 — The decision comes before the change

identity: `platform::PPIV_SM_2_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SM-2 in
`platform::PPCN_SEMANTIC_MODEL_V0`. Read SM-2 in part `1b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SEMANTIC_MODEL_V0` |
| **Requirement** | SM-2 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | parity: every refusal case |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SM_2_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SEMANTIC_MODEL_V0
  requirement: [SM-2]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "the decision comes before the change"
  proof: "parity: every refusal case"
  discharge:
    structural:
      absent: sm_2_violation
  provenance:
    derived_from: platform::PPCN_SEMANTIC_MODEL_V0
    standard_revision: "06749db"
```
