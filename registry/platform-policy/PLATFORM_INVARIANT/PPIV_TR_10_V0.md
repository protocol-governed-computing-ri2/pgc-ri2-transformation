# PPIV_TR_10_V0 — Human content enters once and survives both ways

identity: `platform::PPIV_TR_10_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for TR-10 in
`platform::PPCN_GOVERNED_TRANSFORMATION_V0`. Read TR-10 in part `4d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-10 |
| **Form** | Property |
| **Checked** | `transformation` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Comparative |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_TR_10_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-10]
  form: property
  checked: transformation
  gap: pending
  title: "human content enters once and survives both ways"
  discharge:
    comparative:
      vary: tr_10_inputs
      unchanged: tr_10_consequences
  provenance:
    derived_from: platform::PPCN_GOVERNED_TRANSFORMATION_V0
    standard_revision: "06749db"
```
