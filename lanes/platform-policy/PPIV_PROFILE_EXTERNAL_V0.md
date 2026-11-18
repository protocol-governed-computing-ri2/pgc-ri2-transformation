# PPIV_PROFILE_EXTERNAL_V0 — A proposal never carries the policy that judges it

identity: `platform::PPIV_PROFILE_EXTERNAL_V0`

**A proposal never carries the policy that judges it. Construction refuses a candidate whose kind
belongs to a policy lane.** The claimed profile and every policy artifact reach construction in the
closure, accepted through their own gate.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-7, NP-7, TR-15a |
| **Form** | Refusal |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it admits the candidates |
| **Accepted by** | The platform architect |

## Why

A system that wrote its own profile would pass it. If policy could arrive inside the proposal, one
change could relax a rule and break it at the same time, and both halves would look consistent (`6a`
§6).

## How it refuses

Construction refuses the candidate and names its kind and lane.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A genesis proposal whose only candidate is `platform::PBPL_LOCAL_UNSIGNED_V0` | Construction admits it |
| **Refused** | The same proposal with a new `platform_invariant` added to its candidates | Construction refuses the invariant. The record names its kind and the platform policy lane |
| **Mutation** | We change construction to accept policy kinds among the candidates | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_PROFILE_EXTERNAL_V0`, and no other invariant |
| **Structural** | Construction's code | No path lets a candidate change the closure that judges it |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PROFILE_EXTERNAL_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-7, NP-7, TR-15a]
  form: refusal
  checked: construction.admission
  refuses_when: proposal_carries_policy_artifact
  discharge:
    observational:
      admitted: proposal_of_behavior_only
      refused:
        - policy_artifact_among_candidates
      mutation: accept_policy_kinds_among_candidates
      attribution: refusal_record_names_this_invariant
    structural:
      absent: path_from_candidate_to_the_closure_that_judges_it
```
