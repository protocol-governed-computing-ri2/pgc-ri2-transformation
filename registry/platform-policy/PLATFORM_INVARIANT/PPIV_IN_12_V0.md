# PPIV_IN_12_V0 — Every read proceeds by a determination

identity: `platform::PPIV_IN_12_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for IN-12 in
`platform::PPCN_INSPECTION_V0`. Read IN-12 in part `5b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-12 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `governed_by_names_an_element_without_authority` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IN_12_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-12]
  form: refusal
  checked: construction.composition
  refuses_when: governed_by_names_an_element_without_authority
  title: "every read proceeds by a determination"
  discharge:
    observational:
      admitted: in_12_holds
      refused: [governed_by_names_an_element_without_authority]
      mutation: skip_governed_by_names_an_element_without_authority
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_INSPECTION_V0
    standard_revision: "06749db"
```
