# PPIV_UNROUTED_OUTCOME_REFUSED_V0 — An undeclared or unrouted outcome stops the run

identity: `platform::PPIV_UNROUTED_OUTCOME_REFUSED_V0`

**A run refuses when a step returns a result its contract does not declare as an outcome, or an
outcome that has no declared route, ending or continuation, at any level of a composition.** It
never routes on such a result, and never treats a missing continuation as a default.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EXECUTION_V0` |
| **Requirement** | EX-5, EX-18, CP-4 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

Construction checks every reachable outcome before anything runs. This refusal is the safeguard for
anything construction did not reach. Without it, a run would continue on a path the snapshot never
held.

## How it refuses

The runtime refuses the run. The record names the step and the result.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A run whose every step returns a declared, routed outcome | The run completes |
| **Refused, undeclared result** | A component that returns a result its contract does not declare | The run is refused. The record names the step and the result |
| **Refused, unrouted outcome** | A declared outcome with its route removed after construction, by a fault injected into the runtime's table | The run is refused |
| **Mutation** | We change the runtime to end the run quietly on an unknown result | The refused cases now complete. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_UNROUTED_OUTCOME_REFUSED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_UNROUTED_OUTCOME_REFUSED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EXECUTION_V0
  requirement: [EX-5, EX-18, CP-4]
  form: refusal
  checked: execution
  refuses_when: outcome_undeclared_or_unrouted
  discharge:
    observational:
      admitted: every_outcome_declared_and_routed
      refused:
        - result_not_declared_as_outcome
        - outcome_without_route
      mutation: end_quietly_on_unknown_result
      attribution: refusal_record_names_this_invariant
```
