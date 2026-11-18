# PBRO_DETERMINATIONS_ABOUT_V0 — Read: the determinations about one artifact

identity: `platform::PBRO_DETERMINATIONS_ABOUT_V0`

This read operation answers what the platform determined about one named artifact. A caller gives an
identity, and the read tool returns each determination record whose subject is that artifact.

| | |
|---|---|
| **Kind** | `read_operation`, code `PBRO` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, item C8-2 |

## What it answers

**It answers what the system determined.** It is a read: it checks the identity in the identity
index, then returns the matching records from the evidence record. Each record carries its
determinative fields, as `platform::PPEC_V0` classifies them.

## Who may ask

**The platform profile decides.** Under the local profile, only the operator asks, with the read
tool
on the same machine.

## Machine block

```yaml
envelope:
  identity: platform::PBRO_DETERMINATIONS_ABOUT_V0
  version: 0
  kind: read_operation
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: [platform::PPNP_LOCAL_UNSIGNED_V0]
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  answers: what_it_determined
  class: read
  reads: [platform::PPPJ_IDENTITY_INDEX_V0]
  evidence: true
  inputs:
    identity: {required: true, holds: identity}
  answer:
    records:
      required: true
      holds: list
      of: mapping
      fields:
        record_type: {required: true, holds: word}
        consequence: {required: true, holds: word}
        governing_ref: {required: true, holds: identity}
        subject_ref: {required: true, holds: identity}
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C8-2]
```
