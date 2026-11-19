# PPIV_MB_1_V0 — Each artifact has one machine block, and only the block counts

identity: `platform::PPIV_MB_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for MB-1 in
`platform::PPCN_MACHINE_BLOCK_V0`. Read MB-1 in part `2c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-1 |
| **Form** | Refusal |
| **Checked** | `construction.reading` |
| **Refused when** | `candidate_has_no_block_or_more_than_one` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_MB_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-1]
  form: refusal
  checked: construction.reading
  refuses_when: candidate_has_no_block_or_more_than_one
  title: "each artifact has one machine block, and only the block counts"
  discharge:
    observational:
      admitted: mb_1_holds
      refused: [candidate_has_no_block_or_more_than_one]
      mutation: skip_candidate_has_no_block_or_more_than_one
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_MACHINE_BLOCK_V0
    standard_revision: "06749db"
```
