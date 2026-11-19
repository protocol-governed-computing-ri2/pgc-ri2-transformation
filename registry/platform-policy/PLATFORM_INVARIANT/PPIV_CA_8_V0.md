# PPIV_CA_8_V0 — Governance moves only by declaration

identity: `platform::PPIV_CA_8_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for CA-8 in
`platform::PPCN_CLOSURE_AUTHORITY_V0`. Read CA-8 in part `2e` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-8 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | parity: every case refiles |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CA_8_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-8]
  form: property
  checked: construction.throughout
  gap: by_construction
  title: "governance moves only by declaration"
  proof: "parity: every case refiles"
  discharge:
    structural:
      absent: ca_8_violation
  provenance:
    derived_from: platform::PPCN_CLOSURE_AUTHORITY_V0
    standard_revision: "06749db"
```
