# PPIV_KV_3_V0 — Only the vocabulary admits a kind

identity: `platform::PPIV_KV_3_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for KV-3 in
`platform::PPCN_KIND_VOCABULARY_V0`. Read KV-3 in part `2d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-3 |
| **Form** | Refusal |
| **Checked** | `construction.composition` |
| **Refused when** | `vocabulary_and_registry_disagree` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_KV_3_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-3]
  form: refusal
  checked: construction.composition
  refuses_when: vocabulary_and_registry_disagree
  title: "only the vocabulary admits a kind"
  discharge:
    observational:
      admitted: kv_3_holds
      refused: [vocabulary_and_registry_disagree]
      mutation: skip_vocabulary_and_registry_disagree
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_KIND_VOCABULARY_V0
    standard_revision: "06749db"
```
