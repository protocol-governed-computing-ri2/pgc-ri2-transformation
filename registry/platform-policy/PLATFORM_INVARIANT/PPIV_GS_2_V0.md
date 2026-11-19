# PPIV_GS_2_V0 — Both ends of a governing relation agree

identity: `platform::PPIV_GS_2_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GS-2 in
`platform::PPCN_GOVERNANCE_V0`. Read GS-2 in part `2a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-2 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `governing_relation_ends_disagree` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GS_2_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-2]
  form: refusal
  checked: construction.composition
  refuses_when: governing_relation_ends_disagree
  title: "both ends of a governing relation agree"
  discharge:
    observational:
      admitted: gs_2_holds
      refused: [governing_relation_ends_disagree]
      mutation: skip_governing_relation_ends_disagree
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_GOVERNANCE_V0
    standard_revision: "06749db"
```
