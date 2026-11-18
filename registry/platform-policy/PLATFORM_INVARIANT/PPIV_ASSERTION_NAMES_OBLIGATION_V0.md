# PPIV_ASSERTION_NAMES_OBLIGATION_V0 — Every invariant names the obligation it enforces

identity: `platform::PPIV_ASSERTION_NAMES_OBLIGATION_V0`

**Every invariant cites the requirements it enforces, and belongs to one constitution.** No rule
applies for an undeclared reason.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-2 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A rule with no traceable source looks, to every later reader, like the behavior of some mechanism.
Nobody could tell governance from accident.

## How construction keeps it

The invariant contract makes `requirement` and `constitution` required, and refuses an empty
`requirement`.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | `platform::PPKC_PLATFORM_INVARIANT_V0` | It requires `requirement`, with at least one entry, and `constitution` |
| **Observation** | An invariant without `requirement` | Construction refuses it under `platform::PPIV_DECLARATION_FITS_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ASSERTION_NAMES_OBLIGATION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-2]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: invariant_without_requirement_is_refused
    structural:
      absent: invariant_without_requirement_or_constitution
```
