# PPIV_REALIZATION_COMPLETE_V0 — Realization covers everything asked, and nothing else

identity: `platform::PPIV_REALIZATION_COMPLETE_V0`

**The realization order is a gapless schedule that places each artifact after everything it depends
on. Realization covers authored and amended artifacts alike. Each realized artifact traces to
something asked for, and everything asked for is realized.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-20, TR-21 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A gap in the schedule is a dropped artifact that looks like an ordering choice. If only scheduled
artifacts are realized, amendments are never applied.

## How construction keeps it

The proposal's candidate list is compared with the design in both directions.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | The design compared with the proposal, and the proposal compared with the design | Every asked-for artifact is a candidate, and every candidate traces to the design |
| **Structural** | The realization order | It holds no gap, and no artifact precedes what it depends on |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_REALIZATION_COMPLETE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-20, TR-21]
  form: property
  checked: transformation
  discharge:
    structural:
      absent: gap_or_dependency_inversion_in_the_schedule
    comparative:
      vary: direction_of_comparison
      unchanged: asked_and_realized_match
```
