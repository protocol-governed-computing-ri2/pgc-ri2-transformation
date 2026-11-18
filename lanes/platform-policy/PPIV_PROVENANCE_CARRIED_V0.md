# PPIV_PROVENANCE_CARRIED_V0 — A projection names its source and gains no authority

identity: `platform::PPIV_PROVENANCE_CARRIED_V0`

**Each projection names its source and its contract. Being derived gives a projection no
authority.** A rule always comes from the source, never from a projection of it.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-10, PJ-11 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it derives the projections |
| **Accepted by** | The platform architect |

## Why

A reader must be able to trace every projection back to what it came from. A projection that could
act as a rule would let a derivation make policy.

## How construction keeps it

Construction writes the source and the contract into each projection. Every rule check reads the
authored artifacts.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | Each projection in the genesis snapshot | It names its source and its projection contract |
| **Structural** | The platform's code | No rule check takes a rule from a projection instead of its source |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROVENANCE_CARRIED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-10, PJ-11]
  form: property
  checked: construction.projection
  discharge:
    observational:
      shows: each_projection_names_its_source_and_contract
    structural:
      absent: rule_taken_from_a_projection_instead_of_its_source
```
