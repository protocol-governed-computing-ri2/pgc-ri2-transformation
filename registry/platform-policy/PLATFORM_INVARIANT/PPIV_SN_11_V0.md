# PPIV_SN_11_V0 — A snapshot means the same on every agent

identity: `platform::PPIV_SN_11_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for SN-11 in
`platform::PPCN_SNAPSHOT_V0`. Read SN-11 in part `3b` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-11 |
| **Form** | Property |
| **Checked** | `execution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Comparative |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SN_11_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-11]
  form: property
  checked: execution
  gap: pending
  title: "a snapshot means the same on every agent"
  discharge:
    comparative:
      vary: sn_11_inputs
      unchanged: sn_11_consequences
  provenance:
    derived_from: platform::PPCN_SNAPSHOT_V0
    standard_revision: "06749db"
```
