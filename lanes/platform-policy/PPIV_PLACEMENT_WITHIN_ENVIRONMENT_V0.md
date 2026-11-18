# PPIV_PLACEMENT_WITHIN_ENVIRONMENT_V0 — A placement uses only the roles its environment allows

identity: `platform::PPIV_PLACEMENT_WITHIN_ENVIRONMENT_V0`

**Construction refuses a placement that uses a node role its governing environment profile leaves
out of `allows_roles`.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENVIRONMENT_PROFILE_V0` |
| **Requirement** | NP-6 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

An environment profile's limits are obligations, and an obligation that nothing refuses is not in
force. A placement with a role its environment cannot host describes a platform that cannot run
there.

## How it refuses

Construction compares the placement's `roles` with `allows_roles` in each environment profile that
governs it. The record names each role outside the list.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The local placement: a worker and the evidence store | Construction admits it |
| **Refused** | A local placement that adds a coordinator | Construction refuses it. The record names the coordinator |
| **Mutation** | We change construction to skip the comparison | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_PLACEMENT_WITHIN_ENVIRONMENT_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_PLACEMENT_WITHIN_ENVIRONMENT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENVIRONMENT_PROFILE_V0
  requirement: [NP-6]
  form: refusal
  checked: construction.composition
  refuses_when: placement_role_outside_environment
  discharge:
    observational:
      admitted: placement_within_allowed_roles
      refused:
        - placement_adds_a_role_the_environment_leaves_out
      mutation: skip_the_comparison
      attribution: refusal_record_names_this_invariant
```
