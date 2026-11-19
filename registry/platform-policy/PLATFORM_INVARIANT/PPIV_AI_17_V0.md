# PPIV_AI_17_V0 — Change occurs only by governed transformation

identity: `platform::PPIV_AI_17_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for AI-17 in
`platform::PPCN_ARCHITECTURAL_INVARIANTS_V0`. Read AI-17 in part `1c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| **Requirement** | AI-17 |
| **Form** | Refusal |
| **Checked** | `construction.throughout` |
| **Refused when** | `identity_kept_while_canonical_form_changed` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AI_17_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
  requirement: [AI-17]
  form: refusal
  checked: construction.throughout
  refuses_when: identity_kept_while_canonical_form_changed
  title: "Change occurs only by governed transformation"
  discharge:
    observational:
      admitted: ai_17_holds
      refused: [identity_kept_while_canonical_form_changed]
      mutation: skip_identity_kept_while_canonical_form_changed
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
    standard_revision: "06749db"
```
