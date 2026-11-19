# PPIV_GO_9_V0 — An element's provenance is fixed when it comes to exist

identity: `platform::PPIV_GO_9_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GO-9 in
`platform::PPCN_ONTOLOGY_V0`. Read GO-9 in part `2b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-9 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GO_9_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-9]
  form: property
  checked: construction.throughout
  gap: pending
  title: "an element's provenance is fixed when it comes to exist"
  discharge:
    structural:
      absent: go_9_violation
  provenance:
    derived_from: platform::PPCN_ONTOLOGY_V0
    standard_revision: "06749db"
```
