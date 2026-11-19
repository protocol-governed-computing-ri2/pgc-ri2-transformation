# PPIV_ID_4_V0 — Each identity belongs to one artifact

identity: `platform::PPIV_ID_4_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for ID-4 in
`platform::PPCN_IDENTITY_V0`. Read ID-4 in part `4c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-4 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `two_candidates_declare_one_identity` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ID_4_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-4]
  form: refusal
  checked: construction.composition
  refuses_when: two_candidates_declare_one_identity
  title: "each identity belongs to one artifact"
  discharge:
    observational:
      admitted: id_4_holds
      refused: [two_candidates_declare_one_identity]
      mutation: skip_two_candidates_declare_one_identity
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_IDENTITY_V0
    standard_revision: "06749db"
```
