# PPIV_NP_6_V0 — A profile's own obligations are enforced

identity: `platform::PPIV_NP_6_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for NP-6 in
`platform::PPCN_PLATFORM_PROFILE_V0`. Read NP-6 in part `6a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PLATFORM_PROFILE_V0` |
| **Requirement** | NP-6 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `placement_role_outside_environment` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NP_6_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PLATFORM_PROFILE_V0
  requirement: [NP-6]
  form: refusal
  checked: construction.composition
  refuses_when: placement_role_outside_environment
  title: "a profile's own obligations are enforced"
  discharge:
    observational:
      admitted: np_6_holds
      refused: [placement_role_outside_environment]
      mutation: skip_placement_role_outside_environment
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_PLATFORM_PROFILE_V0
    standard_revision: "06749db"
```
