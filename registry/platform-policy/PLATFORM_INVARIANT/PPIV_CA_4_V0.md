# PPIV_CA_4_V0 — The profile's authority is not the platform's

identity: `platform::PPIV_CA_4_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CA-4 in
`platform::PPCN_CLOSURE_AUTHORITY_V0`. Read CA-4 in part `2e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-4 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `profile_authority_governs_its_own_subjects` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CA_4_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-4]
  form: refusal
  checked: construction.composition
  refuses_when: profile_authority_governs_its_own_subjects
  title: "the profile's authority is not the platform's"
  discharge:
    observational:
      admitted: ca_4_holds
      refused: [profile_authority_governs_its_own_subjects]
      mutation: skip_profile_authority_governs_its_own_subjects
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_CLOSURE_AUTHORITY_V0
    standard_revision: "06749db"
```
