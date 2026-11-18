# PPIV_NAMESPACE_CARRIES_NOTHING_V0 — A namespace names, and grants nothing

identity: `platform::PPIV_NAMESPACE_CARRIES_NOTHING_V0`

**A namespace only groups names. It grants no authority, sets no concern and makes no federation.**
Identity, authority and concern each have their own place: `identity`, `governance.authority` and
the kind. No single identifier carries authority, concern, federation and namespace together.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-12, MB-7, GO-11 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

If `platform::` granted platform authority, anyone who could choose a name could claim it. Authority
must come from a declaration someone accepted.

## How construction keeps it

Construction reads authority only from `governance.authority`, and the concern only from the kind.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Construction's code | No path reads authority, concern or federation from a namespace |
| **Observation** | A domain artifact named `platform::DBWF_X_V0` | It gains no platform authority. Its `governance.authority` alone decides |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NAMESPACE_CARRIES_NOTHING_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-12, MB-7, GO-11]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: platform_namespace_grants_no_authority
    structural:
      absent: authority_or_concern_read_from_a_namespace
```
