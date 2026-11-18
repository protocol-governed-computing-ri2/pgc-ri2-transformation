# PBRO_SNAPSHOT_SELF_V0 — Read: what the snapshot is

identity: `platform::PBRO_SNAPSHOT_SELF_V0`

This read operation answers what the platform is. The read tool returns the snapshot's identity, the
digest of each constituent, and the profile the snapshot claims.

| | |
|---|---|
| **Kind** | `read_operation`, code `PBRO` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, item C8-2 |

## What it answers

**It answers what the system is (SN-5).** It is a read: it returns the store index and the claimed
profile from the identity index. It takes no input and reads no evidence.

## Who may ask

**The platform profile decides.** Under the local profile, only the operator asks, with the read
tool
on the same machine.

## Machine block

```yaml
envelope:
  identity: platform::PBRO_SNAPSHOT_SELF_V0
  version: 0
  kind: read_operation
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: [platform::PPNP_LOCAL_UNSIGNED_V0]
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  answers: what_it_is
  class: read
  reads: [platform::PPPJ_STORE_INDEX_V0, platform::PPPJ_IDENTITY_INDEX_V0]
  evidence: false
  inputs: {}
  answer:
    snapshot: {required: true, holds: digest}
    constituents: {required: true, holds: list, of: digest}
    claimed_profile: {required: true, holds: identity}
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C8-2]
```
