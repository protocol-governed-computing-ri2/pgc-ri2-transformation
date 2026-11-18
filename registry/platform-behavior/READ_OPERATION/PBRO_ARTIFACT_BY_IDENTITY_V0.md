# PBRO_ARTIFACT_BY_IDENTITY_V0 — Read: one artifact by its identity

identity: `platform::PBRO_ARTIFACT_BY_IDENTITY_V0`

This read operation answers what one named artifact declares. A caller gives an identity, and the
read tool returns that artifact's kind and declaration from the snapshot.

| | |
|---|---|
| **Kind** | `read_operation`, code `PBRO` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, item C8-2 |

## What it answers

**It answers what the system contains, about one named artifact.** It is a read: it looks the
identity up in the identity index and returns the artifact's canonical form, and follows no
relation. It reads no evidence.

## Who may ask

**The platform profile decides.** Under the local profile, only the operator asks, with the read
tool
on the same machine.

## Machine block

```yaml
envelope:
  identity: platform::PBRO_ARTIFACT_BY_IDENTITY_V0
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
  reads: [platform::PPPJ_IDENTITY_INDEX_V0, platform::PPPJ_CANONICAL_FORM_V0]
  evidence: false
  inputs:
    identity: {required: true, holds: identity}
  answer:
    kind: {required: true, holds: kind}
    declaration: {required: true, holds: kind_declaration}
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C8-2]
```
