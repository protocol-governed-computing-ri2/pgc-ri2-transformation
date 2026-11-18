# PPCN_ONTOLOGY_V0 — Constitution: the governance ontology

identity: `platform::PPCN_ONTOLOGY_V0`

This constitution sets how the platform classifies what it governs. Every kind belongs to one of
six semantic categories, and every element has one provenance. Each category carries a contract:
what its members may refer to, and whether they can govern. Only normative elements govern.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governance Semantic Ontology (`2b`) |
| **Obligations** | GO-1 to GO-12, every requirement of `2b` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Every kind belongs to one category**: definitional, normative, contractual, operational,
participatory or evidential. The vocabulary `platform::PPKV_V0` states each kind's category, the
provenance values it permits, and each category's contract.

**An artifact refers only where its category allows.**

**Only normative elements govern.** Evidence, behavior and identity never do.

**An element's provenance is fixed when it comes to exist**, and relationships never change a
category.

**Adding a kind names a category.** It never changes the categories themselves.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_CATEGORY_CONTRACT_KEPT_V0` | GO-5 | Refusal | An artifact refers only where its category allows |
| `platform::PPIV_AUTHORITY_FROM_NORMS_ONLY_V0` | GO-6, GO-7, GO-8, CP-11, IN-12 | Refusal | Only normative elements govern |
| `platform::PPIV_CATEGORY_DECLARED_V0` | GO-1, GO-3 | Property | Every kind declares one category and its provenance |
| `platform::PPIV_PROVENANCE_FIXED_V0` | GO-2, GO-9 | Property | An element's provenance is fixed when it comes to exist |
| `platform::PPIV_SECONDARY_DOES_NOT_RECLASSIFY_V0` | GO-4 | Property | Relationships never change a category |
| `platform::PPIV_CONCEPTS_SEPARATE_V0` | CA-1, CA-6, GS-9, GO-10 | Property | Authority, ownership, scope and concern stay apart. Held by the closure-and-authority constitution |
| `platform::PPIV_NAMESPACE_CARRIES_NOTHING_V0` | ID-12, MB-7, GO-11 | Property | A namespace names, and grants nothing. Held by the identity constitution |
| `platform::PPIV_KIND_WITHOUT_AMENDMENT_V0` | MB-14, GO-12 | Property | Adding a kind leaves the machine block alone. Held by the machine-block constitution |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_ONTOLOGY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2b
  obligations: [GO-1, GO-2, GO-3, GO-4, GO-5, GO-6, GO-7, GO-8, GO-9, GO-10, GO-11, GO-12]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_CATEGORY_CONTRACT_KEPT_V0
    - platform::PPIV_AUTHORITY_FROM_NORMS_ONLY_V0
    - platform::PPIV_CATEGORY_DECLARED_V0
    - platform::PPIV_PROVENANCE_FIXED_V0
    - platform::PPIV_SECONDARY_DOES_NOT_RECLASSIFY_V0
```
