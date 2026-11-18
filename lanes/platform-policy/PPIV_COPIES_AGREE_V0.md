# PPIV_COPIES_AGREE_V0 — Every copy of one artifact matches

identity: `platform::PPIV_COPIES_AGREE_V0`

**When a composition places one artifact in several regions, every copy matches. Construction
compares the copies and refuses the composition if any differ.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-12 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole set of candidates |
| **Accepted by** | The platform architect |

## Why

Two copies that differ are two different artifacts under one name. Each region would then follow
slightly different rules, while the evidence claims they follow the same ones.

## How it refuses

Construction refuses the whole composition. The record names the identity and each region whose copy
differs.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | Two regions that carry identical copies of `platform::PPKV_V0` | Construction admits the composition |
| **Refused** | Two regions whose copies of `platform::PPKV_V0` differ in one registry entry | Construction refuses it. The record names `platform::PPKV_V0` and both regions |
| **Mutation** | We change construction to compare identities only, not content | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_COPIES_AGREE_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_COPIES_AGREE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-12]
  form: refusal
  checked: construction.composition
  refuses_when: copies_of_one_identity_differ
  discharge:
    observational:
      admitted: identical_copies_in_two_regions
      refused:
        - copies_differ_between_regions
      mutation: compare_identity_only
      attribution: refusal_record_names_this_invariant
```
