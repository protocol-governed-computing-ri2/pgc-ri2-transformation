# PPKC_PLATFORM_CAPABILITY_TRANSFORM_V0 — Kind contract: platform capability transform

identity: `platform::PPKC_PLATFORM_CAPABILITY_TRANSFORM_V0`

This contract sets the full rules for every `platform_capability_transform` artifact: one platform
capability that computes and changes nothing. The contract closes the transform's inputs, outcomes
and outputs, says whether it is deterministic, and binds it to the component that realizes it. A
transform is non-effecting by its kind, so it declares no effect.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `platform_capability_transform`, code `PBCT` |
| **Restates** | Capability (`3d`) |

## Identity

**Each artifact's identity takes the form `platform::PBCT_<NAME>_V<version>`.** `<NAME>` names the
capability, such as `EVIDENCE_EXPIRY_DUE`. The number after `_V` equals the `version` in the
envelope.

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
| `calls` | Yes | The transforms it calls. Only transforms. May be empty |
| `binding` | Yes | The digest of the WebAssembly component that realizes it |
| `provenance` | Yes | The seed and checklist items it came from. A trace field |

## Rules within the declaration

**A transform calls only transforms.** The field definition of `calls` points only at
`platform_capability_transform`, so no chain of calls can reach a side effect. The invariant
`platform::PPIV_NON_EFFECTING_STAYS_PURE_V0` refuses a transform that calls anything else.

**Each outcome appears once**, because `outcomes` is `unique` by outcome.

## References

**`calls` is the reference field.** Each entry must resolve exactly, to an admitted transform.
`provenance` is a trace field. Construction records it without resolving it.

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

This kind has no projection of its own. Each artifact appears in the snapshot's kind index and
identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_PLATFORM_CAPABILITY_TRANSFORM_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: platform_capability_transform
  identity_rules:
    namespace: platform
    pattern: PBCT_<NAME>_V<version>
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
    calls:
      required: true
      holds: list
      of: reference
      to_kind: platform_capability_transform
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
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```
