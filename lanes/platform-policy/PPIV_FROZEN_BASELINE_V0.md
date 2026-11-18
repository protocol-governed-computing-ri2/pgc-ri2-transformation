# PPIV_FROZEN_BASELINE_V0 — A transformation is judged against a frozen baseline

identity: `platform::PPIV_FROZEN_BASELINE_V0`

**Every transformation names the frozen baseline it is judged against, by digest. That baseline
never holds the transformation's own output.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-15 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

Against whatever is current, a regression looks the same as a rebuild. Against its own output, every
identity the transformation assigns collides with itself.

## How construction keeps it

Each proposal names its `baseline`. Re-baselining is a separate, recorded proposal.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A proposal whose baseline already holds one of its candidates | Construction refuses it under `platform::PPIV_IDENTITY_UNIQUE_V0` |
| **Structural** | The transformation engine's code | No path reads the current store in place of the named baseline |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_FROZEN_BASELINE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-15]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: baseline_holding_the_output_is_refused
    structural:
      absent: judgment_against_the_current_store
```
