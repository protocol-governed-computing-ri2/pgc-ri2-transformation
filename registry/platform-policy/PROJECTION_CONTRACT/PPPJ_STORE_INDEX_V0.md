# PPPJ_STORE_INDEX_V0 — Projection contract: store index

identity: `platform::PPPJ_STORE_INDEX_V0`

The store index lists every leaf of the snapshot by digest, with its size. Acceptance reads it to
fetch each leaf's bytes and recompute the digest, so it trusts no recorded value.

| | |
|---|---|
| **Kind** | `projection_contract`, code `PPPJ` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Projection** | `store_index` |
| **Seeded from** | Checklist item A-5 |

## What it governs

| | |
|---|---|
| **Use** | Recomputing every digest from the bytes at acceptance |
| **Source** | Every leaf of the snapshot: each artifact's canonical form, each component and each other projection |
| **Carries** | `digest`, `size`, `leaf_type` |
| **Leaves out** | `identity`, `prose` |

## How it is derived

1. Compute the digest and size of each leaf.
2. Write one entry per digest.
3. Sort the entries by digest.

The derivation reads only its source. It reads no clock, no environment and no earlier projection.

## When the derivation refuses

A leaf that has no bytes to digest. The derivation refuses instead of writing an empty entry.

## Machine block

```yaml
envelope:
  identity: platform::PPPJ_STORE_INDEX_V0
  version: 0
  kind: projection_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  projection: store_index
  use: acceptance
  source: every_leaf_of_the_snapshot
  carries: [digest, size, leaf_type]
  omits: [identity, prose]
  derivation:
    - compute_the_digest_and_size_of_each_leaf
    - write_one_entry_per_digest
    - sort_entries_by_digest
  refuses_when: [leaf_has_no_bytes]
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [A-5]
```
