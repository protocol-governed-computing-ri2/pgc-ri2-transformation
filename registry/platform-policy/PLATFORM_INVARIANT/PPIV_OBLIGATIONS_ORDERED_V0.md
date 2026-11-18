# PPIV_OBLIGATIONS_ORDERED_V0 — Each obligation relies only on earlier ones

identity: `platform::PPIV_OBLIGATIONS_ORDERED_V0`

**Construction discharges every obligation, and each relies only on what the earlier obligations
established. Nothing that depends on a candidate's admissibility runs before construction decides
it. Nothing after the decision changes it.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-3, GC-5 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

If projection could admit or refuse, or if a step could carry an undecided candidate forward for a
later step to catch, the decision would happen in more than one place. Nobody could then say where
it was made.

## How construction keeps it

Construction passes each candidate forward only after the decision on it. The steps after the
decision read the decided result and have no way to change it.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Construction's code | No obligation reads the result of a later one. No step after the decision can admit, refuse or change a candidate |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_OBLIGATIONS_ORDERED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-3, GC-5]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: obligation_reads_a_later_result_or_revisits_the_decision
```
