# PPIV_IB_13_V0 — A request with no ingress contract is refused

identity: `platform::PPIV_IB_13_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for IB-13 in
`platform::PPCN_INTERACTION_BOUNDARY_V0`. Read IB-13 in part `5a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INTERACTION_BOUNDARY_V0` |
| **Requirement** | IB-13 |
| **Form** | Property |
| **Checked** | `execution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IB_13_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INTERACTION_BOUNDARY_V0
  requirement: [IB-13]
  form: property
  checked: execution
  gap: pending
  title: "a request with no ingress contract is refused"
  discharge:
    structural:
      absent: ib_13_violation
  provenance:
    derived_from: platform::PPCN_INTERACTION_BOUNDARY_V0
    standard_revision: "06749db"
```
