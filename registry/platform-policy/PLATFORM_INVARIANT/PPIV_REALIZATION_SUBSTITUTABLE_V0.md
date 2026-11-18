# PPIV_REALIZATION_SUBSTITUTABLE_V0 — Any realization of a contract gives the same consequences

identity: `platform::PPIV_REALIZATION_SUBSTITUTABLE_V0`

**Replacing one realization of a contract with another that satisfies it changes no governed
consequence, and needs no change to any declaration** beyond the binding's digest.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-10 |
| **Form** | Property |
| **Proven by** | Comparison |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

If a consequence depended on which realization ran, the realization, not the declarations, would be
deciding.

## How construction keeps it

Every consequence follows from the outcome and outputs the contract declares.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | The same snapshot with one component replaced by another realization of the same contract | Every governed consequence stays the same |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_REALIZATION_SUBSTITUTABLE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-10]
  form: property
  checked: execution
  discharge:
    comparative:
      vary: realization_of_a_contract
      unchanged: governed_consequences
```
