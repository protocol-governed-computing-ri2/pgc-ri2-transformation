# PPIV_SN_6_V0 — A snapshot says what it holds and what it claims

identity: `platform::PPIV_SN_6_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SN-6 in
`platform::PPCN_SNAPSHOT_V0`. Read SN-6 in part `3b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-6 |
| **Form** | Property |
| **Checked** | `sealing` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Derivational |
| **Proved by** | acceptance: the sealed genesis |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SN_6_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-6]
  form: property
  checked: sealing
  gap: by_construction
  title: "a snapshot says what it holds and what it claims"
  proof: "acceptance: the sealed genesis"
  discharge:
    derivational:
      rederive: sn_6_result
  provenance:
    derived_from: platform::PPCN_SNAPSHOT_V0
    standard_revision: "06749db"
```
