# PPIV_ENVIRONMENT_ADDS_NO_GOVERNANCE_V0 — An environment constrains execution and governs nothing

identity: `platform::PPIV_ENVIRONMENT_ADDS_NO_GOVERNANCE_V0`

**An environment profile declares only execution constraints: availability, placement, resource,
timing, isolation and failure. It introduces no kind, category, authority or determination point,
and exempts no system from any invariant. A distributed environment carries every invariant a single
node carries.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENVIRONMENT_PROFILE_V0` |
| **Requirement** | EE-2, EE-3, EE-8 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

Being the substrate where deciding happens gives no right to decide. An environment that cannot meet
an invariant shows only that the system may not run there.

## How construction keeps it

The environment-profile kind contract closes its declaration to execution constraints, the profile
it serves, its exclusions and its claims.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | An environment profile that adds a field `authority` | Construction refuses it under `platform::PPIV_DECLARATION_FITS_V0` |
| **Structural** | The environment-profile kind contract | No field declares a kind, category, authority, determination point or exemption |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ENVIRONMENT_ADDS_NO_GOVERNANCE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENVIRONMENT_PROFILE_V0
  requirement: [EE-2, EE-3, EE-8]
  form: property
  checked: construction.declaration
  discharge:
    observational:
      shows: governance_field_in_an_environment_profile_is_refused
    structural:
      absent: environment_field_that_governs
```
