# PPIV_MB_11_V0 — The declaration fits its kind contract

identity: `platform::PPIV_MB_11_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for MB-11 in
`platform::PPCN_MACHINE_BLOCK_V0`. Read MB-11 in part `2c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-11 |
| **Form** | Refusal |
| **Checked** | `construction.declaration` |
| **Refused when** | `declaration_field_not_defined_by_kind` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_MB_11_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-11]
  form: refusal
  checked: construction.declaration
  refuses_when: declaration_field_not_defined_by_kind
  title: "the declaration fits its kind contract"
  discharge:
    observational:
      admitted: mb_11_holds
      refused: [declaration_field_not_defined_by_kind]
      mutation: skip_declaration_field_not_defined_by_kind
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_MACHINE_BLOCK_V0
    standard_revision: "06749db"
```
