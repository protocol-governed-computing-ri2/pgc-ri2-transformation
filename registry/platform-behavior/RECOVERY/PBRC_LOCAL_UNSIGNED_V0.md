# PBRC_LOCAL_UNSIGNED_V0 — Recovery: local unsigned

identity: `platform::PBRC_LOCAL_UNSIGNED_V0`

This artifact describes whether the platform records each execution as a durable attempt, and what
it does with an open attempt when it restarts, for the local platform. It describes behavior. The
two profiles judge it.

| | |
|---|---|
| **Kind** | `recovery`, code `PBRC` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` and `platform::PPEP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, items C4-1, C4-2 |

## Attempts

**The platform records no durable attempt.** The machine fails by crash-stop, so an interrupted run
is
refused whole and never resumed. The state stays as it was before the run. (C4-1)

## Restart

**A restart finds no open attempt,** because the platform records none. (C4-2)

## Machine block

```yaml
envelope:
  identity: platform::PBRC_LOCAL_UNSIGNED_V0
  version: 0
  kind: recovery
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by:
      - platform::PPNP_LOCAL_UNSIGNED_V0
      - platform::PPEP_LOCAL_UNSIGNED_V0
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  attempts: not_recorded
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C4-1, C4-2]
```
