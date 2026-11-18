# PPIV_NO_IMPROVISATION_V0 — Where the declarations are silent, the run refuses

identity: `platform::PPIV_NO_IMPROVISATION_V0`

**Every failure path is a declared outcome with declared routing. Where the declarations give no
answer, the run refuses.** It never retries, falls back, degrades or picks a default on its own. The
runtime never interprets an unexpected value or chooses among ambiguous candidates.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EXECUTION_V0` |
| **Requirement** | EX-6, EX-14, RT-6, RT-9 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

A retry or fallback nobody declared is behavior the snapshot does not contain. The run would succeed
by a path no one can check.

## How construction keeps it

The runtime holds no retry, fallback or default logic. Recovery exists only where a contract
declares it as an outcome.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The runtime's code | No retry, fallback, degraded mode or default exists outside a declared outcome |
| **Observation** | A component that fails with no failure outcome declared | The run is refused, and nothing retries |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NO_IMPROVISATION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EXECUTION_V0
  requirement: [EX-6, EX-14, RT-6, RT-9]
  form: property
  checked: execution
  discharge:
    observational:
      shows: undeclared_failure_is_refused_without_retry
    structural:
      absent: undeclared_recovery_path
```
