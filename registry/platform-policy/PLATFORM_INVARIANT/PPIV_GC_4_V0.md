# PPIV_GC_4_V0 — Construction considers only what the proposal lists

identity: `platform::PPIV_GC_4_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GC-4 in
`platform::PPCN_CONSTRUCTION_V0`. Read GC-4 in part `4a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-4 |
| **Form** | Refusal |
| **Checked** | `construction.admission` |
| **Refused when** | `candidate_differs_from_proposal` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GC_4_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-4]
  form: refusal
  checked: construction.admission
  refuses_when: candidate_differs_from_proposal
  title: "construction considers only what the proposal lists"
  discharge:
    observational:
      admitted: gc_4_holds
      refused: [candidate_differs_from_proposal]
      mutation: skip_candidate_differs_from_proposal
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_CONSTRUCTION_V0
    standard_revision: "06749db"
```
