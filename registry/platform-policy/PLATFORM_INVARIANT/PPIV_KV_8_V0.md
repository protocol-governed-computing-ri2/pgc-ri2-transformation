# PPIV_KV_8_V0 — A new version needs a new meaning

identity: `platform::PPIV_KV_8_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for KV-8 in
`platform::PPCN_KIND_VOCABULARY_V0`. Read KV-8 in part `2d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-8 |
| **Form** | Refusal |
| **Checked** | `construction.admission` |
| **Refused when** | `version_raised_without_semantic_change` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_KV_8_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-8]
  form: refusal
  checked: construction.admission
  refuses_when: version_raised_without_semantic_change
  title: "a new version needs a new meaning"
  discharge:
    observational:
      admitted: kv_8_holds
      refused: [version_raised_without_semantic_change]
      mutation: skip_version_raised_without_semantic_change
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_KIND_VOCABULARY_V0
    standard_revision: "06749db"
```
