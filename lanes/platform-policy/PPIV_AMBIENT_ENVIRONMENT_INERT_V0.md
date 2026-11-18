# PPIV_AMBIENT_ENVIRONMENT_INERT_V0 — An undeclared environment fact changes no consequence

identity: `platform::PPIV_AMBIENT_ENVIRONMENT_INERT_V0`

**No governed consequence follows from an environment fact that no declaration of the system
established. An environment profile that requires a fact makes it a precondition for running, never
a governed input.** Only the system declares a governed input.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENVIRONMENT_PROFILE_V0` |
| **Requirement** | EE-4, EE-5 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

A dependence on an ambient fact is invisible where the fact holds, and breaks where it does not.
Nothing governs it.

## How construction keeps it

The runtime gives a component no clock, locale, host name or other ambient value. A value reaches a
run only as a captured input the system declares.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | One system moved to another host with no change to its declarations, snapshot or inputs | Every governed consequence stays the same |
| **Structural** | The runtime's code | No ambient environment value reaches a component except as a declared captured input |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AMBIENT_ENVIRONMENT_INERT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENVIRONMENT_PROFILE_V0
  requirement: [EE-4, EE-5]
  form: property
  checked: execution
  discharge:
    structural:
      absent: ambient_value_reaching_a_component
    comparative:
      vary: host
      unchanged: governed_consequences
```
