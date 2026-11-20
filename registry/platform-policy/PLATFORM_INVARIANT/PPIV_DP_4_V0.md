# PPIV_DP_4_V0 — Every domain profile says authority or concern

identity: `platform::PPIV_DP_4_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for DP-4 in
`platform::PPCN_DOMAIN_PROFILE_V0`. Read DP-4 in part `6c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_DOMAIN_PROFILE_V0` |
| **Requirement** | DP-4 |
| **Form** | Refusal |
| **Checked** | `construction.declaration` |
| **Refused when** | `declaration_value_misfits_contract` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DP_4_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_DOMAIN_PROFILE_V0
  requirement: [DP-4]
  form: refusal
  checked: construction.declaration
  refuses_when: declaration_value_misfits_contract
  title: "every domain profile says authority or concern"
  discharge:
    observational:
      admitted: dp_4_holds
      refused: [declaration_value_misfits_contract]
      mutation: skip_declaration_value_misfits_contract
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_DOMAIN_PROFILE_V0
    standard_revision: "06749db"
```
