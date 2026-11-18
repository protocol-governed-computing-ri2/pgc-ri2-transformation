# PPIV_SUFFICIENT_BEFORE_REALIZATION_V0 — Realization follows the design alone

identity: `platform::PPIV_SUFFICIENT_BEFORE_REALIZATION_V0`

**Sufficiency is determined before anything is realized, and realization refuses a design that
leaves a needed fact open. Each realized artifact is a function of the design alone.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-17, TR-18 |
| **Form** | Property |
| **Proven by** | Observation and comparison |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A generator that supplies a fact the design omits is a second design authority nobody governs. A
realization that reads the baseline realizes the same dossier differently against two baselines.

## How construction keeps it

The local profile declares the sufficiency criterion. The generator reads the design and nothing
else.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | One design realized against two different baselines | Both realizations give the same artifacts |
| **Observation** | A design that leaves one needed field open | Realization refuses it and writes nothing |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SUFFICIENT_BEFORE_REALIZATION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-17, TR-18]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: insufficient_design_is_refused
    comparative:
      vary: baseline
      unchanged: realized_artifacts
```
