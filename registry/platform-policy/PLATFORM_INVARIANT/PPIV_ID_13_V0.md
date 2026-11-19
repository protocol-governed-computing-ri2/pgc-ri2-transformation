# PPIV_ID_13_V0 — Each reference matches one identity exactly

identity: `platform::PPIV_ID_13_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for ID-13 in
`platform::PPCN_IDENTITY_V0`. Read ID-13 in part `4c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-13 |
| **Form** | Refusal |
| **Checked** | `construction.resolution` |
| **Refused when** | `reference_has_no_exact_match_in_index` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ID_13_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-13]
  form: refusal
  checked: construction.resolution
  refuses_when: reference_has_no_exact_match_in_index
  title: "each reference matches one identity exactly"
  discharge:
    observational:
      admitted: id_13_holds
      refused: [reference_has_no_exact_match_in_index]
      mutation: skip_reference_has_no_exact_match_in_index
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_IDENTITY_V0
    standard_revision: "06749db"
```
