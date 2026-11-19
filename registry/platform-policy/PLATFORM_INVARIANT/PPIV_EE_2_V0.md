# PPIV_EE_2_V0 — An environment constrains execution and governs nothing

identity: `platform::PPIV_EE_2_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EE-2 in
`platform::PPCN_ENVIRONMENT_PROFILE_V0`. Read EE-2 in part `6b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENVIRONMENT_PROFILE_V0` |
| **Requirement** | EE-2 |
| **Form** | Refusal |
| **Checked** | `construction.declaration` |
| **Refused when** | `declaration_field_not_defined_by_kind` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EE_2_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENVIRONMENT_PROFILE_V0
  requirement: [EE-2]
  form: refusal
  checked: construction.declaration
  refuses_when: declaration_field_not_defined_by_kind
  title: "an environment constrains execution and governs nothing"
  discharge:
    observational:
      admitted: ee_2_holds
      refused: [declaration_field_not_defined_by_kind]
      mutation: skip_declaration_field_not_defined_by_kind
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_ENVIRONMENT_PROFILE_V0
    standard_revision: "06749db"
```
