# PPIV_CATEGORY_CONTRACT_KEPT_V0 — An artifact refers only where its category allows

identity: `platform::PPIV_CATEGORY_CONTRACT_KEPT_V0`

**Each artifact refers only to artifacts of the categories its own category may refer to, as the
vocabulary's `categories` states. Construction refuses an artifact whose declaration refers anywhere
else.** A definitional artifact, for example, refers only to definitional ones.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-5 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure and proposal |
| **Accepted by** | The platform architect |

## Why

A category contract states an obligation once for every kind in the category. If a definitional
artifact could depend on a rule, a definition would change whenever the rule did, and nothing could
be resolved before the rules that reference it.

## How it refuses

Construction reads each artifact's category from the vocabulary, and the categories each reference
reaches. It refuses the artifact and names the reference.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The genesis closure as drafted | Construction admits it |
| **Refused** | A kind contract, which is definitional, whose declaration refers to a platform invariant, which is normative | Construction refuses the contract. The record names the reference and both categories |
| **Mutation** | We change construction to skip the category check | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_CATEGORY_CONTRACT_KEPT_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CATEGORY_CONTRACT_KEPT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-5]
  form: refusal
  checked: construction.composition
  refuses_when: reference_outside_category_contract
  discharge:
    observational:
      admitted: every_reference_within_its_category_contract
      refused:
        - definitional_artifact_refers_to_a_norm
      mutation: skip_the_category_check
      attribution: refusal_record_names_this_invariant
```
