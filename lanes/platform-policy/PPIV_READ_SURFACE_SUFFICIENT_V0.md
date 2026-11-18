# PPIV_READ_SURFACE_SUFFICIENT_V0 — The system can answer what it contains, governs, determined and is

identity: `platform::PPIV_READ_SURFACE_SUFFICIENT_V0`

**The read surface answers what the system contains, both as a list and about one named artifact;
what governs a named subject; what the system determined; and what the system is.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-6, IN-11 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, over the whole set of candidates |
| **Accepted by** | The platform architect |

## Why

A system that cannot answer one of these questions cannot be checked against the obligations that
depend on it. A surface that can only list leaves every rule about one artifact inexpressible.

## How construction keeps it

The local profile selects the identity, kind and store indexes and the canonical form. Read
operations over them answer each of the four questions.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The read operations of the accepted snapshot | At least one answers each of the four questions, and one answers about a named artifact |
| **Observation** | A question about one identity | The read tool returns that artifact's declaration |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_READ_SURFACE_SUFFICIENT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-6, IN-11]
  form: property
  checked: construction.composition
  discharge:
    observational:
      shows: named_artifact_is_answered
    structural:
      absent: unanswerable_required_question
```
