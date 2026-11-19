# PPIV_EV_2_V0 — Evidence is written as the decision is made

identity: `platform::PPIV_EV_2_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EV-2 in
`platform::PPCN_EVIDENCE_V0`. Read EV-2 in part `3e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-2 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | parity: record checks |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EV_2_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-2]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "evidence is written as the decision is made"
  proof: "parity: record checks"
  discharge:
    structural:
      absent: ev_2_violation
  provenance:
    derived_from: platform::PPCN_EVIDENCE_V0
    standard_revision: "06749db"
```
