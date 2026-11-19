# PPIV_EX_9_V0 — Only a store's owner writes it

identity: `platform::PPIV_EX_9_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for EX-9 in
`platform::PPCN_EXECUTION_V0`. Read EX-9 in part `3a` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EXECUTION_V0` |
| **Requirement** | EX-9 |
| **Form** | Property |
| **Checked** | `execution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EX_9_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EXECUTION_V0
  requirement: [EX-9]
  form: property
  checked: execution
  gap: pending
  title: "only a store's owner writes it"
  discharge:
    structural:
      absent: ex_9_violation
  provenance:
    derived_from: platform::PPCN_EXECUTION_V0
    standard_revision: "06749db"
```
