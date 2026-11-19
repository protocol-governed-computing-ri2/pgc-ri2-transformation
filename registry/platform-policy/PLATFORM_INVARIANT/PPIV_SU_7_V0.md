# PPIV_SU_7_V0 — A superseded artifact leaves execution and stays in the record

identity: `platform::PPIV_SU_7_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SU-7 in
`platform::PPCN_SUPERSESSION_V0`. Read SU-7 in part `4e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-7 |
| **Form** | Property |
| **Checked** | `construction.projection` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SU_7_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-7]
  form: property
  checked: construction.projection
  gap: pending
  title: "a superseded artifact leaves execution and stays in the record"
  discharge:
    structural:
      absent: su_7_violation
  provenance:
    derived_from: platform::PPCN_SUPERSESSION_V0
    standard_revision: "06749db"
```
