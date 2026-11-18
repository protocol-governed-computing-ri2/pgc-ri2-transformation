# PPPJ_IDENTITY_INDEX_V0 — Projection contract: identity index

identity: `platform::PPPJ_IDENTITY_INDEX_V0`

The identity index maps each identity to the digest of its artifact's canonical form. Resolution
looks a reference up here, and finds exactly one artifact or none (D2, ID-14).

| | |
|---|---|
| **Kind** | `projection_contract`, code `PPPJ` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Projection** | `identity_index` |
| **Seeded from** | Checklist item A-5 |

## What it governs

| | |
|---|---|
| **Use** | Resolving every reference by exact lookup |
| **Source** | The canonical form of each admitted artifact |
| **Carries** | `identity`, `kind`, `canonical_form_digest` |
| **Leaves out** | `declaration`, `prose` |

## How it is derived

1. Read the identity and kind from each envelope.
2. Compute the digest of each canonical form.
3. Write one entry per identity.
4. Sort the entries by identity.

The derivation reads only its source. It reads no clock, no environment and no earlier projection.

## When the derivation refuses

Two artifacts that carry one identity. The index could hold only one of them, so the derivation
refuses instead of picking.

## Machine block

```yaml
envelope:
  identity: platform::PPPJ_IDENTITY_INDEX_V0
  version: 0
  kind: projection_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  projection: identity_index
  use: resolution
  source: canonical_form_of_each_admitted_artifact
  carries: [identity, kind, canonical_form_digest]
  omits: [declaration, prose]
  derivation:
    - read_identity_and_kind_from_each_envelope
    - compute_the_digest_of_each_canonical_form
    - write_one_entry_per_identity
    - sort_entries_by_identity
  refuses_when: [two_artifacts_share_an_identity]
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [A-5]
```
