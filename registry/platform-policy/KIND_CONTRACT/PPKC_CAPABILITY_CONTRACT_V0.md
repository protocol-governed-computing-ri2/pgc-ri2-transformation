# PPKC_CAPABILITY_CONTRACT_V0 — Kind contract: capability contract

identity: `platform::PPKC_CAPABILITY_CONTRACT_V0`

This contract sets the full rules for every `capability_contract` artifact: one step of an operation: its inputs, the blocks it runs, the capability that realizes it, and its outcomes. The machine
generates each one from a domain's ledger, and nobody edits it. Construction checks every such
artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `capability_contract`, code `DBCC`, lane domain behavior |
| **Restates** | Capability Standard (`3d`) |

## Identity

**Each artifact's identity takes the form `<domain>::DBCC_<NAME>_V<version>`.** `<domain>` is
the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.
The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact names what governs it:** the domain profile that judges it. It may never write `governed_by: genesis`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The ledger
question that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `inputs` | Yes | Each input, in the field language (O-1) |
| `blocks` | Yes | The blocks it runs, in order (O-1) |
| `realized_by` | No | The transform or side effect that realizes it (C-2, C-3) |
| `outcomes` | Yes | Its closed set of outcomes, each with its outputs (O-1, C-2) |
| `provenance` | Yes | The ledger and the confirmed answers it came from, each by question and digest. A trace field |

## References

**`provenance` is a trace field.** Construction records it without resolving it. Every other reference resolves to an admitted artifact of the kind its field names.

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

This kind has no projection of its own. Each artifact appears in the snapshot's kind index and
identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_CAPABILITY_CONTRACT_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: capability_contract
  identity_rules:
    namespace: domain
    pattern: DBCC_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: domain_profile
  fields:
    inputs: {required: true, holds: field_definitions}
    blocks: {required: true, holds: list, min_items: 1, of: one_of, values: [check, form, look_up, resolve, read, query, claim, release, write, change, remove, record]}
    realized_by: {required: false, holds: reference, to_kind: [domain_capability_transform, domain_capability_side_effect]}
    outcomes:
      required: true
      holds: list
      min_items: 1
      unique: outcome
      of: mapping
      fields:
        outcome: {required: true, holds: word}
        failure: {required: true, holds: yes_no}
        outputs: {required: true, holds: field_definitions}
    provenance:
      required: true
      holds: mapping
      fields:
        ledger: {required: true, holds: identity}
        answers:
          required: true
          holds: list
          min_items: 1
          of: mapping
          fields:
            question: {required: true, holds: word}
            digest: {required: true, holds: digest}
  closed: true
  trace_fields: [provenance]
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```
