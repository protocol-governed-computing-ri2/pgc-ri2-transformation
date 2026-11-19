# PPIV_CP_11_V0 — Only normative elements govern

identity: `platform::PPIV_CP_11_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CP-11 in
`platform::PPCN_CAPABILITY_V0`. Read CP-11 in part `3d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-11 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `governed_by_names_an_element_without_authority` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CP_11_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-11]
  form: refusal
  checked: construction.composition
  refuses_when: governed_by_names_an_element_without_authority
  title: "only normative elements govern"
  discharge:
    observational:
      admitted: cp_11_holds
      refused: [governed_by_names_an_element_without_authority]
      mutation: skip_governed_by_names_an_element_without_authority
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_CAPABILITY_V0
    standard_revision: "06749db"
```
