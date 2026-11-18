# PBPL_LOCAL_UNSIGNED_V0 — Placement: local unsigned

identity: `platform::PBPL_LOCAL_UNSIGNED_V0`

This artifact describes where the platform does its work: which roles exist, where each node accepts
a snapshot, which worker runs each execution, and how the platform keeps executions apart. It
describes behavior. The two profiles judge it.

| | |
|---|---|
| **Kind** | `placement`, code `PBPL` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` and `platform::PPEP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, items C1-1 to C1-4 |

## Roles

**The platform has two roles: a worker and an evidence store.** Both run on the one machine the
environment profile allows. The platform needs no other role:

- no boundary role, because it has no interaction boundary;
- no coordinator, because one worker needs no dispatcher;
- no signer, because it holds no signing key. (C1-1)

## Acceptance

**Every node accepts the snapshot before it runs anything.** The one node recomputes the snapshot's
integrity and checks it against the claimed profile. A node runs only a snapshot it has accepted.
(C1-2)

## Assignment

**Any worker may run any execution.** With one worker, every execution runs there. The platform ties
no execution to a domain or to a piece of state. (C1-3)

## Isolation

**Each execution runs in its own WebAssembly instance.** A capability reaches only what its component
imports. One execution sees nothing of another's memory or state. (C1-4)

## What lives elsewhere

The substrate and the number of nodes are deployment settings (C1-5, C1-6). They change where
execution runs, never what it means, so the snapshot leaves them out and so does this artifact.
`platform::DEPLOYMENT_LOCAL_UNSIGNED_V0` holds them: a bare machine with one worker.

## Machine block

```yaml
envelope:
  identity: platform::PBPL_LOCAL_UNSIGNED_V0
  version: 0
  kind: placement
  governance:
    authority: platform::PPAU_PLATFORM_V0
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
