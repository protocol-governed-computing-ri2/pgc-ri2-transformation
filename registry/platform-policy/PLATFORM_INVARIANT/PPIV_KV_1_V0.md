# PPIV_KV_1_V0 — The profile names the vocabulary

identity: `platform::PPIV_KV_1_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for KV-1 in
`platform::PPCN_KIND_VOCABULARY_V0`. Read KV-1 in part `2d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-1 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `vocabulary_not_named_by_profile` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_KV_1_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-1]
  form: refusal
  checked: construction.composition
  refuses_when: vocabulary_not_named_by_profile
  title: "the profile names the vocabulary"
  discharge:
    observational:
      admitted: kv_1_holds
      refused: [vocabulary_not_named_by_profile]
      mutation: skip_vocabulary_not_named_by_profile
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_KIND_VOCABULARY_V0
    standard_revision: "06749db"
```
