# PPIV_DETERMINATION_BEFORE_CHANGE_V0 — The decision comes before the change

identity: `platform::PPIV_DETERMINATION_BEFORE_CHANGE_V0`

**A determination completes before the change it governs, and is made under a closure established
for the state that change applies to.** No effect is applied first and checked afterwards.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SEMANTIC_MODEL_V0` |
| **Requirement** | SM-2, SM-7b, AI-4 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A determination that watches the change it decides cannot be repeated, and a closure for a different
state judges the wrong thing.

## How construction keeps it

Each transition holds its change back until the determination returns, and evaluates the closure of
the state it starts from.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No change happens before its determination returns, and no determination uses the closure of another state |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DETERMINATION_BEFORE_CHANGE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SEMANTIC_MODEL_V0
  requirement: [SM-2, SM-7b, AI-4]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: change_before_its_determination
```
