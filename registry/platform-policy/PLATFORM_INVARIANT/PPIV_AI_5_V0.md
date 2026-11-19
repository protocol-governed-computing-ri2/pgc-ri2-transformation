# PPIV_AI_5_V0 — Resolution completes before what depends on it

identity: `platform::PPIV_AI_5_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for AI-5 in
`platform::PPCN_ARCHITECTURAL_INVARIANTS_V0`. Read AI-5 in part `1c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| **Requirement** | AI-5 |
| **Form** | Refusal |
| **Checked** | `construction.declaration` |
| **Refused when** | `declaration_value_misfits_contract` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AI_5_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
  requirement: [AI-5]
  form: refusal
  checked: construction.declaration
  refuses_when: declaration_value_misfits_contract
  title: "Resolution completes before what depends on it"
  discharge:
    observational:
      admitted: ai_5_holds
      refused: [declaration_value_misfits_contract]
      mutation: skip_declaration_value_misfits_contract
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
    standard_revision: "06749db"
```
