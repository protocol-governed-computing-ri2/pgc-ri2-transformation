# PPIV_KV_6_V0 — Vocabulary revisions are governed

identity: `platform::PPIV_KV_6_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for KV-6 in
`platform::PPCN_KIND_VOCABULARY_V0`. Read KV-6 in part `2d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-6 |
| **Form** | Refusal |
| **Checked** | `construction.admission` |
| **Refused when** | `proposal_carries_policy_artifact` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_KV_6_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-6]
  form: refusal
  checked: construction.admission
  refuses_when: proposal_carries_policy_artifact
  title: "vocabulary revisions are governed"
  discharge:
    observational:
      admitted: kv_6_holds
      refused: [proposal_carries_policy_artifact]
      mutation: skip_proposal_carries_policy_artifact
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_KIND_VOCABULARY_V0
    standard_revision: "06749db"
```
