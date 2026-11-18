# PPIV_KV_9_V0 — No kind is required

identity: `platform::PPIV_KV_9_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for KV-9 in
`platform::PPCN_KIND_VOCABULARY_V0`. Read KV-9 in part `2d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-9 |
| **Form** | Property |
| **Checked** | `construction.throughout` |
| **Refused when** | Nothing. The requirement binds the standard, not a platform |
| **Evidence** | Structural |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_KV_9_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-9]
  form: property
  checked: construction.throughout
  gap: not_platform
  title: "no kind is required"
  discharge:
    structural:
      absent: kv_9_violation
  provenance:
    derived_from: platform::PPCN_KIND_VOCABULARY_V0
    standard_revision: "06749db"
```
