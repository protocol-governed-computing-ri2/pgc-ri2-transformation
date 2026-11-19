# PPIV_RT_4_V0 — A sealed snapshot never changes

identity: `platform::PPIV_RT_4_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for RT-4 in
`platform::PPCN_RUNTIME_V0`. Read RT-4 in part `3c` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_RUNTIME_V0` |
| **Requirement** | RT-4 |
| **Form** | Property |
| **Checked** | `sealing` |
| **Refused when** | No condition. Construction's own code makes it hold, and a test of construction proves it |
| **Evidence** | Structural |
| **Proved by** | none needed |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RT_4_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_RUNTIME_V0
  requirement: [RT-4]
  form: property
  checked: sealing
  gap: by_construction
  title: "a sealed snapshot never changes"
  proof: "none needed"
  discharge:
    structural:
      absent: rt_4_violation
  provenance:
    derived_from: platform::PPCN_RUNTIME_V0
    standard_revision: "06749db"
```
