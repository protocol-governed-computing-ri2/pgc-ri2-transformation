# PPIV_GS_7_V0 — Every governing element is an ordinary, governed artifact

identity: `platform::PPIV_GS_7_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GS-7 in
`platform::PPCN_GOVERNANCE_V0`. Read GS-7 in part `2a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-7 |
| **Form** | Refusal |
| **Checked** | `construction.throughout` |
| **Refused when** | `proposal_carries_policy_artifact` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GS_7_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-7]
  form: refusal
  checked: construction.throughout
  refuses_when: proposal_carries_policy_artifact
  title: "every governing element is an ordinary, governed artifact"
  discharge:
    observational:
      admitted: gs_7_holds
      refused: [proposal_carries_policy_artifact]
      mutation: skip_proposal_carries_policy_artifact
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_GOVERNANCE_V0
    standard_revision: "06749db"
```
