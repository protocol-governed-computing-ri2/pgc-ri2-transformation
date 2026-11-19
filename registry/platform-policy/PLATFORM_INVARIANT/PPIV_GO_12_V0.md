# PPIV_GO_12_V0 — Adding a kind leaves the machine block alone

identity: `platform::PPIV_GO_12_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for GO-12 in
`platform::PPCN_ONTOLOGY_V0`. Read GO-12 in part `2b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-12 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | experiment B |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GO_12_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-12]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "adding a kind leaves the machine block alone"
  proof: "experiment B"
  discharge:
    structural:
      absent: go_12_violation
  provenance:
    derived_from: platform::PPCN_ONTOLOGY_V0
    standard_revision: "06749db"
```
