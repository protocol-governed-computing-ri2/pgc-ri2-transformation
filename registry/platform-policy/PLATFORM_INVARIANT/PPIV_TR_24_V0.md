# PPIV_TR_24_V0 — Two readers of a rule set read one declaration

identity: `platform::PPIV_TR_24_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for TR-24 in
`platform::PPCN_GOVERNED_TRANSFORMATION_V0`. Read TR-24 in part `4d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-24 |
| **Form** | Property |
| **Checked** | `transformation` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_TR_24_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-24]
  form: property
  checked: transformation
  gap: pending
  title: "two readers of a rule set read one declaration"
  discharge:
    structural:
      absent: tr_24_violation
  provenance:
    derived_from: platform::PPCN_GOVERNED_TRANSFORMATION_V0
    standard_revision: "06749db"
```
