# PPKC_PLATFORM_CAPABILITY_SIDE_EFFECT_V0 — Kind contract: platform capability side effect

identity: `platform::PPKC_PLATFORM_CAPABILITY_SIDE_EFFECT_V0`

This contract sets the full rules for every `platform_capability_side_effect` artifact: one platform
capability that changes governed state. The contract closes the side effect's inputs, outcomes and
outputs, says whether it is deterministic, names the state it touches, and binds it to the component
that realizes it. A side effect is effecting by its kind.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `platform_capability_side_effect`, code `PBCS` |
| **Restates** | Capability (`3d`) |

## Identity

**Each artifact's identity takes the form `platform::PBCS_<NAME>_V<version>`.** `<NAME>` names the
capability, such as `WRITE_EVIDENCE`. The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact always names what governs it:** the platform profile that judges it. It may never
write `governed_by: genesis`, even at genesis.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The checklist item
that answers a field, where one does, is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `inputs` | Yes | Each input it takes, defined in the field language. May be empty |
| `outcomes` | Yes | Its closed set of outcomes, at least one. Each names whether it is a failure and the outputs it carries |
| `determinism` | Yes | `deterministic`, or the list of what it captures: `clock`, `random`, `region` or `tier` (B-10) |
| `touches` | Yes | The state it reaches, at least one: the state-and-storage artifact, the store, and whether it reads, writes or both |
| `calls` | Yes | The transforms and side effects it calls. May be empty |
| `binding` | Yes | The digest of the WebAssembly component that realizes it |
| `provenance` | Yes | The seed and checklist items it came from. A trace field |

## Rules that span artifacts

**A side effect touches only declared stores.** Each `touches` entry names a store that the
state-and-storage artifact it points at declares. Construction checks this rule once the first
side effect is written, under an invariant written with it.

**Each outcome appears once**, because `outcomes` is `unique` by outcome.

## References

**`touches` and `calls` are the reference fields.** Each must resolve exactly, to an admitted
artifact of a kind its definition names. `provenance` is a trace field. Construction records it
without resolving it.

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

This kind has no projection of its own. Each artifact appears in the snapshot's kind index and
identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_PLATFORM_CAPABILITY_SIDE_EFFECT_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: platform_capability_side_effect
  identity_rules:
    namespace: platform
    pattern: PBCS_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: platform_profile
  fields:
    inputs:
      required: true
      holds: field_definitions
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
    determinism:
      required: true
      holds: either
      options:
        - {holds: fixed, value: deterministic}
        - holds: mapping
          fields:
            captures: {required: true, holds: list, min_items: 1, of: one_of, values: [clock, random, region, tier]}
    touches:
      required: true
      holds: list
      min_items: 1
      of: mapping
      fields:
        state: {required: true, holds: reference, to_kind: state_and_storage}
        store: {required: true, holds: word}
        access: {required: true, holds: one_of, values: [read, write, read_and_write]}
    calls:
      required: true
      holds: list
      of: reference
      to_kind: [platform_capability_transform, platform_capability_side_effect]
    binding:
      required: true
      holds: mapping
      fields:
        component: {required: true, holds: digest}
    provenance:
      required: true
      holds: mapping
      fields:
        seed: {required: true, holds: identity}
        items: {required: true, holds: list, min_items: 1, of: word}
  closed: true
  trace_fields: [provenance]
  semantic_constraints:
    - touched_store_is_declared
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```
