# PPIV_EV_19_V0 — The record classification meets the evidence floor

identity: `platform::PPIV_EV_19_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EV-19 in
`platform::PPCN_EVIDENCE_V0`. Read EV-19 in part `3e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-19 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `classification_misses_the_evidence_floor` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EV_19_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-19]
  form: refusal
  checked: construction.composition
  refuses_when: classification_misses_the_evidence_floor
  title: "the record classification meets the evidence floor"
  discharge:
    observational:
      admitted: ev_19_holds
      refused: [classification_misses_the_evidence_floor]
      mutation: skip_classification_misses_the_evidence_floor
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_EVIDENCE_V0
    standard_revision: "06749db"
```
