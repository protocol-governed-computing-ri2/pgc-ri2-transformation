# PPIV_RT_6_V0 — Where the declarations are silent, the run refuses

identity: `platform::PPIV_RT_6_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for RT-6 in
`platform::PPCN_RUNTIME_V0`. Read RT-6 in part `3c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_RUNTIME_V0` |
| **Requirement** | RT-6 |
| **Form** | Property |
| **Checked** | `execution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RT_6_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_RUNTIME_V0
  requirement: [RT-6]
  form: property
  checked: execution
  gap: pending
  title: "where the declarations are silent, the run refuses"
  discharge:
    structural:
      absent: rt_6_violation
  provenance:
    derived_from: platform::PPCN_RUNTIME_V0
    standard_revision: "06749db"
```
