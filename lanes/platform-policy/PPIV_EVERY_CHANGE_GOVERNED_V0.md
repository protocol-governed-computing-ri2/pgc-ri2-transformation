# PPIV_EVERY_CHANGE_GOVERNED_V0 — Every change is a governed transition

identity: `platform::PPIV_EVERY_CHANGE_GOVERNED_V0`

**Every change to governed state is a governed transition: a proposal, a determination under a
closure, and the resulting state with its evidence. A change to the declarations themselves is one
too.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SEMANTIC_MODEL_V0` |
| **Requirement** | SM-1, SM-9, AI-17, EX-8, TR-1 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A path that changes state or rules without a determination is a path around governance. The platform
would be only as governed as that path allows.

## How construction keeps it

State changes only through execution of an admitted transition. Declarations change only through a
proposal that construction judges.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No path writes governed state or the authored set outside a determined transition |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EVERY_CHANGE_GOVERNED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SEMANTIC_MODEL_V0
  requirement: [SM-1, SM-9, AI-17, EX-8, TR-1]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: change_outside_a_governed_transition
```
