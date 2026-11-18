# PPIV_RELATION_DECLARED_V0 — A governing relation exists only by declaration

identity: `platform::PPIV_RELATION_DECLARED_V0`

**An element governs a subject only where a declaration says so: in the subject's `governed_by` or
`governance.authority`, or in the element's own fields.** Containment, order, names, defaults and
nearness establish nothing.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-1, AI-2 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

Governance that arises from position is governance nobody declared, so nobody can show it was
authorized.

## How construction keeps it

Construction builds every governing relation from declared fields, and from nothing else.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Construction's code | No path makes one artifact govern another because of folder, load order, name, default or nearness |
| **Comparative** | The same proposal with its artifacts listed in another order and stored in other folders | Every governing relation stays the same |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RELATION_DECLARED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-1, AI-2]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: governing_relation_from_position
    comparative:
      vary: order_and_folders
      unchanged: every_governing_relation
```
