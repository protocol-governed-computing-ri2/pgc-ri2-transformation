# PPIV_KV_5_V0 — No kind read from a name or place

identity: `platform::PPIV_KV_5_V0`

`tools/derive_assertions.py` wrote this invariant from the decision for KV-5 in
`platform::PPCN_KIND_VOCABULARY_V0`. Read KV-5 in part `2d` of the standard, at revision
`06749db`. The requirement governs. Nobody edits this file.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-5 |
| **Form** | Refusal |
| **Checked** | `construction.classification` |
| **Refused when** | `kind_absent_or_unregistered` |
| **Evidence** | Observational |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_KV_5_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-5]
  form: refusal
  checked: construction.classification
  refuses_when: kind_absent_or_unregistered
  title: "no kind read from a name or place"
  discharge:
    observational:
      admitted: kv_5_holds
      refused: [kind_absent_or_unregistered]
      mutation: skip_kind_absent_or_unregistered
      attribution: refusal_record_names_this_invariant
  provenance:
    derived_from: platform::PPCN_KIND_VOCABULARY_V0
    standard_revision: "06749db"
```
