# PPIV_CP_7_V0 — A transform never reaches an effect

identity: `platform::PPIV_CP_7_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CP-7 in
`platform::PPCN_CAPABILITY_V0`. Read CP-7 in part `3d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-7 |
| **Form** | Refusal |
| **Checked** | `construction.declaration` |
| **Refused when** | `transform_reaches_an_effecting_capability` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CP_7_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-7]
  form: refusal
  checked: construction.declaration
  refuses_when: transform_reaches_an_effecting_capability
  title: "a transform never reaches an effect"
  discharge:
    observational:
      admitted: cp_7_holds
      refused: [transform_reaches_an_effecting_capability]
      mutation: skip_transform_reaches_an_effecting_capability
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_CAPABILITY_V0
    standard_revision: "06749db"
```
