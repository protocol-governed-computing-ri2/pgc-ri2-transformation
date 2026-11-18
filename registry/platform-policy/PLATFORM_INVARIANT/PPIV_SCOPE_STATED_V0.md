# PPIV_SCOPE_STATED_V0 — A scope is a stated set

identity: `platform::PPIV_SCOPE_STATED_V0`

**Each constitution states its scope as a set of lanes in `applies_to`. No scope is written as
everything.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-7 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

A scope with no boundary gives a determination nothing to check, and gives a conflicting claim
nothing to be tested against.

## How construction keeps it

The constitution contract allows only a list of named lanes in `applies_to`.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | `platform::PPKC_PLATFORM_CONSTITUTION_V0` | `applies_to` holds a list of named lanes, and no value means everything |
| **Observation** | A constitution with `applies_to: everything` | Construction refuses it under `platform::PPIV_DECLARATION_FITS_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SCOPE_STATED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-7]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: unbounded_scope_is_refused
    structural:
      absent: scope_value_meaning_everything
```
