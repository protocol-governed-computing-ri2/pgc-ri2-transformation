# PPIV_DP_1_V0 — A domain never weakens the governance that reaches it

identity: `platform::PPIV_DP_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for DP-1 in
`platform::PPCN_DOMAIN_PROFILE_V0`. Read DP-1 in part `6c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_DOMAIN_PROFILE_V0` |
| **Requirement** | DP-1 |
| **Form** | Property |
| **Checked** | `construction.composition` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DP_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_DOMAIN_PROFILE_V0
  requirement: [DP-1]
  form: property
  checked: construction.composition
  gap: pending
  title: "a domain never weakens the governance that reaches it"
  discharge:
    structural:
      absent: dp_1_violation
  provenance:
    derived_from: platform::PPCN_DOMAIN_PROFILE_V0
    standard_revision: "06749db"
```
