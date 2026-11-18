# PPIV_CATEGORY_DECLARED_V0 — Every kind declares one category and its provenance

identity: `platform::PPIV_CATEGORY_DECLARED_V0`

**The vocabulary gives every kind exactly one semantic category and the provenance values it
permits. Construction takes an artifact's category from its kind's entry, never from its name,
folder or content.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ONTOLOGY_V0` |
| **Requirement** | GO-1, GO-3 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

A category read from a name or content would be a classification nobody declared. Two readers could
classify one artifact two ways.

## How construction keeps it

The vocabulary contract makes `category` and `provenance_values` required in every entry, with a
single category each.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | `platform::PPKC_KIND_VOCABULARY_V0` | Each entry requires one `category` and at least one provenance value |
| **Observation** | A vocabulary entry without `category` | Construction refuses the vocabulary under `platform::PPIV_DECLARATION_FITS_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CATEGORY_DECLARED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ONTOLOGY_V0
  requirement: [GO-1, GO-3]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: entry_without_category_is_refused
    structural:
      absent: category_read_from_name_folder_or_content
```
