# PPIV_PROJECTED_PHASE_MECHANICAL_V0 — A projected phase is generated, never hand-written

identity: `platform::PPIV_PROJECTED_PHASE_MECHANICAL_V0`

**A phase its prior fully determines is produced mechanically, and refuses an inadmissible prior.
Its verdict is never read as evidence about the change.** A question found while producing it goes
back to the phase that owns it.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-14 |
| **Form** | Property |
| **Proven by** | Observation and re-derivation |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A projection run over an inadmissible prior launders an open question into a document that reads as
settled. A projection cannot fail the rules that check its source.

## How construction keeps it

Seeds are projected from their checklist by `tools/checklist_seeds.py`, and nobody edits them by
hand.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Derivational** | Each seed | The seed tool derives it again from its checklist and gets the same bytes |
| **Observation** | The seed tool run on an inadmissible checklist | It refuses and writes nothing |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROJECTED_PHASE_MECHANICAL_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-14]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: projection_of_inadmissible_prior_is_refused
    derivational:
      rederive: each_seed_from_its_checklist
```
