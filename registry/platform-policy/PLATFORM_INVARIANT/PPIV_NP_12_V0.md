# PPIV_NP_12_V0 — A profile decides every item its claims need

identity: `platform::PPIV_NP_12_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for NP-12 in
`platform::PPCN_PLATFORM_PROFILE_V0`. Read NP-12 in part `6a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PLATFORM_PROFILE_V0` |
| **Requirement** | NP-12 |
| **Form** | Property |
| **Checked** | `construction.declaration` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NP_12_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PLATFORM_PROFILE_V0
  requirement: [NP-12]
  form: property
  checked: construction.declaration
  gap: pending
  title: "a profile decides every item its claims need"
  discharge:
    structural:
      absent: np_12_violation
  provenance:
    derived_from: platform::PPCN_PLATFORM_PROFILE_V0
    standard_revision: "06749db"
```
