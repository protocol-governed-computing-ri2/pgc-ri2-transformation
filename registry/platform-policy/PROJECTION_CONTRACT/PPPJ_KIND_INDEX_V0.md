# PPPJ_KIND_INDEX_V0 — Projection contract: kind index

identity: `platform::PPPJ_KIND_INDEX_V0`

The kind index lists, for each kind, its lane, its contract and the identities of its admitted
artifacts. Classification and inspection read it.

| | |
|---|---|
| **Kind** | `projection_contract`, code `PPPJ` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Projection** | `kind_index` |
| **Seeded from** | Checklist item A-5 |

## What it governs

| | |
|---|---|
| **Use** | Finding every artifact of a kind, and the contract that judges it |
| **Source** | The envelope of each admitted artifact, and the kind vocabulary |
| **Carries** | `kind`, `code`, `lane`, `contract`, `identities` |
| **Leaves out** | `declaration`, `prose` |

## How it is derived

1. Read each kind, with its code, lane and contract, from the kind vocabulary.
2. Group the admitted identities by the kind each envelope names.
3. Sort the kinds, and the identities within each kind.

The derivation reads only its source. It reads no clock, no environment and no earlier projection.

## When the derivation refuses

An envelope that names a kind the vocabulary does not list. The index has no row to put it in, and
guessing one would add meaning.

## Machine block

```yaml
envelope:
  identity: platform::PPPJ_KIND_INDEX_V0
  version: 0
  kind: projection_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  projection: kind_index
  use: classification_and_inspection
  source: envelope_of_each_admitted_artifact_and_the_kind_vocabulary
  carries: [kind, code, lane, contract, identities]
  omits: [declaration, prose]
  derivation:
    - read_each_kind_from_the_vocabulary
    - group_admitted_identities_by_the_kind_in_their_envelope
    - sort_kinds_and_identities
  refuses_when: [envelope_names_a_kind_the_vocabulary_omits]
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [A-5]
```
