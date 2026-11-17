# PPIV_ENVELOPE_CLOSED_V0 — The envelope is closed

identity: `platform::PPIV_ENVELOPE_CLOSED_V0`

**Every machine block has exactly two parts, `envelope` and `declaration`. The envelope holds
`identity`, `version`, `kind` and `governance`, and nothing else.** `governance` holds only
`authority`, `governed_by`, `proposed_by`, `accepted_by` and `externality`. A missing required field
or an extra field is refused.

| | |
|---|---|
| **Kind** | `PPIV`, invariant |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-5, MB-11 |
| **Obligation class** | Logical: a check on each candidate |
| **Checked** | At construction, when a candidate's block is read |
| **Accepted by** | The platform architect |

## Why

Every rule about identity, version, kind and governance relies on these fields meaning the same
thing in every artifact. If one kind could add an envelope field, or reuse one for its own purpose,
the same field would mean different things in different artifacts. A closed envelope keeps one
meaning per field, whatever the kind.

## How it refuses

Construction refuses a candidate whose block has a top-level part other than `envelope` and
`declaration`, or whose envelope misses a required field or holds an unlisted one. The refusal
record names the field. It never drops the field and continues.

## Evidence that it can refuse

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A block whose envelope holds exactly `identity`, `version`, `kind` and `governance` | Admitted |
| **Refused, extra field** | The same block with `priority: high` added to the envelope | Refused. The record names `priority` |
| **Refused, missing field** | The same block with `version` removed | Refused. The `_V0` in its identity does not stand in for it |
| **Mutation** | Construction changed to ignore unknown envelope fields | The extra-field case is admitted. So this invariant is what refuses it |
| **Attribution** | Each refused case's refusal record | Names `platform::PPIV_ENVELOPE_CLOSED_V0`, not another invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ENVELOPE_CLOSED_V0
  version: 0
  kind: PPIV
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-5, MB-11]
  obligation_class: logical
  checked: construction.reading
  refuses_when: envelope_field_missing_or_unlisted
  evidence:
    admitted: envelope_with_exactly_its_fields
    refused:
      - unlisted_envelope_field
      - version_missing_identity_suffix_present
    mutation: ignore_unknown_envelope_fields
    attribution: refusal_record_names_this_invariant
```
