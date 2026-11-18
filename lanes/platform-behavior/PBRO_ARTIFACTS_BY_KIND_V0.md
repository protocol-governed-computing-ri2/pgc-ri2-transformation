# PBRO_ARTIFACTS_BY_KIND_V0 — Read: the artifacts of one kind

identity: `platform::PBRO_ARTIFACTS_BY_KIND_V0`

This read operation lists the artifacts of one kind. A caller gives a kind, and the read tool
returns the identity of every artifact of that kind in the snapshot.

| | |
|---|---|
| **Kind** | `read_operation`, code `PBRO` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, item C8-2 |

## What it answers

**It answers what the system contains, as a list.** It is a read: it returns one entry of the kind
index. It reads no evidence.

## Who may ask

**The platform profile decides.** Under the local profile, only the operator asks, with the read
tool
on the same machine.

## Machine block

```yaml
envelope:
  identity: platform::PBRO_ARTIFACTS_BY_KIND_V0
  version: 0
  kind: read_operation
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: [platform::PPNP_LOCAL_UNSIGNED_V0]
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  answers: what_it_contains
  class: read
  reads: [platform::PPPJ_KIND_INDEX_V0]
  evidence: false
  inputs:
    kind: {required: true, holds: kind}
  answer:
    identities: {required: true, holds: list, of: identity}
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C8-2]
```
