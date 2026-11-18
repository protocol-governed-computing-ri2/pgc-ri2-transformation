# PPEP_LOCAL_UNSIGNED_V0 — Environment profile: local unsigned

identity: `platform::PPEP_LOCAL_UNSIGNED_V0`

This profile sets where the platform may run and what limits that place puts on execution. The
environment decides where and how execution runs. It never changes the results: the same snapshot,
inputs and starting state give the same results in any environment that meets this profile.

| | |
|---|---|
| **Kind** | `environment_profile`, code `PPEP` |
| **Lane** | Platform policy |
| **Authority** | The owner, `platform::PPAU_OWNER_V0` |
| **Proposed by** | The platform architect |
| **Accepted by** | The platform architect and a domain-side party. One person holds both roles today, so a second person still has to accept it |
| **Profile it serves** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_POLICY_LOCAL_UNSIGNED_V0`, items B-1 to B-12 |

## The environment

**One machine runs the whole platform.** The machine holds no signing key and stores its own
evidence. The platform knows it is in this environment when its snapshot, its evidence store and its
one worker all sit on the machine it runs on. (B-1)

## What must be reachable

**The platform starts a run only when it can reach both the snapshot and the evidence store.** If it
cannot reach either one, it refuses to start. A missing dependency stops the run. It never changes a
result. (B-2)

**The platform refuses the run if it loses its worker.** One machine has no second worker, so the
platform never moves a run elsewhere. (B-3)

## Limits on execution

| Limit | This environment |
|---|---|
| **Placement** | No placement rule. The machine holds no signing key, and nothing outside it can reach it (B-4) |
| **Roles** | A worker and the evidence store, and no other role (B-13) |
| **Resources** | No limit (B-5) |
| **Timing** | No deadline (B-6) |
| **Isolation** | No network segments, no encryption at rest, no tenant separation. The machine is the boundary (B-7) |
| **Failure** | Crash-stop. When the machine fails, execution stops, and no run carries on afterwards (B-8) |
| **Distribution** | None. One machine has no copies to keep in step (B-9) |

## What the environment may influence

**The environment supplies no input.** Only the platform declares one: each capability that reads
a fact about the machine declares it as a capture (EE-5). Moving the platform to another machine
changes nothing it decides.

## What this environment rules out

**This environment rules out only what the limits above imply.** A system that needs a second
machine, a signing key or encrypted storage must run somewhere else. (B-11)

## What this environment claims

**Moving the platform changes no result.** On another machine of this kind, the same snapshot,
inputs and starting state give the same results. The platform relies only on machine properties it
declares. (B-12)

**This profile makes no claim across different environments.** That claim needs a second environment
to compare against, and this profile describes one. (B-12)

## Machine block

```yaml
envelope:
  identity: platform::PPEP_LOCAL_UNSIGNED_V0
  version: 0
  kind: environment_profile
  governance:
    authority: platform::PPAU_OWNER_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect, domain_side_party]
    externality: pending_second_acceptor
declaration:
  serves: platform::PPNP_LOCAL_UNSIGNED_V0
  environment: single_node
  availability:
    reachable_before_execution: [snapshot, evidence_store]
    on_worker_lost: refuse_the_run
  placement: []
  allows_roles: [worker, evidence_store]
  resource: none
  timing: none
  isolation: []
  failure_model: crash_stop
  distribution: []
  excludes: []
  claims: [relocation_changes_no_determination]
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [B-1, B-2, B-3, B-4, B-5, B-6, B-7, B-8, B-9, B-11, B-12, B-13]
```
