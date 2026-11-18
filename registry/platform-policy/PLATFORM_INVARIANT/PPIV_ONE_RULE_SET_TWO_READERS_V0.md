# PPIV_ONE_RULE_SET_TWO_READERS_V0 — Two readers of a rule set read one declaration

identity: `platform::PPIV_ONE_RULE_SET_TWO_READERS_V0`

**Where a rule set is judged both outside and inside the governed system, both readers derive it
from one declaration, and a check detects any divergence.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-24 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

When two readers disagree about admissibility, nobody can tell which one is right.

## How construction keeps it

The rules live in the lane artifacts. The Python checker and the Rust construction both read them
there, and each runs the same planted-defect cases.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | One proposal judged by both readers | Both reach the same verdict |
| **Structural** | Each reader's code | It holds no copy of a rule the lanes declare |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ONE_RULE_SET_TWO_READERS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-24]
  form: property
  checked: transformation
  discharge:
    structural:
      absent: rule_restated_in_a_reader
    comparative:
      vary: reader
      unchanged: verdict
```
