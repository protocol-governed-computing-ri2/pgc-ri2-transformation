# PPIV_SU_9_V0 — A supersession lists everything it invalidates

identity: `platform::PPIV_SU_9_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SU-9 in
`platform::PPCN_SUPERSESSION_V0`. Read SU-9 in part `4e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-9 |
| **Form** | Property |
| **Checked** | `construction.composition` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Derivational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SU_9_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-9]
  form: property
  checked: construction.composition
  gap: pending
  title: "a supersession lists everything it invalidates"
  discharge:
    derivational:
      rederive: su_9_result
  provenance:
    derived_from: platform::PPCN_SUPERSESSION_V0
    standard_revision: "06749db"
```
