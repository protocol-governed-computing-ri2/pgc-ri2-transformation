# PPIV_MB_10_V0 — A kind that must name its governance always does

identity: `platform::PPIV_MB_10_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for MB-10 in
`platform::PPCN_MACHINE_BLOCK_V0`. Read MB-10 in part `2c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-10 |
| **Form** | Refusal |
| **Checked** | `construction.classification` |
| **Refused when** | `governance_assertion_missing_where_kind_requires` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_MB_10_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-10]
  form: refusal
  checked: construction.classification
  refuses_when: governance_assertion_missing_where_kind_requires
  title: "a kind that must name its governance always does"
  discharge:
    observational:
      admitted: mb_10_holds
      refused: [governance_assertion_missing_where_kind_requires]
      mutation: skip_governance_assertion_missing_where_kind_requires
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_MACHINE_BLOCK_V0
    standard_revision: "06749db"
```
