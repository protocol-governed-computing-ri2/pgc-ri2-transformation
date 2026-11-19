# PPIV_GO_1_V0 — Every kind declares one category and its provenance

identity: `platform::PPIV_GO_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GO-1 in
`platform::PPCN_ONTOLOGY_V0`. Read GO-1 in part `2b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-1 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GO_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-1]
  form: property
  checked: construction.throughout
  gap: pending
  title: "every kind declares one category and its provenance"
  discharge:
    structural:
      absent: go_1_violation
  provenance:
    derived_from: platform::PPCN_ONTOLOGY_V0
    standard_revision: "06749db"
```
