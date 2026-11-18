# PPIV_FAITHFUL_V0 — A projection claims only what its source entails

identity: `platform::PPIV_FAITHFUL_V0`

**A projection claims nothing its source does not entail, and a fresh derivation reproduces it
exactly. No two projections of one source contradict each other.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-4, PJ-9, PJ-12 |
| **Form** | Property |
| **Proven by** | Observation and re-derivation |
| **Checked** | At construction, when it derives the projections |
| **Accepted by** | The platform architect |

## Why

Reading a projection cannot reveal an added claim, because it looks exactly like a derived one.
Deriving again and comparing reveals it (`4b` §14).

## How construction keeps it

Every projection comes from its declared derivation. Nothing else writes one.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Derivational** | Each projection in the snapshot | A checker derives it again from its source and gets the same bytes |
| **Observation** | The kind index and the identity index of one snapshot | They agree on the kind of every identity |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_FAITHFUL_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-4, PJ-9, PJ-12]
  form: property
  checked: construction.projection
  discharge:
    observational:
      shows: projections_of_one_source_agree
    derivational:
      rederive: each_projection_from_its_source
```
