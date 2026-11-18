# PBEV_LOCAL_UNSIGNED_V1 — Evidence: local unsigned

identity: `platform::PBEV_LOCAL_UNSIGNED_V1`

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

**A hash chain protects the evidence log.** Each evidence record carries the digest of the record
before it. A checker recomputes the chain from the first record, so any edit, removal or reordering
shows. The chain needs no key, so the platform still vouches for its own evidence (A-7). (C9-2)

## What changed

This version replaces the one that left the evidence log unprotected. The checklist's answer to
C9-2 changed from no protection to a hash chain.

## Machine block

```yaml
envelope:
  identity: platform::PBEV_LOCAL_UNSIGNED_V1
  version: 1
  kind: platform_evidence
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by:
      - platform::PPNP_LOCAL_UNSIGNED_V0
      - platform::PPEP_LOCAL_UNSIGNED_V0
    proposed_by: platform_architect
    accepted_by: [platform_architect]
    supersedes: platform::PBEV_LOCAL_UNSIGNED_V0
declaration:
  location: per_node
  protection: hash_chain
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C9-1, C9-2]
```
