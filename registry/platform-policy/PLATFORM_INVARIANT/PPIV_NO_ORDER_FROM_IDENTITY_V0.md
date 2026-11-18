# PPIV_NO_ORDER_FROM_IDENTITY_V0 — Identities carry no order

identity: `platform::PPIV_NO_ORDER_FROM_IDENTITY_V0`

**No part of the platform reads an order from identities.** `_V1` does not come after `_V0` because
of its name. Only a declared `supersedes` relates two artifacts.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-6 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

An order read from names would be a relation nobody declared. A higher number could then replace a
lower one without any governed change.

## How construction keeps it

Construction treats each identity as an opaque name. It sorts identities only to make its output
deterministic, and that order means nothing.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No path relates two artifacts by comparing their identities |
| **Observation** | `PPIV_X_V0` and `PPIV_X_V1` in one proposal, with no `supersedes` | Construction treats them as two unrelated artifacts |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NO_ORDER_FROM_IDENTITY_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-6]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: higher_version_without_supersedes_relates_to_nothing
    structural:
      absent: relation_read_from_comparing_identities
```
