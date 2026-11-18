# PBST_LOCAL_UNSIGNED_V0 — State and storage: local unsigned

identity: `platform::PBST_LOCAL_UNSIGNED_V0`

This artifact describes how the platform keeps governed state: the store classes it offers, its own
stores, how many writers a store may have, and how one execution commits its writes.

| | |
|---|---|
| **Kind** | `state_and_storage`, code `PBST` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, items C3-1 to C3-3 |

## Store classes

**The platform offers two store classes: mutable records and registries.** A mutable record holds
one value per key and lets an execution replace it. A registry holds entries an execution adds and
never changes. The platform offers no append-only log. (C3-1)

## The platform's own stores

**The platform declares no store of its own yet.** Each store comes with the capability that needs
it (C5), and each domain declares its own stores.

## Writers

**Each store has one writer.** The platform orders every write to a store through that one writer.
(C3-2)

## Commit

**Each execution commits its writes in one transaction.** Either every write of the execution lands,
or none does. An interrupted execution leaves the state as it was. (C3-3)

## Machine block

```yaml
envelope:
  identity: platform::PBST_LOCAL_UNSIGNED_V0
  version: 0
  kind: state_and_storage
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: [platform::PPNP_LOCAL_UNSIGNED_V0]
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  store_classes: [mutable_record, registry]
  stores: []
  writers: one_writer
  commit: one_transaction_per_execution
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C3-1, C3-2, C3-3]
```
