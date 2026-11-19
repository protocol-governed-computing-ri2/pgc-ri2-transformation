# PPIV_MB_5_V0 — The envelope holds exactly its listed fields

identity: `platform::PPIV_MB_5_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for MB-5 in
`platform::PPCN_MACHINE_BLOCK_V0`. Read MB-5 in part `2c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-5 |
| **Form** | Refusal |
| **Checked** | `construction.reading` |
| **Refused when** | `envelope_field_missing_or_unlisted` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_MB_5_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-5]
  form: refusal
  checked: construction.reading
  refuses_when: envelope_field_missing_or_unlisted
  title: "the envelope holds exactly its listed fields"
  discharge:
    observational:
      admitted: mb_5_holds
      refused: [envelope_field_missing_or_unlisted]
      mutation: skip_envelope_field_missing_or_unlisted
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_MACHINE_BLOCK_V0
    standard_revision: "06749db"
```
