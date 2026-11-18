# PPIV_RULES_ARE_DATA_V0 — Phase rules are declared data, and every one runs

identity: `platform::PPIV_RULES_ARE_DATA_V0`

**Each phase rule is declared as data: its identity, the register it governs, its check kind and its
parameters. The set of check kinds is closed, and an unknown check kind stops the phase. Every
declared rule runs, and each finding names its rule, register, entry and field.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-3, TR-4 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A rule written as procedure hides its intent inside a mechanism. A skipped rule reports green over a
subject nobody checked, and a count of findings tells nobody what to fix.

## How construction keeps it

The transformation engine reads each phase's rules from its declaration and dispatches each to a
check kind from a closed list. It evaluates them all before it reports.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A phase rule that names an unknown check kind | The phase stops and names the rule |
| **Observation** | A document that breaks two rules | The verdict names both rules, each with its register, entry and field |
| **Structural** | The transformation engine's code | No rule lives in procedure, and no path stops at the first finding |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RULES_ARE_DATA_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-3, TR-4]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: unknown_check_kind_stops_the_phase
    structural:
      absent: rule_expressed_as_procedure
```
