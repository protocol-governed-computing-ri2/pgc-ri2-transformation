# PPIV_SU_10_V0 — A superseded profile leaves past claims as they were

identity: `platform::PPIV_SU_10_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SU-10 in
`platform::PPCN_SUPERSESSION_V0`. Read SU-10 in part `4e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-10 |
| **Form** | Property |
| **Checked** | `acceptance` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SU_10_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-10]
  form: property
  checked: acceptance
  gap: pending
  title: "a superseded profile leaves past claims as they were"
  discharge:
    structural:
      absent: su_10_violation
  provenance:
    derived_from: platform::PPCN_SUPERSESSION_V0
    standard_revision: "06749db"
```
