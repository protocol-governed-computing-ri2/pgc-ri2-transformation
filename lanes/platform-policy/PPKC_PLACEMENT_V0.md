# PPKC_PLACEMENT_V0 — Kind contract: placement

identity: `platform::PPKC_PLACEMENT_V0`

This contract sets the full rules for every `placement` artifact: which roles a platform runs, where
nodes accept a snapshot, which worker runs each execution, and how executions stay apart. Placement
is platform behavior, but its contract is platform policy: policy decides what a behavior artifact
may say. Construction checks every placement against this contract, and refuses anything the
contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `placement`, code `PBPL` |
| **Restates** | Execution Environment Profiles §3, placement (`6b`) |

## Identity

**Each placement's identity takes the form `platform::PBPL_<NAME>_V<version>`.** `<NAME>` names the
platform it serves, such as `LOCAL_UNSIGNED`. The number after `_V` equals the `version` in the
envelope.

## Governance

**A placement always names what governs it:** the platform profile and the environment profile that
judge it. It may never write `governed_by: genesis`, even at genesis.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The checklist item
that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `roles` | Yes | The node roles the platform runs, at least one (C1-1) |
| `acceptance_location` | Yes | Which nodes accept a snapshot (C1-2) |
| `assignment` | Yes | Which worker runs each execution (C1-3) |
| `isolation` | Yes | What keeps one execution apart from another (C1-4) |
| `provenance` | Yes | The seed and checklist items it came from. A trace field |

## Rules that span artifacts

**The environment profile allows every role.** Construction refuses a placement whose roles the
governing environment profile rules out. For example, a single-node environment allows no
coordinator.

## References

**The declaration has no reference fields.** The envelope's `governed_by` carries the profiles that
judge it. `provenance` is a trace field. Construction records it without resolving it.

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

A placement has no projection of its own. It appears in the snapshot's kind index and identity
index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_PLACEMENT_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: placement
  identity_rules:
    namespace: platform
    pattern: PBPL_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: platform_profile_and_environment_profile
  fields:
    roles:
      required: true
      holds: list
      min_items: 1
      of: one_of
      values: [boundary, coordinator, worker, evidence_store, signer]
    acceptance_location:
      required: true
      holds: one_of
      values: [every_node, the_coordinator]
    assignment:
      required: true
      holds: one_of
      values: [any_worker, pinned_by_domain, pinned_by_conflict_unit]
    isolation:
      required: true
      holds: one_of
      values: [process, container, wasm_instance_per_execution]
    provenance:
      required: true
      holds: mapping
      fields:
        seed: {required: true, holds: identity}
        items: {required: true, holds: list, min_items: 1, of: word}
  closed: true
  references: []
  trace_fields: [provenance]
  semantic_constraints:
    - environment_profile_allows_every_role
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```
