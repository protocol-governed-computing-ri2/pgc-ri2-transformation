# PPIV_OUTCOME_ANSWERED_V0 — Every reachable outcome has an answer

identity: `platform::PPIV_OUTCOME_ANSWERED_V0`

**For each step execution can reach, every outcome its contract declares has an answer: a route to a
next step, a declared ending, or a declared continuation. Construction refuses a structure that
leaves an outcome without one.** Construction never supplies the missing answer. A composed step
answers for the whole outcome set its dispatched contract declares, never a subset declared beside
it.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-15, CP-13 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, when it builds the executable structure |
| **Accepted by** | The platform architect |

## Why

Execution also refuses an unanswered outcome, but only when a run reaches it. Until then the
snapshot looks complete. Construction can check every outcome before anything runs, so it does.

## How it refuses

Construction refuses the candidate set. The record names the step and the outcome with no answer.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A structure in which every reachable outcome routes, ends or continues | Construction admits it |
| **Refused** | The same structure with the `failed` outcome of one step left unrouted | Construction refuses it. The record names the step and `failed` |
| **Mutation** | We change construction to treat an unanswered outcome as an ending | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_OUTCOME_ANSWERED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_OUTCOME_ANSWERED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-15, CP-13]
  form: refusal
  checked: construction.structure
  refuses_when: reachable_outcome_has_no_answer
  discharge:
    observational:
      admitted: every_reachable_outcome_answered
      refused:
        - reachable_outcome_unrouted
      mutation: treat_unanswered_outcome_as_ending
      attribution: refusal_record_names_this_invariant
```
