# PPIV_MB_7_V0 — A namespace names, and grants nothing

identity: `platform::PPIV_MB_7_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for MB-7 in
`platform::PPCN_MACHINE_BLOCK_V0`. Read MB-7 in part `2c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-7 |
| **Form** | Refusal |
| **Checked** | `construction.throughout` |
| **Refused when** | `envelope_field_missing_or_unlisted` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_MB_7_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-7]
  form: refusal
  checked: construction.throughout
  refuses_when: envelope_field_missing_or_unlisted
  title: "a namespace names, and grants nothing"
  discharge:
    observational:
      admitted: mb_7_holds
      refused: [envelope_field_missing_or_unlisted]
      mutation: skip_envelope_field_missing_or_unlisted
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_MACHINE_BLOCK_V0
    standard_revision: "06749db"
```
