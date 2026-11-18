# PBUP_LOCAL_UNSIGNED_V0 — Change and versioning: local unsigned

identity: `platform::PBUP_LOCAL_UNSIGNED_V0`

This artifact describes how the platform moves to a new snapshot, and what happens to stored state
when a store's schema changes, for the local platform. It describes behavior. The platform profile
judges it.

| | |
|---|---|
| **Kind** | `change_and_versioning`, code `PBUP` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, items C11-1, C11-2 |

## Moving to a new snapshot

**The platform stops, then switches.** It finishes or refuses the run in progress, accepts the new
snapshot, and starts again on it. (C11-1)

## Schema changes

**No store's schema may change.** A transformation that would change a schema is refused. (C11-2)

## Machine block

```yaml
envelope:
  identity: platform::PBUP_LOCAL_UNSIGNED_V0
  version: 0
  kind: change_and_versioning
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by:
      - platform::PPNP_LOCAL_UNSIGNED_V0
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  switch: stop_and_switch
  schema_change: not_allowed
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C11-1, C11-2]
```
