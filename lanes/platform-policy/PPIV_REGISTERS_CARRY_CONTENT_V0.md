# PPIV_REGISTERS_CARRY_CONTENT_V0 — Governed content lives in declared registers

identity: `platform::PPIV_REGISTERS_CARRY_CONTENT_V0`

**Every piece of governed content in a phase document, human answers included, sits in a register
field that the register declares. The register declares each field's admissible values itself,
declares its own emptiness, and makes each entry addressable.** Prose is commentary.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-2, TR-5, TR-5a, TR-25 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

Content in prose cannot be addressed, preserved or compared. A register nobody filled looks the same
as one whose author found nothing, unless emptiness is declared.

## How construction keeps it

Each checklist question is a register entry with a stable code. Its declared options are the
admissible values, and an answer is the marked option. A question with no fitting answer records
`none` explicitly.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Each phase document's declaration | Every governed field has a declared value set, every register states its emptiness, and every entry has an address |
| **Observation** | A checklist answer written as free prose under a question | The phase refuses the document and names the question |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_REGISTERS_CARRY_CONTENT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-2, TR-5, TR-5a, TR-25]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: answer_outside_a_declared_field_is_refused
    structural:
      absent: governed_content_outside_a_register_field
```
