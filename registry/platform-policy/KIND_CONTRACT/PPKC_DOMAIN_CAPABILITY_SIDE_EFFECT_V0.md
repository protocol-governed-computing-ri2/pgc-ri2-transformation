# PPKC_DOMAIN_CAPABILITY_SIDE_EFFECT_V0 — Kind contract: domain capability side effect

identity: `platform::PPKC_DOMAIN_CAPABILITY_SIDE_EFFECT_V0`

This contract sets the full rules for every `domain_capability_side_effect` artifact: an effect the domain has on its own state or on the outside world. The machine
generates each one from a domain's ledger, and nobody edits it. Construction checks every such
artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `domain_capability_side_effect`, code `DBCS`, lane domain behavior |
| **Restates** | Capability Standard (`3d`) and Domain Profiles (`6c`) §6 |

## Identity

**Each artifact's identity takes the form `<domain>::DBCS_<NAME>_V<version>`.** `<domain>` is
the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.
The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact names what governs it:** the domain profile that judges it. It may never write `governed_by: genesis`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The ledger
question that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `realizes` | Yes | The capability contract it realizes (C-3). An operational artifact names the contract, never the reverse |
| `inputs` | Yes | Each input (C-1, C-3) |
| `outcomes` | Yes | Its closed set of outcomes (C-3) |
| `effect` | Yes | The store it reads or writes, or the external effect and its mode (C-1, C-3) |
| `determinism` | Yes | `deterministic`, or what it captures: `clock`, `random` |
| `idempotent` | Yes | Whether a repeated call changes nothing more (C-3) |
| `imports` | Yes | The host imports its contract names. May be empty |
| `provenance` | Yes | The ledger and the confirmed answers it came from, each by question and digest. A trace field |

## Rules within the declaration

**A copied side effect inherits no authority.** It names no component: the runtime binding (`DBRB`) does.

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
  identity: platform::PPKC_DOMAIN_CAPABILITY_SIDE_EFFECT_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: domain_capability_side_effect
  identity_rules:
    namespace: domain
    pattern: DBCS_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: domain_profile
  fields:
    realizes: {required: true, holds: reference, to_kind: capability_contract}
    inputs: {required: true, holds: field_definitions}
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
    effect:
      required: true
      holds: either
      options:
        - holds: mapping
          fields:
            store: {required: true, holds: word}
            access: {required: true, holds: one_of, values: [read, write, read_and_write]}
        - holds: mapping
          fields:
            external: {required: true, holds: one_of, values: [observing, mutating]}
            mode: {required: true, holds: one_of, values: [append_only, replace]}
            removed_by: {required: false, holds: text}
    determinism:
      required: true
      holds: either
      options:
        - {holds: fixed, value: deterministic}
        - holds: mapping
          fields:
            captures: {required: true, holds: list, min_items: 1, of: one_of, values: [clock, random]}
    idempotent: {required: true, holds: yes_no}
    imports: {required: true, holds: list, of: word}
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
