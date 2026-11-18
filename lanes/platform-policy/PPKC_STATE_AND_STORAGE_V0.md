# PPKC_STATE_AND_STORAGE_V0 — Kind contract: state and storage

identity: `platform::PPKC_STATE_AND_STORAGE_V0`

This contract sets the full rules for every `state_and_storage` artifact: which store classes the
platform offers, the platform's own stores, how many writers a store may have, and how one execution
commits its writes. Construction checks every such artifact against this contract, and refuses
anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `state_and_storage`, code `PBST` |
| **Restates** | Execution Model, governed state (`3a`) |

## Identity

**Each artifact's identity takes the form `platform::PBST_<NAME>_V<version>`.** `<NAME>` names the
platform it serves, such as `LOCAL_UNSIGNED`. The number after `_V` equals the `version` in the
envelope.

## Governance

**Each artifact always names what governs it:** the platform profile that judges it. It may never
write `governed_by: genesis`, even at genesis.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The checklist item
that answers a field, where one does, is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `store_classes` | Yes | The store classes the platform offers, at least one (C3-1) |
| `stores` | Yes | The platform's own stores. Each has a name and a class from `store_classes`. May be empty |
| `writers` | Yes | How many writers a store may have (C3-2) |
| `commit` | Yes | How one execution commits its writes (C3-3) |
| `provenance` | Yes | The seed and checklist items it came from. A trace field |

## Rules within the declaration

**Each store name appears once**, and each store's class is one the platform offers. The field
definitions keep both rules, with `unique` on `stores` and `listed_in` on each store's class.

## References

**The declaration has no reference fields.** `provenance` is a trace field. Construction records it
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
  identity: platform::PPKC_STATE_AND_STORAGE_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: state_and_storage
  identity_rules:
    namespace: platform
    pattern: PBST_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: platform_profile
  fields:
    store_classes:
      required: true
      holds: list
      min_items: 1
      of: one_of
      values: [mutable_record, append_only_log, registry]
    stores:
      required: true
      holds: list
      unique: store
      of: mapping
      fields:
        store: {required: true, holds: word}
        class: {required: true, holds: one_of, values: [mutable_record, append_only_log, registry], listed_in: store_classes}
    writers:
      required: true
      holds: one_of
      values: [one_writer, one_writer_per_partition, one_writer_per_conflict_unit]
    commit:
      required: true
      holds: one_of
      values: [step_by_step, one_transaction_per_execution]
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
