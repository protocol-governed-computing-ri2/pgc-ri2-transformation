# PPKC_DOMAIN_CAPABILITY_TRANSFORM_V0 — Kind contract: domain capability transform

identity: `platform::PPKC_DOMAIN_CAPABILITY_TRANSFORM_V0`

This contract sets the full rules for every `domain_capability_transform` artifact: a value the domain works out. It reads only its inputs and changes nothing. The machine
generates each one from a domain's ledger, and nobody edits it. Construction checks every such
artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `domain_capability_transform`, code `DBCT`, lane domain behavior |
| **Restates** | Capability Standard (`3d`) |

## Identity

**Each artifact's identity takes the form `<domain>::DBCT_<NAME>_V<version>`.** `<domain>` is
the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.
The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact names what governs it:** the domain profile that judges it. It may never write `governed_by: genesis`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The ledger
question that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `realizes` | Yes | The capability contract it realizes (C-2). An operational artifact names the contract, never the reverse |
| `inputs` | Yes | Each input (C-2) |
| `outputs` | Yes | Each output (C-2) |
| `outcomes` | Yes | Its closed set of outcomes (C-2) |
| `budget` | Yes | The default steps, whether a request may set them, and the maximum (C-2) |
| `determinism` | Yes | Always `deterministic` |
| `imports` | Yes | Always `none`: a transform gets no host imports |
| `provenance` | Yes | The ledger and the confirmed answers it came from, each by question and digest. A trace field |

## Rules within the declaration

**A transform reads only its inputs and returns only its outputs.** It names no component: the runtime binding (`DBRB`) does.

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
  identity: platform::PPKC_DOMAIN_CAPABILITY_TRANSFORM_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: domain_capability_transform
  identity_rules:
    namespace: domain
    pattern: DBCT_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: domain_profile
  fields:
    realizes: {required: true, holds: reference, to_kind: capability_contract}
    inputs: {required: true, holds: field_definitions}
    outputs: {required: true, holds: field_definitions}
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
    budget:
      required: true
      holds: mapping
      fields:
        default_steps: {required: true, holds: number}
        request_may_set: {required: true, holds: yes_no}
        maximum_steps:
          required: true
          holds: either
          options:
            - {holds: number}
            - {holds: fixed, value: unlimited}
    determinism: {required: true, holds: fixed, value: deterministic}
    imports: {required: true, holds: fixed, value: none}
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
