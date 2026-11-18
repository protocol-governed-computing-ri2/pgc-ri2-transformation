# PPIV_EVALUATED_WHEREVER_SUPPLIED_V0 — Every supplied rule runs, before its effect

identity: `platform::PPIV_EVALUATED_WHEREVER_SUPPLIED_V0`

**Each determination evaluates every rule its closure supplies, and finishes before the effect it
governs.** An earlier determination that passed a rule is never a reason to skip it now. A partial
evaluation yields no determination.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-6, EN-7, SM-3 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

The earlier determination judged a different subject. Its result says nothing about this one. A rule
checked after its effect is detection, not enforcement.

## How construction keeps it

Each determination takes its rules from its own closure, and holds back the effect until every rule
has run.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No path skips a supplied rule because an earlier determination passed it, and no effect happens before its rules finish |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EVALUATED_WHEREVER_SUPPLIED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-6, EN-7, SM-3]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: skip_of_a_supplied_rule_or_effect_before_enforcement
```
