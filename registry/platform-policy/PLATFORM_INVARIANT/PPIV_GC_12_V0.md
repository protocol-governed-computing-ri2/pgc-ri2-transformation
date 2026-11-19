# PPIV_GC_12_V0 — Every copy of one artifact matches

identity: `platform::PPIV_GC_12_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GC-12 in
`platform::PPCN_CONSTRUCTION_V0`. Read GC-12 in part `4a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-12 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `two_candidates_declare_one_identity` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GC_12_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-12]
  form: refusal
  checked: construction.composition
  refuses_when: two_candidates_declare_one_identity
  title: "every copy of one artifact matches"
  discharge:
    observational:
      admitted: gc_12_holds
      refused: [two_candidates_declare_one_identity]
      mutation: skip_two_candidates_declare_one_identity
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_CONSTRUCTION_V0
    standard_revision: "06749db"
```
