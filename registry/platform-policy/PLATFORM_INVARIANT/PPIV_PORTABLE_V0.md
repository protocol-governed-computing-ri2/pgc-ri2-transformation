# PPIV_PORTABLE_V0 — A snapshot means the same on every agent

identity: `platform::PPIV_PORTABLE_V0`

**The same snapshot, inputs and starting state give the same governed consequences on every
conforming agent.** Timings and measurements may differ. Where execution happens never changes what
it means. A runtime decides only what cannot change a governed consequence, such as when work runs,
so replacing one conforming runtime with another changes no consequence.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-11, RT-5, RT-12, EE-1, EE-6 |
| **Form** | Property |
| **Proven by** | Comparison |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

If two agents reached different consequences, at least one of them would not conform. Derived
identity and execution closure make that difference visible.

## How construction keeps it

The runtime takes every input from the snapshot, the interaction and the captured inputs, so the
agent has nothing of its own to add.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | The same snapshot, inputs and starting state on two different agents | The governed consequences match |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PORTABLE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-11, RT-5, RT-12, EE-1, EE-6]
  form: property
  checked: execution
  discharge:
    comparative:
      vary: agent_and_environment
      unchanged: governed_consequences
```
