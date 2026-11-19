# PPIV_EN_1_V0 — Every obligation in force has an invariant

identity: `platform::PPIV_EN_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EN-1 in
`platform::PPCN_ENFORCEMENT_V0`. Read EN-1 in part `2f` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-1 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `obligation_without_assertion` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EN_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-1]
  form: refusal
  checked: construction.composition
  refuses_when: obligation_without_assertion
  title: "every obligation in force has an invariant"
  discharge:
    observational:
      admitted: en_1_holds
      refused: [obligation_without_assertion]
      mutation: skip_obligation_without_assertion
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_ENFORCEMENT_V0
    standard_revision: "06749db"
```
