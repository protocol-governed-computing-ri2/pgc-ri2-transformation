# PPIV_CONTRACT_IS_THE_INTERFACE_V0 — A capability is reached only through its contract

identity: `platform::PPIV_CONTRACT_IS_THE_INTERFACE_V0`

**A capability is reachable only through its declared contract, and talks to execution only through
its declared outcome and outputs. Nothing in a run depends on anything beneath the contract.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-1, CP-3, CP-6 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

Whatever a run could reach beneath a contract would be an interface nobody declared, and a change to
the realization would silently change the run.

## How construction keeps it

Each capability runs as an isolated WebAssembly component. Its exports are exactly its contract, and
the runtime reads nothing else from it.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Each component and the runtime | A component exports only its contract, and the runtime reads only its outcome and outputs |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CONTRACT_IS_THE_INTERFACE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-1, CP-3, CP-6]
  form: property
  checked: execution
  discharge:
    structural:
      absent: path_beneath_the_contract
```
