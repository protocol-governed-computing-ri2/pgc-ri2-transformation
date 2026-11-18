# PPIV_AUTHORITY_FROM_NORMS_ONLY_V0 — Only normative elements govern

identity: `platform::PPIV_AUTHORITY_FROM_NORMS_ONLY_V0`

**An artifact's `governed_by` names only artifacts whose category carries authority: normative ones.
Construction refuses an artifact governed by an evidential, operational, participatory, contractual
or definitional element.** Evidence, behavior and identity never govern. Being able to reach a
capability is never permission to reach it.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-6, GO-7, GO-8, CP-11, IN-12 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure and proposal |
| **Accepted by** | The platform architect |

## Why

A system that lets evidence govern has made its past its authority. One that lets an identity govern
has made every identity a permission. One that lets behavior govern has let the governed write its
own rules.

## How it refuses

Construction reads the category of each artifact `governed_by` names, and refuses the governed
artifact if any lacks authority.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `platform::PBPL_LOCAL_UNSIGNED_V0`, governed by the two profiles, which are normative | Construction admits it |
| **Refused** | The same placement governed by another placement, which is operational | Construction refuses it. The record names the operational element |
| **Mutation** | We change construction to accept any admitted element in `governed_by` | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_AUTHORITY_FROM_NORMS_ONLY_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AUTHORITY_FROM_NORMS_ONLY_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-6, GO-7, GO-8, CP-11, IN-12]
  form: refusal
  checked: construction.composition
  refuses_when: governed_by_names_an_element_without_authority
  discharge:
    observational:
      admitted: governed_by_names_norms_only
      refused:
        - governed_by_an_operational_element
      mutation: accept_any_element_as_governor
      attribution: refusal_record_names_this_invariant
```
