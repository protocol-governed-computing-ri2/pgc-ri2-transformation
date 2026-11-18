# PPIV_NO_EXECUTION_V0 — Construction decides without running anything

identity: `platform::PPIV_NO_EXECUTION_V0`

**Construction decides admissibility from declarations and governance alone. It never runs a
component, and it never judges whether the system is good enough.** Admissibility asks whether the
system may exist. Adequacy asks whether it does its job well, and construction leaves that question
to others.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-1, GC-2 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

A decision that depends on running a component depends on behavior nobody declared. Two runs could
then give two decisions over the same declarations.

## How construction keeps it

Construction holds no path to a component runtime. It reads a component's declared digest and never
loads its bytes to run them.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Construction's code | No path leads from construction to running a component |
| **Observation** | A proposal whose component would fail if run | Construction decides on the declarations alone. It never runs the component |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NO_EXECUTION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-1, GC-2]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: component_that_fails_when_run_is_decided_without_running
    structural:
      absent: path_from_construction_to_component_execution
```
