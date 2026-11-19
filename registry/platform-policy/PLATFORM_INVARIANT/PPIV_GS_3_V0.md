# PPIV_GS_3_V0 — Nothing exists that was not authorized

identity: `platform::PPIV_GS_3_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GS-3 in
`platform::PPCN_GOVERNANCE_V0`. Read GS-3 in part `2a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-3 |
| **Form** | Refusal |
| **Checked** | `construction.throughout` |
| **Refused when** | `kind_absent_or_unregistered` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GS_3_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-3]
  form: refusal
  checked: construction.throughout
  refuses_when: kind_absent_or_unregistered
  title: "nothing exists that was not authorized"
  discharge:
    observational:
      admitted: gs_3_holds
      refused: [kind_absent_or_unregistered]
      mutation: skip_kind_absent_or_unregistered
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_GOVERNANCE_V0
    standard_revision: "06749db"
```
