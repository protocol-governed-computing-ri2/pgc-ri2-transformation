# PPIV_GO_10_V0 — Authority, ownership, scope and concern stay apart

identity: `platform::PPIV_GO_10_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GO-10 in
`platform::PPCN_ONTOLOGY_V0`. Read GO-10 in part `2b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-10 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | none needed |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GO_10_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-10]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "authority, ownership, scope and concern stay apart"
  proof: "none needed"
  discharge:
    structural:
      absent: go_10_violation
  provenance:
    derived_from: platform::PPCN_ONTOLOGY_V0
    standard_revision: "06749db"
```
