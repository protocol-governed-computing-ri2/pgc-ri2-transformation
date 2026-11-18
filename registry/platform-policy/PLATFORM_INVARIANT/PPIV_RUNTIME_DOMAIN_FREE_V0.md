# PPIV_RUNTIME_DOMAIN_FREE_V0 — The runtime holds no domain meaning

identity: `platform::PPIV_RUNTIME_DOMAIN_FREE_V0`

**The runtime originates no governed behavior, holds no domain meaning and adds nothing to what it
runs. It offers no extension point through which domain behavior could enter a run.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_RUNTIME_V0` |
| **Requirement** | RT-1, RT-11 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

A runtime that knew a domain could decide on that domain's behalf. A plug-in point would let
behavior reach a run without passing construction.

## How construction keeps it

Every domain fact reaches the runtime inside the accepted snapshot. The runtime loads nothing else.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | A snapshot from a different domain, run on the same runtime with no change to the runtime | It runs, with the consequences its own snapshot determines |
| **Structural** | The runtime's code | It holds no domain names or rules, and no plug-in, hook or extension point |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RUNTIME_DOMAIN_FREE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_RUNTIME_V0
  requirement: [RT-1, RT-11]
  form: property
  checked: execution
  discharge:
    structural:
      absent: domain_knowledge_or_extension_point_in_the_runtime
    comparative:
      vary: domain_of_the_snapshot
      unchanged: runtime
```
