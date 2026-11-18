# PPIV_ANSWER_NOT_MATERIAL_V0 — The system answers; the caller does not assemble

identity: `platform::PPIV_ANSWER_NOT_MATERIAL_V0`

**A read operation returns the answer it was asked for, never raw material for a caller to
assemble.** Where an answer is missing, the remedy is a new read operation.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-8 |
| **Form** | Property |
| **Proven by** | Comparison |
| **Checked** | At every read |
| **Accepted by** | The platform architect |

## Why

A caller that assembles the answer becomes a second inspection engine. Its answers are governed by
nothing and will drift from the system's.

## How construction keeps it

Each read operation's declared answer shape is the answer itself.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | Two independently written clients asking the same questions | Both receive and report the same answers |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ANSWER_NOT_MATERIAL_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-8]
  form: property
  checked: inspection
  discharge:
    comparative:
      vary: client
      unchanged: answers
```
