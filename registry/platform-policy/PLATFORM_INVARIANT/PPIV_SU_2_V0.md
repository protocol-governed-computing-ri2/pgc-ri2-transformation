# PPIV_SU_2_V0 — Supersession never moves a reference

identity: `platform::PPIV_SU_2_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SU-2 in
`platform::PPCN_SUPERSESSION_V0`. Read SU-2 in part `4e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-2 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | none needed |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SU_2_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-2]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "supersession never moves a reference"
  proof: "none needed"
  discharge:
    structural:
      absent: su_2_violation
  provenance:
    derived_from: platform::PPCN_SUPERSESSION_V0
    standard_revision: "06749db"
```
