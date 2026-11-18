# PPKC_SCHEDULING_V0 — Kind contract: scheduling

identity: `platform::PPKC_SCHEDULING_V0`

This contract sets the full rules for every `scheduling` artifact: how the platform schedules
executions, the unit in which it orders writes, and whether one execution runs independent steps at
the same time. Construction checks every such artifact against this contract, and refuses anything
the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `scheduling`, code `PBSC` |
| **Restates** | Execution Model §13, ordering (`3a`) |

## Identity

**Each artifact's identity takes the form `platform::PBSC_<NAME>_V<version>`.** `<NAME>` names the
platform it serves, such as `LOCAL_UNSIGNED`. The number after `_V` equals the `version` in the
envelope.

## Governance

**Each artifact always names what governs it:** the platform profile and the environment profile
that judge it. It may never write `governed_by: genesis`, even at genesis.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The checklist item
that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `schedule` | Yes | How the platform schedules executions (C2-1) |
| `write_order_unit` | Yes | The unit in which it orders writes to governed state (C2-2) |
| `independent_steps` | Yes | Whether one execution runs independent steps at the same time (C2-3) |
| `provenance` | Yes | The seed and checklist items it came from. A trace field |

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
  identity: platform::PPKC_SCHEDULING_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: scheduling
  identity_rules:
    namespace: platform
    pattern: PBSC_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: platform_profile_and_environment_profile
  fields:
    schedule: {required: true, holds: one_of, values: [serial_one_worker, parallel_several_workers]}
    write_order_unit: {required: true, holds: one_of, values: [whole_store, conflict_unit]}
    independent_steps: {required: true, holds: one_of, values: [never, where_the_workflow_declares_independence]}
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
