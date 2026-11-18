# PBEF_LOCAL_UNSIGNED_V0 — External effects: local unsigned

identity: `platform::PBEF_LOCAL_UNSIGNED_V0`

This artifact describes which effects beyond governed state the platform allows, and how it governs
an effect that changes the outside world, for the local platform. It describes behavior. The
platform profile judges it.

| | |
|---|---|
| **Kind** | `external_effects`, code `PBEF` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, items C6-1, C6-2 |

## Effects

**The platform allows no effect beyond its own governed state.** It neither observes nor changes the
outside world. (C6-1, C6-2)

## Machine block

```yaml
envelope:
  identity: platform::PBEF_LOCAL_UNSIGNED_V0
  version: 0
  kind: external_effects
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by:
      - platform::PPNP_LOCAL_UNSIGNED_V0
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  effects: none
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C6-1, C6-2]
```
