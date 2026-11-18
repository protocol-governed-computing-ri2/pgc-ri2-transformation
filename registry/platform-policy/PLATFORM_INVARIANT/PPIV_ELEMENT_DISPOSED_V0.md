# PPIV_ELEMENT_DISPOSED_V0 — Every declaration field has a role and a disposition

identity: `platform::PPIV_ELEMENT_DISPOSED_V0`

**Every field a kind contract defines has a role and a disposition.** Its row in the contract's
table states its role. Its disposition is one of three: construction resolves it, records it
unresolved, or checks its value.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-12 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

A field whose handling nobody declared would be handled however the code happens to handle it, which
hides a rule in code.

## How construction keeps it

Each kind contract's field definitions mark the reference fields, and `trace_fields` lists the
trace fields. Construction resolves each reference, records each trace field, and checks every
other field's value against its definition.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Every kind contract | Each field holds a reference, is in `trace_fields`, or is checked by value, and has a row in the contract's table |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ELEMENT_DISPOSED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-12]
  form: property
  checked: construction.declaration
  discharge:
    structural:
      absent: contract_field_without_role_or_disposition
```
