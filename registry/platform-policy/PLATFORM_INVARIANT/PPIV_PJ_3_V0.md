# PPIV_PJ_3_V0 — Every selected projection has a contract

identity: `platform::PPIV_PJ_3_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for PJ-3 in
`platform::PPCN_PROJECTION_V0`. Read PJ-3 in part `4b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-3 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `projection_contract_misnamed_or_shared` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PJ_3_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-3]
  form: refusal
  checked: construction.composition
  refuses_when: projection_contract_misnamed_or_shared
  title: "every selected projection has a contract"
  discharge:
    observational:
      admitted: pj_3_holds
      refused: [projection_contract_misnamed_or_shared]
      mutation: skip_projection_contract_misnamed_or_shared
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_PROJECTION_V0
    standard_revision: "06749db"
```
