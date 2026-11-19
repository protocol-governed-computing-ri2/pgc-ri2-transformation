# PPIV_AI_6_V0 — Absence is not permission

identity: `platform::PPIV_AI_6_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for AI-6 in
`platform::PPCN_ARCHITECTURAL_INVARIANTS_V0`. Read AI-6 in part `1c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| **Requirement** | AI-6 |
| **Form** | Refusal |
| **Checked** | `construction.throughout` |
| **Refused when** | `kind_absent_or_unregistered` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AI_6_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
  requirement: [AI-6]
  form: refusal
  checked: construction.throughout
  refuses_when: kind_absent_or_unregistered
  title: "Absence is not permission"
  discharge:
    observational:
      admitted: ai_6_holds
      refused: [kind_absent_or_unregistered]
      mutation: skip_kind_absent_or_unregistered
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
    standard_revision: "06749db"
```
