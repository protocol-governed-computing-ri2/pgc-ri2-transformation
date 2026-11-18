# PBEV_LOCAL_UNSIGNED_V0 — Evidence: local unsigned

identity: `platform::PBEV_LOCAL_UNSIGNED_V0`

This artifact describes where the platform keeps evidence and what protects the evidence log from
changes, for the local platform. It describes behavior. The two profiles judge it.

| | |
|---|---|
| **Kind** | `platform_evidence`, code `PBEV` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` and `platform::PPEP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, items C9-1, C9-2 |

## Where evidence lives

**Each node keeps its own evidence.** The one machine holds the evidence store. (C9-1)

## Protection

**Nothing protects the evidence log from changes.** The platform holds no signing key, and it
vouches
for its own evidence (A-7). A checker trusts the operator of the machine. (C9-2)

## Machine block

```yaml
envelope:
  identity: platform::PBEV_LOCAL_UNSIGNED_V0
  version: 0
  kind: platform_evidence
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by:
      - platform::PPNP_LOCAL_UNSIGNED_V0
      - platform::PPEP_LOCAL_UNSIGNED_V0
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  location: per_node
  protection: none
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C9-1, C9-2]
```
