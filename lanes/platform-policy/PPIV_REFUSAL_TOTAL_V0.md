# PPIV_REFUSAL_TOTAL_V0 — A refusal is total, final and never a warning

identity: `platform::PPIV_REFUSAL_TOTAL_V0`

**A refused proposal never partly goes ahead, and nothing can set a refusal aside. No rule only
warns.** An invariant is a refusal or a property. Neither form reports and carries on.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-10, EN-11, SM-7 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A mechanism that can override a refusal makes governance optional. Its existence is the defect,
whether anyone uses it or not. A rule that only warns is an observation, and nothing should call it
governance.

## How construction keeps it

The platform offers no override, no degraded mode and no warning form.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code and `platform::PPKC_PLATFORM_INVARIANT_V0` | No path overrides a refusal or keeps a partial result, and the invariant contract has no warning form |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_REFUSAL_TOTAL_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-10, EN-11, SM-7]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: override_partial_result_or_warning_only_rule
```
