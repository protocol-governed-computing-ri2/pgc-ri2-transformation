# PPKC_RECORD_FIELD_CLASSIFICATION_V0 — Kind contract: record field classification

identity: `platform::PPKC_RECORD_FIELD_CLASSIFICATION_V0`

This contract sets the full rules for a `record_field_classification` artifact: the list of fields
a determination record holds, and the class of each. Construction checks the classification
against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `record_field_classification`, code `PPEC` |
| **Restates** | Evidence, Attestation & Provenance §5 (`3e`) |

## Identity

**A classification's identity takes the form `platform::PPEC_V<version>`.** The number after `_V`
equals the `version` in the envelope. A platform has one classification, so the name carries no
other part.

## Governance

**At genesis, a classification may write `governed_by: genesis`.** After genesis, a new
classification names the platform profile in `governed_by`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field.

| Field | Required | What it holds |
|---|---|---|
| `requirement` | Yes | The standard's requirements it meets |
| `record_types` | Yes | The activities that write a record |
| `fields` | Yes | One entry per record field: its name, its class, and the records it appears in |
| `unlisted_field` | Yes | Always `never_written` |
| `observational_read_by` | Yes | Always `nothing` |
| `provenance` | Yes | The seed and checklist item it came from. A trace field |

## Rules that span entries

Construction checks three rules across entries. The field definitions keep the first two, with
`unique` on `fields` and `listed_in` on each field's `in`:

1. **Each field appears once.**
2. **Each record type a field names is listed in `record_types`.**
3. **The classification meets the evidence floor.** It lists exactly the fields of the
   determination record that `platform::PPCN_EVIDENCE_V0` defines, and keeps every determinative
   field determinative. The invariant `platform::PPIV_EVIDENCE_FIELDS_CLASSIFIED_V0` refuses a
   classification that falls below the floor.

## References

**The declaration has no reference fields.** `provenance` is a trace field. Construction records it
without resolving it.

## Versions

**A change to `record_types` or `fields` makes a new version.** Moving a field from one class to the
other is such a change. Rewording the prose keeps the same version.

## Projection

A classification has no projection of its own. It appears in the snapshot's kind index and identity
index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_RECORD_FIELD_CLASSIFICATION_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: record_field_classification
  identity_rules:
    namespace: platform
    pattern: PPEC_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: genesis_may_omit
  after_genesis_governed_by: platform_profile
  fields:
    requirement:
      required: true
      holds: list
      min_items: 1
      of: standard_requirement_id
    record_types:
      required: true
      holds: list
      min_items: 1
      of: one_of
      values: [transformation, construction, acceptance, execution, derivation]
    fields:
      required: true
      holds: list
      min_items: 1
      unique: field
      of: mapping
      fields:
        field: {required: true, holds: word}
        class: {required: true, holds: one_of, values: [determinative, observational]}
        in:
          required: true
          holds: either
          options:
            - {holds: fixed, value: every_record}
            - {holds: list, min_items: 1, of: one_of, values: [transformation, construction, acceptance, execution, derivation], listed_in: record_types}
    unlisted_field:
      required: true
      holds: fixed
      value: never_written
    observational_read_by:
      required: true
      holds: fixed
      value: nothing
    provenance:
      required: true
      holds: mapping
      fields:
        seed: {required: true, holds: identity}
        items: {required: true, holds: list, min_items: 1, of: word}
  closed: true
  references: []
  trace_fields: [provenance]
  versions:
    new_version_when: [record_types, fields]
    same_version_when: [prose]
  projection: none
```
