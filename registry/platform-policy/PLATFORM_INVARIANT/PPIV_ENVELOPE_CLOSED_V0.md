# PPIV_ENVELOPE_CLOSED_V0 — The envelope holds exactly its listed fields

identity: `platform::PPIV_ENVELOPE_CLOSED_V0`

**Each machine block has two parts, `envelope` and `declaration`. The envelope holds `identity`,
`version`, `kind` and `governance`, and nothing else.** `governance` holds only `authority`,
`governed_by`, `proposed_by`, `accepted_by` and `externality`. Construction refuses a block that
leaves out a required field or adds an unlisted one. The machine-block constitution defines
these fields exactly, in its `defines` field, and construction checks against that definition.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-5, MB-11 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, when it reads an artifact's block |
| **Accepted by** | The platform architect |

## Why

Every rule about identity, version, kind and governance relies on these fields meaning the same thing
in every artifact. If one kind could add an envelope field, or reuse one for its own purpose, the same
field would mean different things in different artifacts. A fixed envelope gives each field one
meaning, whatever the kind.

## How it refuses

Construction refuses a block that has a top-level part other than `envelope` and `declaration`, or an
envelope that misses a required field or adds an unlisted one. The refusal record names the field.
Construction never drops the field and carries on.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A block whose envelope holds exactly `identity`, `version`, `kind` and `governance` | Construction admits it |
| **Refused, extra field** | The same block with `priority: high` added to the envelope | Construction refuses it. The record names `priority` |
| **Refused, missing field** | The same block without `version` | Construction refuses it. The `_V0` in the identity does not count as a version |
| **Mutation** | We change construction to ignore unknown envelope fields | Construction now admits the extra-field case. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_ENVELOPE_CLOSED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ENVELOPE_CLOSED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-5, MB-11]
  form: refusal
  checked: construction.reading
  refuses_when: envelope_field_missing_or_unlisted
  discharge:
    observational:
      admitted: envelope_with_exactly_its_fields
      refused:
        - unlisted_envelope_field
        - version_missing_identity_suffix_present
      mutation: ignore_unknown_envelope_fields
      attribution: refusal_record_names_this_invariant
```
