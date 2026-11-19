# PPIV_GO_5_V0 — An artifact refers only where its category allows

identity: `platform::PPIV_GO_5_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GO-5 in
`platform::PPCN_ONTOLOGY_V0`. Read GO-5 in part `2b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-5 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `reference_outside_category_contract` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GO_5_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-5]
  form: refusal
  checked: construction.composition
  refuses_when: reference_outside_category_contract
  title: "an artifact refers only where its category allows"
  discharge:
    observational:
      admitted: go_5_holds
      refused: [reference_outside_category_contract]
      mutation: skip_reference_outside_category_contract
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_ONTOLOGY_V0
    standard_revision: "06749db"
```
