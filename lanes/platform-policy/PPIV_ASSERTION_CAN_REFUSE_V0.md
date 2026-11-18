# PPIV_ASSERTION_CAN_REFUSE_V0 — Every refusal invariant can actually refuse

identity: `platform::PPIV_ASSERTION_CAN_REFUSE_V0`

**Every refusal invariant names at least one case it refuses, and a mutation that lets that case
through.** An invariant that could refuse nothing is a finding. The same holds for each rule a
transformation declares over its registers: it shows a document the rule refuses.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-5, TR-3a |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A check that can never refuse is worse than none. It records itself as evaluated and satisfied every
time, so coverage looks complete while nothing is enforced.

## How construction keeps it

The invariant contract requires a refused case and a mutation for every refusal. The conformance
suite plants each refused case.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | Each refusal invariant's refused cases, planted in a proposal | Construction refuses each one under that invariant |
| **Structural** | `platform::PPKC_PLATFORM_INVARIANT_V0` | A refusal must list at least one refused case and a mutation |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ASSERTION_CAN_REFUSE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-5, TR-3a]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: each_refusal_invariant_refuses_its_planted_case
    structural:
      absent: refusal_invariant_without_refused_case
```
