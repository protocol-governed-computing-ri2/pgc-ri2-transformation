# PPIV_PROFILE_OBLIGATIONS_ENFORCEABLE_V0 — A profile's own obligations are enforced

identity: `platform::PPIV_PROFILE_OBLIGATIONS_ENFORCEABLE_V0`

**Each obligation a profile adds beyond the family is enforced by an invariant that can refuse, and
adds something no family rule or profile selection already requires.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PLATFORM_PROFILE_V0` |
| **Requirement** | NP-6 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At construction, over the whole set of candidates |
| **Accepted by** | The platform architect |

## Why

An obligation nothing can refuse is not in force. One that only restates a family rule adds nothing,
and every later change to it still needs a new profile identity.

## How construction keeps it

The local profile adds no obligation beyond its selections and parameters. The contract has no field
for one. Adding one means revising the contract and naming its invariant.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform-profile kind contract and the local profile | No obligation stands without an invariant that can refuse it |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROFILE_OBLIGATIONS_ENFORCEABLE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PLATFORM_PROFILE_V0
  requirement: [NP-6]
  form: property
  checked: construction.composition
  discharge:
    structural:
      absent: profile_obligation_without_an_invariant
```
