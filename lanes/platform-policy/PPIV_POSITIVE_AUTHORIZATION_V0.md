# PPIV_POSITIVE_AUTHORIZATION_V0 — Nothing exists that was not authorized

identity: `platform::PPIV_POSITIVE_AUTHORIZATION_V0`

**The governed platform holds only what was authorized: the kinds the vocabulary admits, the
candidates the proposal lists, and the capabilities their declarations name.** Nothing needs a
prohibition to be unavailable.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-3 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

Under prohibition, everything nobody thought to forbid stays available. Under positive
authorization, a forgotten authorization leaves a thing unavailable. The same human error fails
safe.

## How construction keeps it

Construction admits only listed candidates of listed kinds. A file, kind or capability nobody
declared is simply not part of the platform.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A file in the lanes that the proposal does not list | It never enters construction, and no rule had to forbid it |
| **Structural** | Construction's code | No path admits anything the proposal and the vocabulary leave out |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_POSITIVE_AUTHORIZATION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-3]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: unlisted_file_never_enters
    structural:
      absent: admission_of_the_unauthorized
```
