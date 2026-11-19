# PPIV_ID_6_V0 — Identities carry no order

identity: `platform::PPIV_ID_6_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for ID-6 in
`platform::PPCN_IDENTITY_V0`. Read ID-6 in part `4c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-6 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | none needed |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ID_6_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-6]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "identities carry no order"
  proof: "none needed"
  discharge:
    structural:
      absent: id_6_violation
  provenance:
    derived_from: platform::PPCN_IDENTITY_V0
    standard_revision: "06749db"
```
