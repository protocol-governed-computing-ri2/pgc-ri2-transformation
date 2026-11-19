# PPIV_GS_1_V0 — A governing relation exists only by declaration

identity: `platform::PPIV_GS_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GS-1 in
`platform::PPCN_GOVERNANCE_V0`. Read GS-1 in part `2a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-1 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | parity: governed by an operational artifact |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GS_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-1]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "a governing relation exists only by declaration"
  proof: "parity: governed by an operational artifact"
  discharge:
    structural:
      absent: gs_1_violation
  provenance:
    derived_from: platform::PPCN_GOVERNANCE_V0
    standard_revision: "06749db"
```
