# PPIV_DP_3_V0 — A domain becomes an authority only by the authority test

identity: `platform::PPIV_DP_3_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for DP-3 in
`platform::PPCN_DOMAIN_PROFILE_V0`. Read DP-3 in part `6c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_DOMAIN_PROFILE_V0` |
| **Requirement** | DP-3 |
| **Form** | Property |
| **Checked** | `construction.composition` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DP_3_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_DOMAIN_PROFILE_V0
  requirement: [DP-3]
  form: property
  checked: construction.composition
  gap: pending
  title: "a domain becomes an authority only by the authority test"
  discharge:
    structural:
      absent: dp_3_violation
  provenance:
    derived_from: platform::PPCN_DOMAIN_PROFILE_V0
    standard_revision: "06749db"
```
