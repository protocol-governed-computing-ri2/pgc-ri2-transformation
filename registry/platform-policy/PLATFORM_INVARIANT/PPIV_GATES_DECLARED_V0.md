# PPIV_GATES_DECLARED_V0 — A person accepts at a declared gate

identity: `platform::PPIV_GATES_DECLARED_V0`

**Every gate is declared, and a phase passes one only when a person accepts there. An admissible
document is not an accepted one.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-12 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

If admissibility implied acceptance, a document could reach the system without anyone deciding it
should.

## How construction keeps it

Each artifact records who accepted it in `governance.accepted_by`. The proposal names who proposed
it, and acceptance is a separate act.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The transformation engine's code | No path marks a document accepted because it is admissible |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GATES_DECLARED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-12]
  form: property
  checked: transformation
  discharge:
    structural:
      absent: acceptance_inferred_from_admissibility
```
