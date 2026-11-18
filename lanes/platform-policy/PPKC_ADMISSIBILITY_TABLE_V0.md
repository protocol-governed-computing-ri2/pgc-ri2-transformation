# PPKC_ADMISSIBILITY_TABLE_V0 — Kind contract: admissibility table

identity: `platform::PPKC_ADMISSIBILITY_TABLE_V0`

This contract sets the full rules for an `admissibility_table` artifact: the roles a value can fill
in a decision, and the sources allowed for each role. Construction checks the table against this
contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `admissibility_table`, code `PPAD` |
| **Restates** | No ambient authority, AI-2 (`1c`), and evidence as output only, EV-4 (`3e`) |

## Identity

**A table's identity takes the form `platform::PPAD_V<version>`.** The number after `_V` equals the
`version` in the envelope. A platform has one table, so the name carries no other part.

## Governance

**At genesis, a table may write `governed_by: genesis`.** After genesis, a new table names the
platform profile in `governed_by`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field.

| Field | Required | What it holds |
|---|---|---|
| `requirement` | Yes | The standard's requirements it meets |
| `roles` | Yes | One entry per role: the role and its allowed sources |
| `fills_no_role` | Yes | Always `evidence` and `observational_content` |
| `unlisted_source` | Yes | Always `refused` |
| `provenance` | Yes | The seed and checklist item it came from. A trace field |

The field definitions give each role the sources it may draw from:

| Role | May draw from |
|---|---|
| `rule` | `policy` |
| `rule_parameter` | `policy`, `governed_state` |
| `proposal_content` | `requester` |
| `captured_input` | `declared_capture` |

A table may narrow these lists and never widen them. It cannot name evidence or observational
content as a source.

## Rules that span entries

The field definitions keep three rules across entries:

1. **Each role appears once,** because `roles` is `unique` by role, and all four appear, because it
   needs four items.
2. **The requester supplies no rule and no rule parameter.**
3. **Only `captured_input` may name `declared_capture`.**

## References

**The declaration has no reference fields.** `provenance` is a trace field. Construction records it
without resolving it.

## Versions

**A change to `roles` makes a new version.** Rewording the prose keeps the same version.

## Projection

A table has no projection of its own. It appears in the snapshot's kind index and identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_ADMISSIBILITY_TABLE_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: admissibility_table
  identity_rules:
    namespace: platform
    pattern: PPAD_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: genesis_may_omit
  after_genesis_governed_by: platform_profile
  fields:
    requirement:
      required: true
      holds: list
      min_items: 1
      of: standard_requirement_id
    roles:
      required: true
      holds: list
      min_items: 4
      unique: role
      of: either
      options:
        - holds: mapping
          fields:
            role: {required: true, holds: fixed, value: rule}
            sources: {required: true, holds: list, min_items: 1, of: one_of, values: [policy]}
        - holds: mapping
          fields:
            role: {required: true, holds: fixed, value: rule_parameter}
            sources: {required: true, holds: list, min_items: 1, of: one_of, values: [policy, governed_state]}
        - holds: mapping
          fields:
            role: {required: true, holds: fixed, value: proposal_content}
            sources: {required: true, holds: list, min_items: 1, of: one_of, values: [requester]}
        - holds: mapping
          fields:
            role: {required: true, holds: fixed, value: captured_input}
            sources: {required: true, holds: list, min_items: 1, of: one_of, values: [declared_capture]}
    fills_no_role:
      required: true
      holds: fixed
      value: [evidence, observational_content]
    unlisted_source:
      required: true
      holds: fixed
      value: refused
    provenance:
      required: true
      holds: mapping
      fields:
        seed: {required: true, holds: identity}
        items: {required: true, holds: list, min_items: 1, of: word}
  closed: true
  references: []
  trace_fields: [provenance]
  versions:
    new_version_when: [roles]
    same_version_when: [prose]
  projection: none
```
