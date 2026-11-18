# PPKC_READ_OPERATION_V0 — Kind contract: read operation

identity: `platform::PPKC_READ_OPERATION_V0`

This contract sets the full rules for every `read_operation` artifact: one question a caller may ask
the platform. A read operation holds no code. The read tool answers it from the projections it
names. The platform profile's read surface decides who may ask.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `read_operation`, code `PBRO` |
| **Restates** | Governed Inspection §4 and §5 (`5b`) |

## Identity

**Each artifact's identity takes the form `platform::PBRO_<NAME>_V<version>`.** `<NAME>` names the
question, such as `ARTIFACT_BY_IDENTITY`. The number after `_V` equals the `version` in the
envelope.

## Governance

**Each artifact always names what governs it:** the platform profile that judges it. It may never
write `governed_by: genesis`, even at genesis.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The checklist item
that answers a field, where one does, is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `answers` | Yes | Which of the four questions it answers: what the system contains, what governs what, what it determined, or what it is (IN-11) |
| `class` | Yes | `read`, or a query with the relations it follows (IN-4) |
| `reads` | Yes | The projection contracts it reads, at least one |
| `evidence` | Yes | Whether it also reads the evidence record |
| `inputs` | Yes | Each input it takes, defined in the field language. May be empty |
| `answer` | Yes | The shape of its answer, defined in the field language |
| `provenance` | Yes | The seed and checklist items it came from. A trace field |

## References

**`reads` is the reference field.** Each entry must resolve exactly, to an admitted projection
contract. `provenance` is a trace field. Construction records it without resolving it.

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

This kind has no projection of its own. Each artifact appears in the snapshot's kind index and
identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_READ_OPERATION_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: read_operation
  identity_rules:
    namespace: platform
    pattern: PBRO_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: platform_profile
  fields:
    answers:
      required: true
      holds: one_of
      values: [what_it_contains, what_governs_what, what_it_determined, what_it_is]
    class:
      required: true
      holds: either
      options:
        - {holds: fixed, value: read}
        - holds: mapping
          fields:
            follows: {required: true, holds: list, min_items: 1, of: one_of, values: [references, governed_by, supersedes, constituted_by]}
    reads:
      required: true
      holds: list
      min_items: 1
      of: reference
      to_kind: projection_contract
    evidence:
      required: true
      holds: yes_no
    inputs:
      required: true
      holds: field_definitions
    answer:
      required: true
      holds: field_definitions
    provenance:
      required: true
      holds: mapping
      fields:
        seed: {required: true, holds: identity}
        items: {required: true, holds: list, min_items: 1, of: word}
  closed: true
  trace_fields: [provenance]
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```
