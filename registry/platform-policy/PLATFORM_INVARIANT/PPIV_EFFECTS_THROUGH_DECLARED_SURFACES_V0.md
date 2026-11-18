# PPIV_EFFECTS_THROUGH_DECLARED_SURFACES_V0 — Effects leave only through declared surfaces

identity: `platform::PPIV_EFFECTS_THROUGH_DECLARED_SURFACES_V0`

**Every effect that reaches beyond the platform's own governed state passes through a surface a
declaration establishes and governs.** No component reaches the outside world by any other path. The
set of effects the platform can produce is closed and declared. The runtime produces the governed
consequences the snapshot determines, and nothing beyond them. Every effect passes through a
declared effecting capability.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| **Requirement** | AI-13, EX-10, RT-7, CP-8 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

An effect through an undeclared path is a change to the world that nobody governed and nothing
recorded.

## How construction keeps it

Each component runs as an isolated WebAssembly instance. It can reach the outside only through the
imports its declaration names.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Each component and the runtime | No component imports anything its declaration does not name, and the runtime offers no other way out |
| **Observation** | A component that tries to open a network connection its declaration does not name | The call has no import to reach, and the run is refused |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EFFECTS_THROUGH_DECLARED_SURFACES_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
  requirement: [AI-13, EX-10, RT-7, CP-8]
  form: property
  checked: execution
  discharge:
    observational:
      shows: undeclared_effect_has_no_path
    structural:
      absent: effect_path_outside_a_declared_surface
```
