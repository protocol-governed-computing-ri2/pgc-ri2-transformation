# PPIV_NOTHING_CARRIED_FORWARD_V0 — The runtime carries nothing between runs

identity: `platform::PPIV_NOTHING_CARRIED_FORWARD_V0`

**The runtime keeps no behavioral state from one run to the next, or from one snapshot to the next,
and never reads earlier evidence to decide.** Only declared governed state persists.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_RUNTIME_V0` |
| **Requirement** | RT-10 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

State the runtime carried itself would be an input no declaration names. Two runs over the same
inputs could then differ for a reason no record shows.

## How construction keeps it

Each run starts from the accepted snapshot, the interaction and declared governed state. Each
WebAssembly instance lives for one execution.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | The same run executed first and then after a hundred other runs | Both give the same consequence |
| **Structural** | The runtime's code | No cache, counter or memory survives a run outside declared governed state |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NOTHING_CARRIED_FORWARD_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_RUNTIME_V0
  requirement: [RT-10]
  form: property
  checked: execution
  discharge:
    structural:
      absent: behavioral_state_kept_between_runs
    comparative:
      vary: runs_before_this_one
      unchanged: consequence
```
