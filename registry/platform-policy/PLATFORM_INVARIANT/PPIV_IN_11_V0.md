# PPIV_IN_11_V0 — The system can answer what it contains, governs, determined and is

identity: `platform::PPIV_IN_11_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for IN-11 in
`platform::PPCN_INSPECTION_V0`. Read IN-11 in part `5b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-11 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `read_surface_leaves_a_question_unanswered` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IN_11_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-11]
  form: refusal
  checked: construction.composition
  refuses_when: read_surface_leaves_a_question_unanswered
  title: "the system can answer what it contains, governs, determined and is"
  discharge:
    observational:
      admitted: in_11_holds
      refused: [read_surface_leaves_a_question_unanswered]
      mutation: skip_read_surface_leaves_a_question_unanswered
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_INSPECTION_V0
    standard_revision: "06749db"
```
