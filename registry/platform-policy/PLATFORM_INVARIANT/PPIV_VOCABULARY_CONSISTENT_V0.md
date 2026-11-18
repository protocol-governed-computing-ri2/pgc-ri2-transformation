# PPIV_VOCABULARY_CONSISTENT_V0 — The vocabulary and its registry agree

identity: `platform::PPIV_VOCABULARY_CONSISTENT_V0`

**Each kind appears once in the vocabulary and once in the registry. The registry names no kind the
vocabulary lacks. No two kinds share a name or a code, and each code starts with its lane's prefix.
Each contract the registry names declares that kind in `contract_for`.** Construction refuses a
vocabulary that breaks any of these.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-3, GS-2 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

Only the vocabulary admits a kind. A registry entry for a kind the vocabulary lacks would let a
registry, not the vocabulary, decide what exists. A contract and a registry that name each other
differently give two answers to which rules apply.

## How it refuses

Construction refuses the vocabulary. The record names each kind, code or contract that disagrees.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `platform::PPKV_V0` as drafted | Construction admits it |
| **Refused, registry invents a kind** | A registry entry for `platform_priority`, which the vocabulary lacks | Construction refuses it |
| **Refused, wrong prefix** | A platform policy kind with code `PBXX` | Construction refuses it |
| **Refused, ends disagree** | A registry entry naming a contract whose `contract_for` is another kind | Construction refuses it |
| **Mutation** | We change construction to take each kind's contract from the registry alone | Construction now admits the refused cases. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_VOCABULARY_CONSISTENT_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_VOCABULARY_CONSISTENT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-3, GS-2]
  form: refusal
  checked: construction.composition
  refuses_when: vocabulary_and_registry_disagree
  discharge:
    observational:
      admitted: vocabulary_and_registry_agree
      refused:
        - registry_kind_missing_from_vocabulary
        - code_with_wrong_lane_prefix
        - contract_names_another_kind
      mutation: trust_the_registry_alone
      attribution: refusal_record_names_this_invariant
```
