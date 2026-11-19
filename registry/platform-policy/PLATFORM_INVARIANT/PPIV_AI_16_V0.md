# PPIV_AI_16_V0 — Evidence is checkable without its producer

identity: `platform::PPIV_AI_16_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for AI-16 in
`platform::PPCN_ARCHITECTURAL_INVARIANTS_V0`. Read AI-16 in part `1c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| **Requirement** | AI-16 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | parity: record checks |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AI_16_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
  requirement: [AI-16]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "Evidence is checkable without its producer"
  proof: "parity: record checks"
  discharge:
    structural:
      absent: ai_16_violation
  provenance:
    derived_from: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
    standard_revision: "06749db"
```
