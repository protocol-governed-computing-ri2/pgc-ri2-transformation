# PPIV_PROFILE_NARROWS_ONLY_V0 — A profile narrows the family and never widens it

identity: `platform::PPIV_PROFILE_NARROWS_ONLY_V0`

**A profile may require more than the family and permit less. It never permits more, requires less,
exempts anything from an invariant, or relaxes a refusal.** Selection, parameterization and
additional requirements never make a forbidden behavior look permitted. A system that conforms under
a profile conforms under the family.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PLATFORM_PROFILE_V0` |
| **Requirement** | NP-1, NP-2, NP-4, NP-11 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

If claiming a profile could permit what the family forbids, a profile would be a route around the
family. The family would bind only systems that claim no profile.

## How construction keeps it

The platform-profile kind contract offers only narrowing values. No field names an invariant to skip
or a refusal to soften, and the declaration is closed.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform-profile kind contract | No field or value exempts an invariant, relaxes a refusal or widens a permission |
| **Observation** | A profile that adds a field `exempt_invariants` | Construction refuses it under `platform::PPIV_DECLARATION_FITS_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROFILE_NARROWS_ONLY_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PLATFORM_PROFILE_V0
  requirement: [NP-1, NP-2, NP-4, NP-11]
  form: property
  checked: construction.declaration
  discharge:
    observational:
      shows: widening_field_is_refused
    structural:
      absent: profile_value_that_widens_the_family
```
