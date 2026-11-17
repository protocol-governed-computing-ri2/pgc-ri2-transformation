# PBPL_LOCAL_UNSIGNED_V0 — Placement: local unsigned

identity: `platform::PBPL_LOCAL_UNSIGNED_V0`

This artifact describes how the platform places its work: which roles exist, where a snapshot is
accepted, how executions reach a worker, and what isolates one execution from another. It
describes how the platform works. The environment profile constrains it.

| | |
|---|---|
| **Kind** | `PBPL`, placement |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Judged against** | `platform::PPNP_LOCAL_UNSIGNED_V0` and `platform::PPEP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, items C1-1 to C1-4 |

## Roles

**The platform has two roles: a worker and an evidence store.** Both run on the one machine the
environment profile allows. There is no boundary role, because the platform has no interaction
boundary, and no coordinator, because one worker needs no dispatcher. There is no signer, because
the platform holds no signing key. (C1-1)

## Acceptance

**Every node accepts the snapshot before it executes anything.** With one node, that node recomputes
the snapshot's integrity and checks it against the claimed profile. A node never executes a snapshot
it has not accepted. (C1-2)

## Assignment

**Any worker may run any execution.** With one worker, every execution runs there. Nothing pins an
execution to a domain or to a unit of state. (C1-3)

## Isolation

**Each execution runs in its own WebAssembly instance.** A capability reaches only what its
component imports. One execution cannot see another's memory or state. (C1-4)

## Not in this artifact

The substrate and the number of nodes are deployment configuration (C1-5, C1-6). They change where
execution happens, never what it means, so they stay out of the snapshot and out of this artifact.
They live in `platform::DEPLOYMENT_LOCAL_UNSIGNED_V0`: the bare machine, with one worker.

## Machine block

```yaml
envelope:
  identity: platform::PBPL_LOCAL_UNSIGNED_V0
  version: 0
  kind: PBPL
  governance:
    authority: platform_authority
    governed_by:
      - platform::PPNP_LOCAL_UNSIGNED_V0
      - platform::PPEP_LOCAL_UNSIGNED_V0
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  roles: [worker, evidence_store]
  acceptance_location: every_node
  assignment: any_worker
  isolation: wasm_instance_per_execution
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C1-1, C1-2, C1-3, C1-4]
```
