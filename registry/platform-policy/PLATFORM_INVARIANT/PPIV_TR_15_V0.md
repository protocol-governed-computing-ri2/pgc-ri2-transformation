# PPIV_TR_15_V0 — A transformation is judged against a frozen baseline

identity: `platform::PPIV_TR_15_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for TR-15 in
`platform::PPCN_GOVERNED_TRANSFORMATION_V0`. Read TR-15 in part `4d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-15 |
| **Form** | Property |
| **Checked** | `transformation` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_TR_15_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-15]
  form: property
  checked: transformation
  gap: pending
  title: "a transformation is judged against a frozen baseline"
  discharge:
    structural:
      absent: tr_15_violation
  provenance:
    derived_from: platform::PPCN_GOVERNED_TRANSFORMATION_V0
    standard_revision: "06749db"
```
