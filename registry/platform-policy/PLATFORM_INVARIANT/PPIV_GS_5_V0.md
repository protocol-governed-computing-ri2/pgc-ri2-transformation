# PPIV_GS_5_V0 — Every governing element is an ordinary, governed artifact

identity: `platform::PPIV_GS_5_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GS-5 in
`platform::PPCN_GOVERNANCE_V0`. Read GS-5 in part `2a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-5 |
| **Form** | Refusal |
| **Checked** | `construction.throughout` |
| **Refused when** | `reference_has_no_exact_match_in_index` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GS_5_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-5]
  form: refusal
  checked: construction.throughout
  refuses_when: reference_has_no_exact_match_in_index
  title: "every governing element is an ordinary, governed artifact"
  discharge:
    observational:
      admitted: gs_5_holds
      refused: [reference_has_no_exact_match_in_index]
      mutation: skip_reference_has_no_exact_match_in_index
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_GOVERNANCE_V0
    standard_revision: "06749db"
```
