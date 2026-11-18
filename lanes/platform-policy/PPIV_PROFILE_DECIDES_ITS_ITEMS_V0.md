# PPIV_PROFILE_DECIDES_ITS_ITEMS_V0 — A profile decides every item its claims need

identity: `platform::PPIV_PROFILE_DECIDES_ITS_ITEMS_V0`

**A profile decides every deferred item that bears on a conformance claim it supports, and decides
each one itself.** No value hands the decision back to the system that claims the profile. Two
systems that disagree on an item cannot both claim the profile.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PLATFORM_PROFILE_V0` |
| **Requirement** | NP-8, NP-12 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

An item left open leaves a claim nobody can check. An item handed back to the system reads as a
decision while letting the constrained party set its own constraint.

## How construction keeps it

The contract requires a field for every deferred item. Most fields hold a closed set of concrete
choices, with no value meaning "whatever the system declares". Two fields hold free words: the
domain lists and `genesis_discharge.pending`. For those, review keeps the rule until the contract
closes them.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A profile without `trust_root` | Construction refuses it under `platform::PPIV_DECLARATION_FITS_V0` |
| **Structural** | The platform-profile kind contract | Every deferred item has a required field, and no value defers to the system |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROFILE_DECIDES_ITS_ITEMS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PLATFORM_PROFILE_V0
  requirement: [NP-8, NP-12]
  form: property
  checked: construction.declaration
  discharge:
    observational:
      shows: undecided_item_is_refused
    structural:
      absent: value_that_defers_to_the_system
```
