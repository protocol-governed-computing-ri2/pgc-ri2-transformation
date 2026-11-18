# PPIV_ELEMENT_OWNED_V0 — The kind defines every declaration field

identity: `platform::PPIV_ELEMENT_OWNED_V0`

**The contract of the artifact's kind defines every field in its declaration. Construction refuses
any field the contract does not define.** It never ignores an unknown field, passes it along, or
stores it unread.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-4, MB-11 |
| **Obligation class** | Structural: construction checks each declaration against its kind's contract |
| **Checked** | At construction, after it confirms the kind |
| **Accepted by** | The platform architect |

## Why

Nobody accepted a meaning for a field that no contract defines. If construction kept it, the field
would mean whatever some later program made of it: a rule nobody wrote and nobody accepted. Refusing
it keeps every result traceable to a field someone owns.

## How it refuses

Construction refuses the artifact and names each undefined field, with the kind.

## Evidence that it can refuse

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A `placement` declaration that holds only the fields the `placement` contract defines | Construction admits it |
| **Refused** | The same declaration with `retry_on_failure: true` added | Construction refuses it. The record names `retry_on_failure` and `placement` |
| **Mutation** | We change construction to store unknown fields unread | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_ELEMENT_OWNED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ELEMENT_OWNED_V0
  version: 0
  kind: platform_invariant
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
    refused:
      - undefined_field_added
    mutation: keep_unknown_fields_as_opaque
    attribution: refusal_record_names_this_invariant
```
