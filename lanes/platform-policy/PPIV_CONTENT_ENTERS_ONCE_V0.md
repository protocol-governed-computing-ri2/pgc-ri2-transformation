# PPIV_CONTENT_ENTERS_ONCE_V0 — Human content enters once and survives both ways

identity: `platform::PPIV_CONTENT_ENTERS_ONCE_V0`

**Human semantic content enters at one phase. Each later phase preserves it, references it, or
declares that it supersedes it. Each phase keeps everything its prior committed to, and states
nothing its prior does not.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-10, TR-11 |
| **Form** | Property |
| **Proven by** | Observation and comparison |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A check for loss alone lets a fabricated fact walk through the pipeline. Silent replacement turns a
human decision into a machine one.

## How construction keeps it

Every generated field records the answer it came from. The check compares each phase with its prior
in both directions.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | A seed compared with its checklist, and the checklist compared with the seed | Every answer appears in the seed, and every seed value traces to an answer |
| **Observation** | A seed with one value no answer supports | The check refuses it and names the value |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CONTENT_ENTERS_ONCE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-10, TR-11]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: invented_value_is_refused
    comparative:
      vary: direction_of_comparison
      unchanged: answers_and_values_match
```
