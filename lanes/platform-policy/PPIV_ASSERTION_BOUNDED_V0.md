# PPIV_ASSERTION_BOUNDED_V0 — An invariant refuses only what its obligation forbids

identity: `platform::PPIV_ASSERTION_BOUNDED_V0`

**An invariant refuses only what its cited requirements forbid, and grants no authority. Where an
invariant and its requirement differ, the requirement governs and the invariant is wrong.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-3, EN-4 |
| **Form** | Property |
| **Proven by** | Re-derivation |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

An invariant that refused more would amend the governance it should enforce, without a governed
change. Fixing the invariant is a correction. Changing the requirement to match the invariant is
not.

## How construction keeps it

A reviewer checks each refused case against the cited requirement before accepting the invariant.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Derivational** | Each refused case an invariant lists | A reviewer traces it to the wording of a cited requirement |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ASSERTION_BOUNDED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-3, EN-4]
  form: property
  checked: construction.throughout
  discharge:
    derivational:
      rederive: each_refused_case_from_the_cited_requirement
```
