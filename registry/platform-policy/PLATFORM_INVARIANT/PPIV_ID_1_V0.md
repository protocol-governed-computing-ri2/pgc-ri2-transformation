# PPIV_ID_1_V0 — Each artifact declares its own identity

identity: `platform::PPIV_ID_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for ID-1 in
`platform::PPCN_IDENTITY_V0`. Read ID-1 in part `4c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-1 |
| **Form** | Refusal |
| **Checked** | `construction.admission` |
| **Refused when** | `candidate_declares_no_identity` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ID_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-1]
  form: refusal
  checked: construction.admission
  refuses_when: candidate_declares_no_identity
  title: "each artifact declares its own identity"
  discharge:
    observational:
      admitted: id_1_holds
      refused: [candidate_declares_no_identity]
      mutation: skip_candidate_declares_no_identity
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_IDENTITY_V0
    standard_revision: "06749db"
```
