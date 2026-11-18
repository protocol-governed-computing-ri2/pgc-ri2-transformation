# PPKC_PROJECTION_CONTRACT_V0 — Kind contract: projection contract

identity: `platform::PPKC_PROJECTION_CONTRACT_V0`

This contract sets the full rules for every `projection_contract` artifact. A projection contract
governs one projection: what it derives from, what it carries and leaves out, how the derivation
works, and when the derivation refuses. Construction checks every projection contract against this
contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `projection_contract`, code `PPPJ` |
| **Restates** | Projection §3.1 (`4b`) |

## Identity

**Each projection contract's identity takes the form `platform::PPPJ_<NAME>_V<version>`.** `<NAME>`
is the projection's name in capitals, such as `KIND_INDEX` for `kind_index`. The number after `_V`
equals the `version` in the envelope.

## Governance

**At genesis, a projection contract may write `governed_by: genesis`.** After genesis, a new
projection contract names the platform profile in `governed_by`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field.

| Field | Required | What it holds |
|---|---|---|
| `projection` | Yes | The projection this contract governs, by the name the profile uses |
| `use` | Yes | What the projection is for |
| `source` | Yes | The governed information it derives from |
| `carries` | Yes | What it carries, at least one item |
| `omits` | Yes | What it leaves out on purpose. May be empty |
| `derivation` | Yes | The steps that produce it from the source, in order |
| `refuses_when` | Yes | Where the source leaves something open, so the derivation refuses instead of choosing (PJ-5). May be empty |
| `provenance` | Yes | The seed and checklist item it came from. A trace field |

`carries` and `omits` together make an omission checkable. A projection that lacks something in
`carries` breaks its contract. A projection that lacks something in `omits` works as declared
(`4b` §4.1).

## Rules that span artifacts

Construction checks two rules the field definitions alone cannot show:

1. **Each projection has at most one contract.**
2. **The name in the identity matches `projection`.**

## References

**The declaration has no reference fields.** `provenance` is a trace field. Construction records it
without resolving it.

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

A projection contract has no projection of its own. It appears in the snapshot's kind index and
identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_PROJECTION_CONTRACT_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: projection_contract
  identity_rules:
    namespace: platform
    pattern: PPPJ_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: genesis_may_omit
  after_genesis_governed_by: platform_profile
  fields:
    projection:
      required: true
      holds: one_of
      values: [canonical_form, kind_index, identity_index, store_index, execution_plan, boundary_table, read_surface, closure_table]
    use:
      required: true
      holds: word
    source:
      required: true
      holds: word
    carries:
      required: true
      holds: list
      min_items: 1
      of: word
    omits:
      required: true
      holds: list
      of: word
    derivation:
      required: true
      holds: list
      min_items: 1
      of: word
    refuses_when:
      required: true
      holds: list
      of: word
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
    - one_contract_per_projection
    - identity_name_matches_projection
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```
