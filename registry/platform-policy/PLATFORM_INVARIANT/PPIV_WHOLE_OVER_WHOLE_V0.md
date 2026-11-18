# PPIV_WHOLE_OVER_WHOLE_V0 — Rules about the whole are checked over the whole

identity: `platform::PPIV_WHOLE_OVER_WHOLE_V0`

**Construction checks every rule about the whole composition over the whole composition, against the
rules the composition itself carries.** Such rules say *every*, *no two* or *exactly one*. Parts
that pass alone can still fail together.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-11 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, over the whole set of candidates |
| **Accepted by** | The platform architect |

## Why

Two parts can each pass and still contradict each other. A rule checked against a copy of the rules
that construction keeps elsewhere checks nothing the composition declared.

## How construction keeps it

Construction reads composition-wide rules from the artifacts in the composition, and runs them after
it has every part.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | Two artifacts that each pass alone and declare one identity | Construction refuses the pair under `platform::PPIV_IDENTITY_UNIQUE_V0` |
| **Structural** | Construction's code | No composition-wide rule comes from anywhere but the composition's own artifacts |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_WHOLE_OVER_WHOLE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-11]
  form: property
  checked: construction.composition
  discharge:
    observational:
      shows: parts_that_pass_alone_are_refused_together
    structural:
      absent: whole_rule_read_from_outside_the_composition
```
