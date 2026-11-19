# PPIV_EN_11_V0 — A refusal is total, final and never a warning

identity: `platform::PPIV_EN_11_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EN-11 in
`platform::PPCN_ENFORCEMENT_V0`. Read EN-11 in part `2f` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-11 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `condition_has_no_home` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EN_11_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-11]
  form: refusal
  checked: construction.composition
  refuses_when: condition_has_no_home
  title: "a refusal is total, final and never a warning"
  discharge:
    observational:
      admitted: en_11_holds
      refused: [condition_has_no_home]
      mutation: skip_condition_has_no_home
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_ENFORCEMENT_V0
    standard_revision: "06749db"
```
