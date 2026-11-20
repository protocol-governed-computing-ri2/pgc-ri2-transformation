# PPIV_DP_7_V0 — A write across a domain boundary needs the store's governance

identity: `platform::PPIV_DP_7_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for DP-7 in
`platform::PPCN_DOMAIN_PROFILE_V0`. Read DP-7 in part `6c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_DOMAIN_PROFILE_V0` |
| **Requirement** | DP-7 |
| **Form** | Property |
| **Checked** | `construction.composition` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DP_7_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_DOMAIN_PROFILE_V0
  requirement: [DP-7]
  form: property
  checked: construction.composition
  gap: pending
  title: "a write across a domain boundary needs the store's governance"
  discharge:
    structural:
      absent: dp_7_violation
  provenance:
    derived_from: platform::PPCN_DOMAIN_PROFILE_V0
    standard_revision: "06749db"
```
