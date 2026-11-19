# PPIV_GO_4_V0 — Relationships never change a category

identity: `platform::PPIV_GO_4_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GO-4 in
`platform::PPCN_ONTOLOGY_V0`. Read GO-4 in part `2b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-4 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | none needed |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GO_4_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-4]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "relationships never change a category"
  proof: "none needed"
  discharge:
    structural:
      absent: go_4_violation
  provenance:
    derived_from: platform::PPCN_ONTOLOGY_V0
    standard_revision: "06749db"
```
