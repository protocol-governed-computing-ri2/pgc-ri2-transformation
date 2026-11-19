# PPIV_CA_11_V0 — An artifact's authority governs its kind

identity: `platform::PPIV_CA_11_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CA-11 in
`platform::PPCN_CLOSURE_AUTHORITY_V0`. Read CA-11 in part `2e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-11 |
| **Form** | Refusal |
| **Checked** | `construction.classification` |
| **Refused when** | `authority_lacks_jurisdiction_over_subject` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CA_11_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-11]
  form: refusal
  checked: construction.classification
  refuses_when: authority_lacks_jurisdiction_over_subject
  title: "an artifact's authority governs its kind"
  discharge:
    observational:
      admitted: ca_11_holds
      refused: [authority_lacks_jurisdiction_over_subject]
      mutation: skip_authority_lacks_jurisdiction_over_subject
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_CLOSURE_AUTHORITY_V0
    standard_revision: "06749db"
```
