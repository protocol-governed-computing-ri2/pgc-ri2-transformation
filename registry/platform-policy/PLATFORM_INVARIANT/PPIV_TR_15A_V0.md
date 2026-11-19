# PPIV_TR_15A_V0 — Genesis meets its own rules and its profile

identity: `platform::PPIV_TR_15A_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for TR-15a in
`platform::PPCN_GOVERNED_TRANSFORMATION_V0`. Read TR-15a in part `4d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-15a |
| **Form** | Refusal |
| **Checked** | `construction.admission` |
| **Refused when** | `proposal_carries_policy_artifact` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_TR_15A_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-15a]
  form: refusal
  checked: construction.admission
  refuses_when: proposal_carries_policy_artifact
  title: "genesis meets its own rules and its profile"
  discharge:
    observational:
      admitted: tr_15a_holds
      refused: [proposal_carries_policy_artifact]
      mutation: skip_proposal_carries_policy_artifact
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_GOVERNED_TRANSFORMATION_V0
    standard_revision: "06749db"
```
