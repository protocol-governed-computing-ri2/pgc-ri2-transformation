# PPIV_PROFILE_ADDS_NO_MEANING_V0 — A profile adds no meaning and no facility

identity: `platform::PPIV_PROFILE_ADDS_NO_MEANING_V0`

**A profile never redefines a core facility or gives a normative term a different meaning. It
selects only facilities the family defines.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PLATFORM_PROFILE_V0` |
| **Requirement** | NP-3, NP-5 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

A term with two meanings cannot be checked, because nobody can tell which meaning applies. A profile
that adds a facility has written a new standard and called it a profile.

## How construction keeps it

The contract closes `facilities` to the four the family defines: interaction boundary, inspection
read surface, transformation and federation.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A profile that selects a facility `message_bus` | Construction refuses it under `platform::PPIV_DECLARATION_FITS_V0` |
| **Structural** | The platform-profile kind contract | Every field draws its terms from the family |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROFILE_ADDS_NO_MEANING_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PLATFORM_PROFILE_V0
  requirement: [NP-3, NP-5]
  form: property
  checked: construction.declaration
  discharge:
    observational:
      shows: unknown_facility_is_refused
    structural:
      absent: profile_field_that_redefines_a_term
```
