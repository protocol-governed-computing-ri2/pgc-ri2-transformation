# PPIV_ID_5_V0 — An amendment never changes what an artifact means

identity: `platform::PPIV_ID_5_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for ID-5 in
`platform::PPCN_IDENTITY_V0`. Read ID-5 in part `4c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-5 |
| **Form** | Refusal |
| **Checked** | `construction.admission` |
| **Refused when** | `identity_kept_while_canonical_form_changed` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ID_5_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-5]
  form: refusal
  checked: construction.admission
  refuses_when: identity_kept_while_canonical_form_changed
  title: "an amendment never changes what an artifact means"
  discharge:
    observational:
      admitted: id_5_holds
      refused: [identity_kept_while_canonical_form_changed]
      mutation: skip_identity_kept_while_canonical_form_changed
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_IDENTITY_V0
    standard_revision: "06749db"
```
