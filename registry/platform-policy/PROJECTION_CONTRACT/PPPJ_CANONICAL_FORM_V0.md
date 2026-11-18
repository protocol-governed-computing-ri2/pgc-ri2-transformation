# PPPJ_CANONICAL_FORM_V0 — Projection contract: canonical form

identity: `platform::PPPJ_CANONICAL_FORM_V0`

The canonical form is the one exact byte form of each artifact's machine block. Every digest is
computed over it, so the same meaning always gives the same digest, and editing prose or
reformatting changes none (D1).

| | |
|---|---|
| **Kind** | `projection_contract`, code `PPPJ` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Projection** | `canonical_form` |
| **Seeded from** | Checklist item A-5 |

## What it governs

| | |
|---|---|
| **Use** | The input to every digest, and so to the snapshot identity |
| **Source** | The machine block of each admitted artifact |
| **Carries** | `envelope`, `declaration` |
| **Leaves out** | `prose`, `comments`, `formatting`, `file_name`, `folder` |

## How it is derived

1. Parse the machine block.
2. Write each mapping with its keys sorted.
3. Write each value in its one form: one way to write a word, a number or yes/no.
4. Encode the result as UTF-8.

The derivation reads only its source. It reads no clock, no environment and no earlier projection.

## When the derivation refuses

A value that a reader could take two ways, such as a bare `yes` that might be a word or a yes/no.
The derivation refuses instead of choosing one.

## Machine block

```yaml
envelope:
  identity: platform::PPPJ_CANONICAL_FORM_V0
  version: 0
  kind: projection_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  projection: canonical_form
  use: digests_and_identity
  source: machine_block_of_each_admitted_artifact
  carries: [envelope, declaration]
  omits: [prose, comments, formatting, file_name, folder]
  derivation:
    - parse_the_machine_block
    - write_each_mapping_with_keys_sorted
    - write_each_scalar_in_its_one_form
    - encode_as_utf8
  refuses_when: [value_has_more_than_one_reading]
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [A-5]
```
