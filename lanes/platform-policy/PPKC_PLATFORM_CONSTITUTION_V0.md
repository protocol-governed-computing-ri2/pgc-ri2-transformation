# PPKC_PLATFORM_CONSTITUTION_V0 — Kind contract: platform constitution

identity: `platform::PPKC_PLATFORM_CONSTITUTION_V0`

This contract sets the full rules for every `platform_constitution` artifact. A constitution takes
one part of the standard, names the invariants that enforce it, and may define a structure those
invariants check. Construction checks every constitution against this contract, and refuses anything
the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `platform_constitution`, code `PPCN` |
| **Restates** | Machine Block §9 (`2c`) |

## Identity

**Each constitution's identity takes the form `platform::PPCN_<NAME>_V<version>`.** `<NAME>` names
the part of the standard it covers, such as `IDENTITY` or `MACHINE_BLOCK`. The number after `_V`
equals the `version` in the envelope.

## Governance

**At genesis, a constitution may write `governed_by: genesis`.** After genesis, every new
constitution names the platform profile in `governed_by`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field.

| Field | Required | What it holds |
|---|---|---|
| `restates` | Yes | The part of the standard this constitution covers, such as `4c` |
| `obligations` | Yes | Every requirement of that part, such as `[ID-1, ID-2]`. Each one needs an invariant that cites it (EN-1) |
| `applies_to` | Yes | The lanes whose artifacts its rules govern, as a stated set: at least one of `platform_policy`, `platform_behavior`, `domain_policy` and `domain_behavior`. A scope is never "everything" (CA-7). Each invariant's `checked` says when its rule runs |
| `defines` | No | Structures its invariants check, written in the field language of `platform::PPKC_KIND_CONTRACT_V0`. Most constitutions leave it out |
| `invariants` | Yes | The invariants that enforce this constitution, at least one |

**`defines` lets a rule check a structure without hiding it in code.** The machine-block
constitution uses it to spell out the envelope. An invariant that checks the envelope reads the
definition there. Construction checks each definition with the same rules it uses for kind
contracts, so every definition is closed.

**`obligations` makes coverage checkable.** Construction collects the obligations of every
admitted constitution. It refuses a constitution whose obligation no admitted invariant cites. A
gap is a finding, never a weaker form of governance (`2f` §4.1).

## References

**`invariants` is the declaration's only reference field.** Each entry must resolve exactly, to an
admitted `platform_invariant`, and that invariant must name this constitution. Construction refuses
the pair if either side is missing (GS-2).

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version. A new version re-checks every artifact the constitution's rules apply to.

## Projection

A constitution has no projection of its own. It appears in the snapshot's kind index and identity
index like every artifact.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_PLATFORM_CONSTITUTION_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: platform_constitution
  identity_rules:
    namespace: platform
    pattern: PPCN_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: genesis_may_omit
  after_genesis_governed_by: platform_profile
  fields:
    restates:
      required: true
      holds: word
    obligations:
      required: true
      holds: list
      min_items: 1
      of: standard_requirement_id
    applies_to:
      required: true
      holds: list
      min_items: 1
      of: one_of
      values: [platform_policy, platform_behavior, domain_policy, domain_behavior]
    defines:
      required: false
      holds: field_definitions
    invariants:
      required: true
      holds: list
      of: reference
      to_kind: platform_invariant
      min_items: 1
  closed: true
  references: [invariants]
  trace_fields: []
  semantic_constraints:
    - each_listed_invariant_names_this_constitution
  versions:
    new_version_when: [restates, obligations, applies_to, defines, invariants]
    same_version_when: [prose]
  projection: none
```
