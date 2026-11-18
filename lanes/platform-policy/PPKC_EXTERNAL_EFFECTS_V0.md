# PPKC_EXTERNAL_EFFECTS_V0 — Kind contract: external effects

identity: `platform::PPKC_EXTERNAL_EFFECTS_V0`

This contract sets the full rules for every `external_effects` artifact: which effects beyond
governed state the platform allows, and how it governs an effect that changes the outside world.
Construction checks every such artifact against this contract, and refuses anything the contract
does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `external_effects`, code `PBEF` |
| **Restates** | Capability §5.2 and Architectural Invariants AI-13 |

## Identity

**Each artifact's identity takes the form `platform::PBEF_<NAME>_V<version>`.** `<NAME>` names the
platform it serves, such as `LOCAL_UNSIGNED`. The number after `_V` equals the `version` in the
envelope.

## Governance

**Each artifact always names what governs it:** the platform profile that judges it. It may never
write `governed_by: genesis`, even at genesis.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The checklist item
that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `effects` | Yes | `none`, observing only, or observing and changing the outside world with intent, receipt and reconcile (C6-1, C6-2) |
| `provenance` | Yes | The seed and checklist items it came from. A trace field |

## Rules within the declaration

**An effect that changes the outside world always runs under intent, receipt and reconcile.**
`effects` is `none`, a mapping with `observing` alone, or a mapping that also holds `mutating`. The
only allowed value of `mutating` is `intent_receipt_and_reconcile`.

## References

**The declaration has no reference fields.** The envelope's `governed_by` carries the profiles that
judge it. `provenance` is a trace field. Construction records it without resolving it.

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

This kind has no projection of its own. Each artifact appears in the snapshot's kind index and
identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_EXTERNAL_EFFECTS_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: external_effects
  identity_rules:
    namespace: platform
    pattern: PBEF_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: platform_profile
  fields:
    effects:
      required: true
      holds: either
      options:
        - {holds: fixed, value: none}
        - holds: mapping
          fields:
            observing: {required: true, holds: fixed, value: true}
        - holds: mapping
          fields:
            observing: {required: true, holds: yes_no}
            mutating: {required: true, holds: fixed, value: intent_receipt_and_reconcile}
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
