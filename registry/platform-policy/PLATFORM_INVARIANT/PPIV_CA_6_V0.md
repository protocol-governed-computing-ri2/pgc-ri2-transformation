# PPIV_CA_6_V0 — Authority, ownership, scope and concern stay apart

identity: `platform::PPIV_CA_6_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CA-6 in
`platform::PPCN_CLOSURE_AUTHORITY_V0`. Read CA-6 in part `2e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-6 |
| **Form** | Refusal |
| **Checked** | `construction.throughout` |
| **Refused when** | `authority_not_constituted` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CA_6_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-6]
  form: refusal
  checked: construction.throughout
  refuses_when: authority_not_constituted
  title: "authority, ownership, scope and concern stay apart"
  discharge:
    observational:
      admitted: ca_6_holds
      refused: [authority_not_constituted]
      mutation: skip_authority_not_constituted
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_CLOSURE_AUTHORITY_V0
    standard_revision: "06749db"
```
