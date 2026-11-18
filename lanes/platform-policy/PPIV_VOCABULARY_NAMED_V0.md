# PPIV_VOCABULARY_NAMED_V0 — The profile names the one vocabulary in force

identity: `platform::PPIV_VOCABULARY_NAMED_V0`

**The claimed profile names the kind vocabulary the platform runs under, in
`refers_to.kind_vocabulary`. Construction reads the vocabulary from there, and refuses any other
vocabulary in the closure.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-1 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

If construction found its vocabulary by a fixed name or by searching, the vocabulary would be
whatever the code expected, not what the profile declared. Two vocabularies in one closure would
give two answers to which kinds exist.

## How it refuses

Construction refuses each vocabulary the profile does not name. The record names it and the one the
profile names.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A closure whose only vocabulary is `platform::PPKV_V0`, the one the profile names | Construction admits it |
| **Refused** | The same closure with a second vocabulary, `platform::PPKV_V1`, that the profile does not name | Construction refuses `PPKV_V1`. The record names both vocabularies |
| **Mutation** | We change construction to read every vocabulary it finds in the closure | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_VOCABULARY_NAMED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_VOCABULARY_NAMED_V0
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
  discharge:
    observational:
      admitted: one_vocabulary_named_by_the_profile
      refused:
        - second_vocabulary_in_the_closure
      mutation: read_every_vocabulary_found
      attribution: refusal_record_names_this_invariant
```
