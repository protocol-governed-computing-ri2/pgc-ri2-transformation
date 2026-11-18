# PBBG_LOCAL_UNSIGNED_V0 — Budget: local unsigned

identity: `platform::PBBG_LOCAL_UNSIGNED_V0`

This artifact describes whether each capability carries a deterministic budget, for the local
platform. It describes behavior. The platform profile judges it.

| | |
|---|---|
| **Kind** | `budget`, code `PBBG` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, items C10-1 |

## Budgets

**No capability carries a budget.** A run takes as long as it takes, and the environment sets no
deadline (B-6). (C10-1)

## Machine block

```yaml
envelope:
  identity: platform::PBBG_LOCAL_UNSIGNED_V0
  version: 0
  kind: budget
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by:
      - platform::PPNP_LOCAL_UNSIGNED_V0
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  budgets: none
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C10-1]
```
