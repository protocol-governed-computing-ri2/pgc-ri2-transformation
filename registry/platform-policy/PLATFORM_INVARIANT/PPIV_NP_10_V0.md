# PPIV_NP_10_V0 — A derived profile names its base and narrows it

identity: `platform::PPIV_NP_10_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for NP-10 in
`platform::PPCN_PLATFORM_PROFILE_V0`. Read NP-10 in part `6a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PLATFORM_PROFILE_V0` |
| **Requirement** | NP-10 |
| **Form** | Property |
| **Checked** | `construction.declaration` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NP_10_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PLATFORM_PROFILE_V0
  requirement: [NP-10]
  form: property
  checked: construction.declaration
  gap: pending
  title: "a derived profile names its base and narrows it"
  discharge:
    structural:
      absent: np_10_violation
  provenance:
    derived_from: platform::PPCN_PLATFORM_PROFILE_V0
    standard_revision: "06749db"
```
