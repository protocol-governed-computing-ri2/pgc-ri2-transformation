# PPIV_IN_15_V0 — Inspection is its own boundary

identity: `platform::PPIV_IN_15_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for IN-15 in
`platform::PPCN_INSPECTION_V0`. Read IN-15 in part `5b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-15 |
| **Form** | Refusal |
| **Checked** | `construction.declaration` |
| **Refused when** | `read_surface_reach_unstated` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IN_15_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-15]
  form: refusal
  checked: construction.declaration
  refuses_when: read_surface_reach_unstated
  title: "inspection is its own boundary"
  discharge:
    observational:
      admitted: in_15_holds
      refused: [read_surface_reach_unstated]
      mutation: skip_read_surface_reach_unstated
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_INSPECTION_V0
    standard_revision: "06749db"
```
