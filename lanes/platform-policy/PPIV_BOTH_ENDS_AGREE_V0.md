# PPIV_BOTH_ENDS_AGREE_V0 — Both ends of a governing relation agree

identity: `platform::PPIV_BOTH_ENDS_AGREE_V0`

**Where both ends of a relation declare it, the two declarations agree. Construction refuses both
ends when they disagree.** It never prefers one side, takes the union or takes the overlap.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-2 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

A relation declared by one side only lets governance attach to a subject that never accounted for
it, or lets a subject decline governance by silence. Only refusal keeps a disagreement visible (`2a`
§3.2).

## How it refuses

Construction checks four pairs and refuses both ends of any pair that disagrees:

1. Each constitution lists exactly the invariants that name it.
2. The environment profile serves the platform profile that refers to it.
3. The registry names each kind contract for the kind in its `contract_for`.
4. Each kind contract's `governance_assertion` matches the vocabulary's entry for its kind.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The genesis closure as drafted | Construction admits it |
| **Refused, one-sided invariant** | An invariant that names `platform::PPCN_IDENTITY_V0`, which does not list it | Construction refuses both the invariant and the constitution |
| **Refused, profiles disagree** | An environment profile that serves a profile which refers to another environment profile | Construction refuses both profiles |
| **Refused, assertions disagree** | A kind contract saying `required` where the vocabulary says `genesis_may_omit` | Construction refuses the contract and the vocabulary |
| **Mutation** | We change construction to trust the subject's side alone | Construction now admits the refused cases. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_BOTH_ENDS_AGREE_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_BOTH_ENDS_AGREE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-2]
  form: refusal
  checked: construction.composition
  refuses_when: governing_relation_ends_disagree
  discharge:
    observational:
      admitted: both_ends_agree
      refused:
        - invariant_unlisted_by_its_constitution
        - profiles_name_different_partners
        - assertion_differs_from_vocabulary
      mutation: trust_the_subject_side_alone
      attribution: refusal_record_names_this_invariant
```
