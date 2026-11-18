# PPIV_NOT_REDIRECTION_V0 — Supersession never moves a reference

identity: `platform::PPIV_NOT_REDIRECTION_V0`

**A reference names one exact identity and keeps naming it. Supersession never makes a reference
resolve to the successor.** Deleting, renaming or abandoning an artifact never counts as superseding
it. Only a declared `supersedes` does.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-1, SU-2 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

If supersession moved references, a reference would mean different things at different times, and
the system's meaning would depend on when someone read it.

## How construction keeps it

Resolution looks up the exact identity and nothing else. Supersession appears only as a declared
field on the successor.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Construction's code | No path changes what a reference resolves to because of supersession, deletion or renaming |
| **Observation** | A reference to a superseded identity | Construction refuses it under `platform::PPIV_REFERENTIAL_CLOSURE_V0`. It never resolves it to the successor |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NOT_REDIRECTION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-1, SU-2]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: reference_to_predecessor_is_refused_not_redirected
    structural:
      absent: path_that_redirects_a_reference_on_supersession
```
