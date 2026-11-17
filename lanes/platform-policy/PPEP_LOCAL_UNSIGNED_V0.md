# PPEP_LOCAL_UNSIGNED_V0 — Environment profile: local unsigned

identity: `platform::PPEP_LOCAL_UNSIGNED_V0`

This profile states the environment a platform may run in, and the constraints that environment
places on execution. It constrains where and how execution proceeds. It never changes what
execution determines: the same snapshot, inputs and initial state give the same governed
consequences in any environment that satisfies this profile.

| | |
|---|---|
| **Kind** | `PPEP`, environment profile |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Proposed by** | The platform architect |
| **Accepted by** | The platform architect and a domain-side party. Today one person holds both roles, so externality is pending a second acceptor |
| **Profile it serves** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_POLICY_LOCAL_UNSIGNED_V0`, items B-1 to B-12 |

## The environment

**One machine runs the whole platform.** The machine has no signing key, and it stores its evidence
locally. A platform can tell it is in this environment when its snapshot, its evidence store and its
single worker are all on the host it runs on. (B-1)

## What must be reachable

**Execution begins only when the snapshot and the evidence store are both reachable.** If either is
missing, the platform refuses to begin. An unreachable dependency stops execution. It never changes
a result. (B-2)

**If the worker is lost, the run is refused.** One machine has no second worker to take the work, so
the platform never resumes a run elsewhere. (B-3)

## Constraints on execution

| Constraint | This environment requires |
|---|---|
| **Placement** | No placement rule applies. No signing key exists, and nothing is reachable from outside the machine (B-4) |
| **Resource** | No bound (B-5) |
| **Timing** | No deadline (B-6) |
| **Isolation** | No network segmentation, encryption at rest or tenant isolation. The machine is the boundary (B-7) |
| **Failure** | Crash-stop. When the machine fails, execution stops. No attempt survives the crash to be resumed (B-8) |
| **Distribution** | None. A single machine has no replicas to agree (B-9) |

## Governed inputs from the environment

**The platform declares no environmental fact as a governed input.** No region, tier or other
property of the machine may influence a governed consequence. Moving the platform to another
machine changes nothing it determines. (B-10)

## What this environment excludes

**No system is excluded beyond what the constraints above imply.** A system that needs a second
machine, a signing key or encrypted storage cannot run here. (B-11)

## What this environment claims

**Relocation changes no determination.** Moving the platform to another machine of this kind, with
the same snapshot, inputs and initial state, gives the same governed consequences. The platform
depends on no property of its machine that it has not declared. (B-12)

**Equivalence across environments is not claimed.** That claim needs a second environment to
compare against, and this profile describes only one. (B-12)

## Machine block

```yaml
envelope:
  identity: platform::PPEP_LOCAL_UNSIGNED_V0
  version: 0
  kind: PPEP
  governance:
    authority: platform_authority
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
  resource: none
  timing: none
  isolation: []
  failure_model: crash_stop
  distribution: []
  governed_environment_inputs: []
  excludes: []
  claims: [relocation_changes_no_determination]
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [B-1, B-2, B-3, B-4, B-5, B-6, B-7, B-8, B-9, B-10, B-11, B-12]
```
