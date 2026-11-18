# PPIV_CONTRACT_CLOSED_V0 — A capability contract closes its inputs, outputs and outcomes

identity: `platform::PPIV_CONTRACT_CLOSED_V0`

**Every capability declares closed sets of inputs, outputs and outcomes, whether it has effects, and
whether it is non-deterministic.** Each result of a non-deterministic capability is recorded as a
captured input before anything uses it.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-2, CP-12 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

An open contract lets a realization add an input, output or outcome nobody declared. An undeclared
source of non-determinism makes a run impossible to replay.

## How construction keeps it

`platform::PPKC_PLATFORM_CAPABILITY_TRANSFORM_V0` and
`platform::PPKC_PLATFORM_CAPABILITY_SIDE_EFFECT_V0` require closed `inputs` and `outcomes`, the
outputs of each outcome, and `determinism`. The kind fixes the effect disposition: a transform has
none, and a side effect names the state it `touches`.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The kind contract of each capability kind | It requires closed inputs, outputs and outcomes, an effect disposition and a determinism flag |
| **Observation** | A capability declaration without an effect disposition | Construction refuses it under `platform::PPIV_DECLARATION_FITS_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CONTRACT_CLOSED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-2, CP-12]
  form: property
  checked: construction.declaration
  discharge:
    observational:
      shows: capability_without_effect_disposition_is_refused
    structural:
      absent: capability_contract_with_an_open_set
```
