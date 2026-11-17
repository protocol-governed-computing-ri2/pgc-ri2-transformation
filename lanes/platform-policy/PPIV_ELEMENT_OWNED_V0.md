# PPIV_ELEMENT_OWNED_V0 — Every field has an owner

identity: `platform::PPIV_ELEMENT_OWNED_V0`

**Every field in a declaration is defined by the contract of the artifact's kind. A field the kind
does not define is refused.** Construction never ignores an unknown field, never passes it through,
and never keeps it as opaque data.

| | |
|---|---|
| **Kind** | `PPIV`, invariant |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-4, MB-11 |
| **Obligation class** | Structural: each declaration checked against its kind's contract |
| **Checked** | At construction, after the kind is confirmed |
| **Accepted by** | The platform architect |

## Why

A field that no contract defines has no meaning anyone accepted. If construction kept it, the field
would mean whatever some later program happened to make of it. That is a rule that no one wrote and
no one accepted. Refusing it keeps every determination traceable to a field someone owns.

## How it refuses

Construction refuses the candidate and names each field its kind does not define, with the kind.

## Evidence that it can refuse

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A `PBPL` declaration holding only the fields the `PBPL` contract defines | Admitted |
| **Refused** | The same declaration with `retry_on_failure: true` added | Refused. The record names `retry_on_failure` and `PBPL` |
| **Mutation** | Construction changed to keep unknown fields as opaque data | The refused case is admitted. So this invariant is what refuses it |
| **Attribution** | The refused case's refusal record | Names `platform::PPIV_ELEMENT_OWNED_V0`, not another invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ELEMENT_OWNED_V0
  version: 0
  kind: PPIV
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-4, MB-11]
  obligation_class: structural
  checked: construction.declaration
  refuses_when: declaration_field_not_defined_by_kind
  evidence:
    admitted: only_contract_fields
    refused: undefined_field_added
    mutation: keep_unknown_fields_as_opaque
    attribution: refusal_record_names_this_invariant
```
