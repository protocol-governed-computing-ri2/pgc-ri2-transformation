# PBBD_LOCAL_UNSIGNED_V0 — Interaction binding: local unsigned

identity: `platform::PBBD_LOCAL_UNSIGNED_V0`

This artifact describes how requests reach the local platform's interaction boundary: which
protocol carries them, how the platform establishes who sent them, and who can reach the boundary.
It describes behavior. The platform profile judges it.

| | |
|---|---|
| **Kind** | `interaction_binding`, code `PBBD` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, items C7-1, C7-2, C7-3 |

## Protocol

**Requests arrive over HTTP.** A local web page, or any HTTP client on the same host, reaches the
boundary. (C7-1)

## Actors

**The caller declares who it is.** The platform runs on one machine with no signing key, so it has
no credential to verify. (C7-2)

## Reach

**Only this host can reach the boundary.** The boundary listens on 127.0.0.1, as the inspector's
web page does. (C7-3)

## Machine block

```yaml
envelope:
  identity: platform::PBBD_LOCAL_UNSIGNED_V0
  version: 0
  kind: interaction_binding
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by:
      - platform::PPNP_LOCAL_UNSIGNED_V0
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  protocols: [http]
  actor_identity: declared_by_caller
  reach: this_host_only
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C7-1, C7-2, C7-3]
```
