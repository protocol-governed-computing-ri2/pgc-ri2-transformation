# PPIV_ID_15_V0 — A snapshot's identity comes from its content

identity: `platform::PPIV_ID_15_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for ID-15 in
`platform::PPCN_IDENTITY_V0`. Read ID-15 in part `4c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-15 |
| **Form** | Property |
| **Checked** | `sealing` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | acceptance: the sealed genesis |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ID_15_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-15]
  form: property
  checked: sealing
  gap: by_construction
  title: "a snapshot's identity comes from its content"
  proof: "acceptance: the sealed genesis"
  discharge:
    structural:
      absent: id_15_violation
  provenance:
    derived_from: platform::PPCN_IDENTITY_V0
    standard_revision: "06749db"
```
