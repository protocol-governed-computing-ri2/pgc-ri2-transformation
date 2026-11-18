# PPIV_KV_4_V0 — One kind name per machine block

identity: `platform::PPIV_KV_4_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for KV-4 in
`platform::PPCN_KIND_VOCABULARY_V0`. Read KV-4 in part `2d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-4 |
| **Form** | Refusal |
| **Checked** | `construction.classification` |
| **Refused when** | `kind_absent_or_unregistered` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_KV_4_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-4]
  form: refusal
  checked: construction.classification
  refuses_when: kind_absent_or_unregistered
  title: "one kind name per machine block"
  discharge:
    observational:
      admitted: kv_4_holds
      refused: [kind_absent_or_unregistered]
      mutation: skip_kind_absent_or_unregistered
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_KIND_VOCABULARY_V0
    standard_revision: "06749db"
```
