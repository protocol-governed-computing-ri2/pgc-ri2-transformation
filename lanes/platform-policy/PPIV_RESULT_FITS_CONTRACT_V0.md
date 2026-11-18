# PPIV_RESULT_FITS_CONTRACT_V0 — A step's result fits its contract

identity: `platform::PPIV_RESULT_FITS_CONTRACT_V0`

**Each step's result conforms to the surface its governing contract declares. The run refuses a
result that does not.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EXECUTION_V0` |
| **Requirement** | EX-12 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

A result outside its contract carries values nobody declared into every later step.

## How it refuses

The runtime checks each result against the contract's declared surface before it routes. The record
names the step and the field that misfits.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A step whose result holds exactly the fields its contract declares | The run continues |
| **Refused** | A component that adds an undeclared field to its result | The run is refused. The record names the field |
| **Mutation** | We change the runtime to pass results through unchecked | The refused case now continues. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_RESULT_FITS_CONTRACT_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RESULT_FITS_CONTRACT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EXECUTION_V0
  requirement: [EX-12]
  form: refusal
  checked: execution
  refuses_when: step_result_misfits_contract
  discharge:
    observational:
      admitted: result_fits_its_contract
      refused:
        - undeclared_field_in_result
      mutation: pass_results_unchecked
      attribution: refusal_record_names_this_invariant
```
