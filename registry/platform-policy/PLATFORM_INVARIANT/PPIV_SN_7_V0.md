# PPIV_SN_7_V0 — A proposal never carries the policy that judges it

identity: `platform::PPIV_SN_7_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SN-7 in
`platform::PPCN_SNAPSHOT_V0`. Read SN-7 in part `3b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-7 |
| **Form** | Refusal |
| **Checked** | `construction.admission` |
| **Refused when** | `proposal_carries_policy_artifact` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SN_7_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-7]
  form: refusal
  checked: construction.admission
  refuses_when: proposal_carries_policy_artifact
  title: "a proposal never carries the policy that judges it"
  discharge:
    observational:
      admitted: sn_7_holds
      refused: [proposal_carries_policy_artifact]
      mutation: skip_proposal_carries_policy_artifact
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_SNAPSHOT_V0
    standard_revision: "06749db"
```
