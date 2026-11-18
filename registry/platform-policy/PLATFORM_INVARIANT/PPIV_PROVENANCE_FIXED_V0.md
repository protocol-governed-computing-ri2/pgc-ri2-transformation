# PPIV_PROVENANCE_FIXED_V0 — An element's provenance is fixed when it comes to exist

identity: `platform::PPIV_PROVENANCE_FIXED_V0`

**Each element has one provenance, settled when it comes to exist: authored, derived or produced.
Projecting or storing it never changes that. Derived and produced elements name their source, and
never govern.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-2, GO-9 |
| **Form** | Property |
| **Proven by** | Structure and re-derivation |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

Reading provenance off a representation would turn every indexed copy of an authored rule into a
derived element, and every derived element into a candidate for authority.

## How construction keeps it

Authored artifacts enter only through a proposal. Projections and records name their source and
carry no authority.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No path changes an element's provenance when it is projected, stored or indexed, or reads authority from a derived or produced element |
| **Derivational** | Each projection and record of the genesis snapshot | A checker follows its named source and derives it again |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROVENANCE_FIXED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-2, GO-9]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: provenance_changed_by_representation
    derivational:
      rederive: each_derived_element_from_its_named_source
```
