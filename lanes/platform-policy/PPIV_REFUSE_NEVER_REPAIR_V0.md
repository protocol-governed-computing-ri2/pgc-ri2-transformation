# PPIV_REFUSE_NEVER_REPAIR_V0 — Construction refuses and never repairs

identity: `platform::PPIV_REFUSE_NEVER_REPAIR_V0`

**When a candidate fails a rule, construction refuses it. It never corrects, completes, substitutes
or defaults a value.** Normalization may change how a value is written, but never what it means.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-7 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

A repair adds behavior that nobody declared. It does not matter whether the repair was obvious or
correct. No rule decided it, so nothing proves it.

## How construction keeps it

Every check in construction ends in admit or refuse. None of them writes a value into a candidate.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A placement without `isolation`, where `process` would be the obvious default | Construction refuses it. It does not fill in `process` |
| **Structural** | Construction's code | No path writes a value that no declaration supplied |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_REFUSE_NEVER_REPAIR_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-7]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: missing_value_with_obvious_default_is_refused
    structural:
      absent: path_that_writes_a_value_no_declaration_supplied
```
