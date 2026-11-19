# PPIV_CA_3_V0 — Every authority comes from a declared act

identity: `platform::PPIV_CA_3_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CA-3 in
`platform::PPCN_CLOSURE_AUTHORITY_V0`. Read CA-3 in part `2e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-3 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `two_authorities_claim_one_decision` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CA_3_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-3]
  form: refusal
  checked: construction.composition
  refuses_when: two_authorities_claim_one_decision
  title: "every authority comes from a declared act"
  discharge:
    observational:
      admitted: ca_3_holds
      refused: [two_authorities_claim_one_decision]
      mutation: skip_two_authorities_claim_one_decision
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_CLOSURE_AUTHORITY_V0
    standard_revision: "06749db"
```
