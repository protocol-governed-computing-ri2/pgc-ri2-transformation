# PPIV_NO_RETROACTIVE_CLAIMS_V0 — A superseded profile leaves past claims as they were

identity: `platform::PPIV_NO_RETROACTIVE_CLAIMS_V0`

**Superseding a profile changes no claim already discharged against it.** Checking a system against
the successor is a new evaluation with a new record.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-10 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At acceptance, before anything runs |
| **Accepted by** | The platform architect |

## Why

A claim was discharged against a named profile. If a later profile could reach back and change it,
no claim would mean anything once made.

## How construction keeps it

The platform writes each claim's record once, naming the profile it was checked against. It never
rewrites one.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No path rewrites an existing claim record |
| **Observation** | A claim discharged against a profile that is later superseded | The claim's record is unchanged. A check against the successor writes a new record |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NO_RETROACTIVE_CLAIMS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-10]
  form: property
  checked: acceptance
  discharge:
    observational:
      shows: claim_record_unchanged_after_profile_supersession
    structural:
      absent: path_that_rewrites_a_claim_record
```
