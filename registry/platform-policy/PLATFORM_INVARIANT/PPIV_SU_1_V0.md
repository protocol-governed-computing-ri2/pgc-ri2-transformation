# PPIV_SU_1_V0 — Supersession never moves a reference

identity: `platform::PPIV_SU_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SU-1 in
`platform::PPCN_SUPERSESSION_V0`. Read SU-1 in part `4e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-1 |
| **Form** | Refusal |
| **Checked** | `construction.throughout` |
| **Refused when** | `reference_to_superseded_identity` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SU_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-1]
  form: refusal
  checked: construction.throughout
  refuses_when: reference_to_superseded_identity
  title: "supersession never moves a reference"
  discharge:
    observational:
      admitted: su_1_holds
      refused: [reference_to_superseded_identity]
      mutation: skip_reference_to_superseded_identity
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_SUPERSESSION_V0
    standard_revision: "06749db"
```
