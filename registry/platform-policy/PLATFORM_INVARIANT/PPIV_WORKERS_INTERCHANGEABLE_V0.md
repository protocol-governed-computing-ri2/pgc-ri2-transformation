# PPIV_WORKERS_INTERCHANGEABLE_V0 — Any worker gives the same registers from the same answers

identity: `platform::PPIV_WORKERS_INTERCHANGEABLE_V0`

**Given the same human answers, as the same declared field values, any worker yields the same
admissible registers.** Prose wording may differ.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-13 |
| **Form** | Property |
| **Proven by** | Comparison |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

If the worker shaped the registers, the worker would be deciding. A drafting assistant would hold
authority nobody gave it.

## How construction keeps it

The seed tool derives every register value from the recorded answers.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | Two workers drafting from one recorded answer set | Both yield the same registers |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_WORKERS_INTERCHANGEABLE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-13]
  form: property
  checked: transformation
  discharge:
    comparative:
      vary: worker
      unchanged: admissible_registers
```
