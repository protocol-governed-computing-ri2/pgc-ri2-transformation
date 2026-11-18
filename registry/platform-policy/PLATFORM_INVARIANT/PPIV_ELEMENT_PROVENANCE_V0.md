# PPIV_ELEMENT_PROVENANCE_V0 — Every produced element names its source

identity: `platform::PPIV_ELEMENT_PROVENANCE_V0`

**Every element the platform derives or produces names its source and the derivation that produced
it.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-12 |
| **Form** | Property |
| **Proven by** | Re-derivation |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

Without provenance, nobody can tell a derived element from one that appeared from nowhere.

## How construction keeps it

Each projection names its source and contract. Each determination record names its governing
reference, subject and input.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Derivational** | Each produced element of the genesis snapshot | A checker follows its provenance to its source, derives it again, and gets the same element |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ELEMENT_PROVENANCE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-12]
  form: property
  checked: construction.throughout
  discharge:
    derivational:
      rederive: each_produced_element_from_its_named_source
```
