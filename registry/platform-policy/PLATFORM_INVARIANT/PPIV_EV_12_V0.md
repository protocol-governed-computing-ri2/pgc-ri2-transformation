# PPIV_EV_12_V0 — Every produced element names its source

identity: `platform::PPIV_EV_12_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EV-12 in
`platform::PPCN_EVIDENCE_V0`. Read EV-12 in part `3e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-12 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Derivational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EV_12_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-12]
  form: property
  checked: construction.throughout
  gap: pending
  title: "every produced element names its source"
  discharge:
    derivational:
      rederive: ev_12_result
  provenance:
    derived_from: platform::PPCN_EVIDENCE_V0
    standard_revision: "06749db"
```
