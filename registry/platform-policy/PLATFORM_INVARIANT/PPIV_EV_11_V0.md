# PPIV_EV_11_V0 — Construction adds no meaning and no authority

identity: `platform::PPIV_EV_11_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EV-11 in
`platform::PPCN_EVIDENCE_V0`. Read EV-11 in part `3e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-11 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Derivational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EV_11_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-11]
  form: property
  checked: construction.throughout
  gap: pending
  title: "construction adds no meaning and no authority"
  discharge:
    derivational:
      rederive: ev_11_result
  provenance:
    derived_from: platform::PPCN_EVIDENCE_V0
    standard_revision: "06749db"
```
