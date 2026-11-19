# PPIV_SM_1_V0 — Every change is a governed transition

identity: `platform::PPIV_SM_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SM-1 in
`platform::PPCN_SEMANTIC_MODEL_V0`. Read SM-1 in part `1b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SEMANTIC_MODEL_V0` |
| **Requirement** | SM-1 |
| **Form** | Refusal |
| **Checked** | `construction.throughout` |
| **Refused when** | `proposal_carries_policy_artifact` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SM_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SEMANTIC_MODEL_V0
  requirement: [SM-1]
  form: refusal
  checked: construction.throughout
  refuses_when: proposal_carries_policy_artifact
  title: "every change is a governed transition"
  discharge:
    observational:
      admitted: sm_1_holds
      refused: [proposal_carries_policy_artifact]
      mutation: skip_proposal_carries_policy_artifact
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_SEMANTIC_MODEL_V0
    standard_revision: "06749db"
```
