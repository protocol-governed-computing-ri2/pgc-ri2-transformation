# PBRO_GOVERNANCE_OF_V0 — Query: what governs one artifact

identity: `platform::PBRO_GOVERNANCE_OF_V0`

This read operation answers what governs one named artifact. A caller gives an identity, and the
read tool returns every artifact that governs it, directly or through the artifacts that govern
those.

| | |
|---|---|
| **Kind** | `read_operation`, code `PBRO` |
| **Lane** | Platform behavior |
| **Authority** | The platform authority |
| **Proposed and accepted by** | The platform architect |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **Seeded from** | `platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0`, item C8-2 |

## What it answers

**It answers what governs what.** It is a query: it follows `governed_by` and `constituted_by` from
the named artifact through the canonical forms, and stops at genesis. It reads no evidence.

## Who may ask

**The platform profile decides.** Under the local profile, only the operator asks, with the read
tool
on the same machine.

## Machine block

```yaml
envelope:
  identity: platform::PBRO_GOVERNANCE_OF_V0
  version: 0
  kind: read_operation
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: [platform::PPNP_LOCAL_UNSIGNED_V0]
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  answers: what_governs_what
  class:
    follows: [governed_by, constituted_by]
  reads: [platform::PPPJ_IDENTITY_INDEX_V0, platform::PPPJ_CANONICAL_FORM_V0]
  evidence: false
  inputs:
    identity: {required: true, holds: identity}
  answer:
    governed_by: {required: true, holds: list, of: identity}
  provenance:
    seed: platform::SEED_BEHAVIOR_LOCAL_UNSIGNED_V0
    items: [C8-2]
```
