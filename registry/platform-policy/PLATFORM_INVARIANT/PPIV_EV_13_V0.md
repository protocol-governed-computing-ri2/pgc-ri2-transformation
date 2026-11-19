# PPIV_EV_13_V0 — Evidence, attestation and provenance grant nothing

identity: `platform::PPIV_EV_13_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EV-13 in
`platform::PPCN_EVIDENCE_V0`. Read EV-13 in part `3e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-13 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EV_13_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-13]
  form: property
  checked: construction.throughout
  gap: pending
  title: "evidence, attestation and provenance grant nothing"
  discharge:
    structural:
      absent: ev_13_violation
  provenance:
    derived_from: platform::PPCN_EVIDENCE_V0
    standard_revision: "06749db"
```
