# PPIV_SECONDARY_DOES_NOT_RECLASSIFY_V0 — Relationships never change a category

identity: `platform::PPIV_SECONDARY_DOES_NOT_RECLASSIFY_V0`

**What an artifact refers to, governs or is governed by never changes its category.** A contract
that constrains behavior stays contractual, and an artifact governed by a norm is not thereby
normative.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-4 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

If relationships reclassified elements, an element's category would depend on what happens to point
at it, and every category contract would become ambiguous.

## How construction keeps it

Construction reads categories from the vocabulary only.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Construction's code | No path derives a category from a reference or a governing relation |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SECONDARY_DOES_NOT_RECLASSIFY_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-4]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: category_derived_from_a_relationship
```
