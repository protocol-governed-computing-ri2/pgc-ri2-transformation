# PPIV_REPRODUCIBLE_V0 — The same proposal always builds the same snapshot

identity: `platform::PPIV_REPRODUCIBLE_V0`

**The same proposal under the same closure always gives the same snapshot, with the same identity.
Construction reads no input the proposal and the closure leave out.** That rules out the clock,
environment variables, file order and the identity of whoever ran it.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-9, GC-10 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

If a rebuild gives a different identity, something undeclared entered the build. A reproducible
build proves in one observation that nothing did.

## How construction keeps it

Construction sorts every collection by identity before it uses it. It reads no clock and no
environment variable.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | The same proposal, built at another time, on another machine, by another person, with files in another order | The snapshot identity stays the same |
| **Structural** | Construction's code | No path reads the clock, an environment variable or an unsorted listing |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_REPRODUCIBLE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-9, GC-10]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: read_of_clock_environment_or_unsorted_listing
    comparative:
      vary: time_place_party_environment_and_file_order
      unchanged: snapshot_identity
```
