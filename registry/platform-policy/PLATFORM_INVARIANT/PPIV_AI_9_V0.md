# PPIV_AI_9_V0 — Identity is derived, sealing is real

identity: `platform::PPIV_AI_9_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for AI-9 in
`platform::PPCN_ARCHITECTURAL_INVARIANTS_V0`. Read AI-9 in part `1c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| **Requirement** | AI-9 |
| **Form** | Property |
| **Checked** | `sealing` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | baseline: a tampered baseline |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AI_9_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
  requirement: [AI-9]
  form: property
  checked: sealing
  gap: by_construction
  title: "Identity is derived, sealing is real"
  proof: "baseline: a tampered baseline"
  discharge:
    structural:
      absent: ai_9_violation
  provenance:
    derived_from: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
    standard_revision: "06749db"
```
