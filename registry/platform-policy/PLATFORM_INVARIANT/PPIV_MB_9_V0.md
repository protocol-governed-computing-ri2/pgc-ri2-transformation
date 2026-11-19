# PPIV_MB_9_V0 — The envelope names one listed kind

identity: `platform::PPIV_MB_9_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for MB-9 in
`platform::PPCN_MACHINE_BLOCK_V0`. Read MB-9 in part `2c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-9 |
| **Form** | Refusal |
| **Checked** | `construction.classification` |
| **Refused when** | `kind_absent_or_unregistered` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_MB_9_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-9]
  form: refusal
  checked: construction.classification
  refuses_when: kind_absent_or_unregistered
  title: "the envelope names one listed kind"
  discharge:
    observational:
      admitted: mb_9_holds
      refused: [kind_absent_or_unregistered]
      mutation: skip_kind_absent_or_unregistered
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_MACHINE_BLOCK_V0
    standard_revision: "06749db"
```
