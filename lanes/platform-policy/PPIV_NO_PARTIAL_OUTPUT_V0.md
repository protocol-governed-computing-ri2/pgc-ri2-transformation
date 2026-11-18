# PPIV_NO_PARTIAL_OUTPUT_V0 — A refused construction leaves nothing behind

identity: `platform::PPIV_NO_PARTIAL_OUTPUT_V0`

**A refused construction leaves nothing anyone could accept: no partial snapshot, no admitted
subset, and no output marked incomplete.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-6, AI-8 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

A partly admitted system is not a smaller governed system. Nobody knows what governs the missing
part, so what depends on it is undecided.

## How construction keeps it

Construction writes its output where nothing can accept it until verification passes. On refusal it
removes everything it wrote.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A proposal with one planted defect | Construction refuses it, and no snapshot or part of one remains |
| **Structural** | Construction's code | No path keeps an output after a refusal |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NO_PARTIAL_OUTPUT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-6, AI-8]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: refused_proposal_leaves_no_output
    structural:
      absent: path_from_refusal_to_retained_output
```
