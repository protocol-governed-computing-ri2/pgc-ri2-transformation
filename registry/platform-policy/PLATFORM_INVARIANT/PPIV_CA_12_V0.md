# PPIV_CA_12_V0 — A rule refusal and a closure failure look different

identity: `platform::PPIV_CA_12_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CA-12 in
`platform::PPCN_CLOSURE_AUTHORITY_V0`. Read CA-12 in part `2e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-12 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | test to write |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CA_12_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-12]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "a rule refusal and a closure failure look different"
  proof: "test to write"
  discharge:
    structural:
      absent: ca_12_violation
  provenance:
    derived_from: platform::PPCN_CLOSURE_AUTHORITY_V0
    standard_revision: "06749db"
```
