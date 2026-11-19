# PPIV_RT_5_V0 — A snapshot means the same on every agent

identity: `platform::PPIV_RT_5_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for RT-5 in
`platform::PPCN_RUNTIME_V0`. Read RT-5 in part `3c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_RUNTIME_V0` |
| **Requirement** | RT-5 |
| **Form** | Property |
| **Checked** | `execution` |
| **Refused when** | Nothing yet. A later activity or a later slice will refuse it |
| **Evidence** | Comparative |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RT_5_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_RUNTIME_V0
  requirement: [RT-5]
  form: property
  checked: execution
  gap: pending
  title: "a snapshot means the same on every agent"
  discharge:
    comparative:
      vary: rt_5_inputs
      unchanged: rt_5_consequences
  provenance:
    derived_from: platform::PPCN_RUNTIME_V0
    standard_revision: "06749db"
```
