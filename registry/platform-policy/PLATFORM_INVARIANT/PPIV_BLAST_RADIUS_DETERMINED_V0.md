# PPIV_BLAST_RADIUS_DETERMINED_V0 — A supersession lists everything it invalidates

identity: `platform::PPIV_BLAST_RADIUS_DETERMINED_V0`

**Construction works out, over the whole composition, everything a supersession invalidates, and
records it.** It claims nothing about parties the composition does not carry.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-9 |
| **Form** | Property |
| **Proven by** | Observation and re-derivation |
| **Checked** | At construction, over the whole composition |
| **Accepted by** | The platform architect |

## Why

An invalidation found later, by accident, is a failure the supersession should have shown.
Construction can enumerate the composition, so it does. It cannot enumerate outside callers, so it
says nothing about them.

## How construction keeps it

Construction lists each artifact, contract and projection the supersession reaches, by the table in
`4e` §8.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Derivational** | A supersession record | A checker works out the invalidated set from the composition and gets the same list |
| **Observation** | The supersession of a kind | The record lists every artifact of that kind, every contract that names it and every projection derived from them |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_BLAST_RADIUS_DETERMINED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-9]
  form: property
  checked: construction.composition
  discharge:
    observational:
      shows: kind_supersession_lists_artifacts_contracts_and_projections
    derivational:
      rederive: invalidated_set_from_the_composition
```
