# PPIV_EN_5_V0 — Every refusal invariant can actually refuse

identity: `platform::PPIV_EN_5_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EN-5 in
`platform::PPCN_ENFORCEMENT_V0`. Read EN-5 in part `2f` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-5 |
| **Form** | Refusal |
| **Checked** | `construction.declaration` |
| **Refused when** | `invariant_form_and_evidence_disagree` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EN_5_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-5]
  form: refusal
  checked: construction.declaration
  refuses_when: invariant_form_and_evidence_disagree
  title: "every refusal invariant can actually refuse"
  discharge:
    observational:
      admitted: en_5_holds
      refused: [invariant_form_and_evidence_disagree]
      mutation: skip_invariant_form_and_evidence_disagree
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_ENFORCEMENT_V0
    standard_revision: "06749db"
```
