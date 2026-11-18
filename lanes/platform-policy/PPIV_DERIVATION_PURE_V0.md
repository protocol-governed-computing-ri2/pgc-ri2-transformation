# PPIV_DERIVATION_PURE_V0 — A derivation reads only its source

identity: `platform::PPIV_DERIVATION_PURE_V0`

**Each derivation is deterministic and reads only its source.** It reads no environment, no earlier
projection, no stored state and no clock.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PROJECTION_V0` |
| **Requirement** | PJ-2 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At construction, when it derives the projections |
| **Accepted by** | The platform architect |

## Why

A derivation that read anything else would make the projection depend on something undeclared. The
same source could then give two projections.

## How construction keeps it

Each derivation receives its source and nothing else.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | The same source, derived at another time, in another environment, with earlier projections removed | Every projection comes out the same |
| **Structural** | Construction's code | No derivation reads anything but its source |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DERIVATION_PURE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PROJECTION_V0
  requirement: [PJ-2]
  form: property
  checked: construction.projection
  discharge:
    structural:
      absent: derivation_reads_anything_but_its_source
    comparative:
      vary: time_environment_and_earlier_projections
      unchanged: every_projection
```
