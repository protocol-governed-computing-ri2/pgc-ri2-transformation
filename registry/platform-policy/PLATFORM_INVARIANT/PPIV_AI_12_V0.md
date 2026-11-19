# PPIV_AI_12_V0 — Nothing enters by discovery

identity: `platform::PPIV_AI_12_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for AI-12 in
`platform::PPCN_ARCHITECTURAL_INVARIANTS_V0`. Read AI-12 in part `1c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| **Requirement** | AI-12 |
| **Form** | Refusal |
| **Checked** | `construction.admission` |
| **Refused when** | `candidate_differs_from_proposal` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AI_12_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
  requirement: [AI-12]
  form: refusal
  checked: construction.admission
  refuses_when: candidate_differs_from_proposal
  title: "Nothing enters by discovery"
  discharge:
    observational:
      admitted: ai_12_holds
      refused: [candidate_differs_from_proposal]
      mutation: skip_candidate_differs_from_proposal
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
    standard_revision: "06749db"
```
