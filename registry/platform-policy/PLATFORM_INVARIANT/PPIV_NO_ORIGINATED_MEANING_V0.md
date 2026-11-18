# PPIV_NO_ORIGINATED_MEANING_V0 — Construction adds no meaning and no authority

identity: `platform::PPIV_NO_ORIGINATED_MEANING_V0`

**Everything construction produces traces to a declaration, through its declared provenance. A
derived element gains no authority, and an attestation makes nothing admissible.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-8, GC-14, MB-13, EV-11 |
| **Form** | Property |
| **Proven by** | Observation and re-derivation |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

Construction derives meaning from declarations. If it could create meaning, the snapshot would hold
rules that no person accepted. An attestation only states what was built. It cannot make a refused
result acceptable.

## How construction keeps it

Each element construction produces records the declaration it came from. Construction decides
admissibility before any attestation exists.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Derivational** | Each element in the snapshot | A checker re-derives it from the declaration its provenance names, and gets the same element |
| **Observation** | An attested proposal with one planted defect | Construction refuses it. The attestation changes nothing |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NO_ORIGINATED_MEANING_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-8, GC-14, MB-13, EV-11]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: attested_proposal_with_defect_is_refused
    derivational:
      rederive: each_produced_element_from_its_named_declaration
```
