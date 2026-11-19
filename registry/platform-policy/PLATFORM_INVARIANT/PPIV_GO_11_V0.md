# PPIV_GO_11_V0 — A namespace names, and grants nothing

identity: `platform::PPIV_GO_11_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GO-11 in
`platform::PPCN_ONTOLOGY_V0`. Read GO-11 in part `2b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-11 |
| **Form** | Refusal |
| **Checked** | `construction.throughout` |
| **Refused when** | `envelope_field_missing_or_unlisted` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GO_11_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-11]
  form: refusal
  checked: construction.throughout
  refuses_when: envelope_field_missing_or_unlisted
  title: "a namespace names, and grants nothing"
  discharge:
    observational:
      admitted: go_11_holds
      refused: [envelope_field_missing_or_unlisted]
      mutation: skip_envelope_field_missing_or_unlisted
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_ONTOLOGY_V0
    standard_revision: "06749db"
```
