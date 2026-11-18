# PPIV_DOMINANCE_COMPOSITION_V0 — Rules compose by dominance, in any order

identity: `platform::PPIV_DOMINANCE_COMPOSITION_V0`

**When several rules apply, refuse dominates constrain, and constrain dominates admit. The result
never depends on the order the rules run in.** Where several rules constrain, a proposal must meet
every constraint at once.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-8, SM-5, SM-5a, AI-7 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

Only dominance makes a closure composable. Under any other ordering, adding a rule could widen what
a subject may do.

## How construction keeps it

Each determination evaluates every rule, then takes the dominant consequence.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | The same determination with its rules evaluated in reverse order | The consequence stays the same |
| **Structural** | The platform's code | No determination stops at the first passing rule, or lets a later admit override an earlier refuse |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DOMINANCE_COMPOSITION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-8, SM-5, SM-5a, AI-7]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: order_dependent_composition
    comparative:
      vary: rule_evaluation_order
      unchanged: consequence
```
