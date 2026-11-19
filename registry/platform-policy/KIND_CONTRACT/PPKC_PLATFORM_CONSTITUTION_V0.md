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
| `standard_revision` | With `enforcement` | The revision of the standard this constitution restates, such as `"06749db"` |
| `enforcement` | No | One decision for each requirement of the restated part. A tool generates the invariants from these decisions. See below |

**`defines` lets a rule check a structure without hiding it in code.** The machine-block
constitution uses it to spell out the envelope. An invariant that checks the envelope reads the
definition there. Construction checks each definition with the same rules it uses for kind
contracts, so every definition is closed.

**`obligations` makes coverage checkable.** Construction collects the obligations of every
admitted constitution. It refuses a constitution whose obligation no admitted invariant cites. A
gap is a finding, never a weaker form of governance (`2f` §4.1).

## The decision table

**`enforcement` holds one row for each requirement of the restated part.** A person writes each
row. `tools/derive_assertions.py` reads the rows and the standard at `standard_revision`, and writes
one invariant for each row, named after its requirement: the row for `KV-8` gives
`platform::PPIV_KV_8_V0`. The generated invariants are derived (GO-9). Nobody edits them.

| Column | Required | What it holds |
|---|---|---|
| `requirement` | Yes | The requirement the row decides, such as `KV-8` |
| `checked` | Yes | Where the rule runs, from the list in `platform::PPKC_PLATFORM_INVARIANT_V0` |
| `refuses_when` | For a refusal | The condition the checker reports when it refuses. Several rows may name one condition, and a refusal then violates each of their invariants |
| `evidence` | Yes | The evidence class: `observational` for a refusal, otherwise `structural`, `comparative` or `derivational` |
| `gap` | For a property | Why no condition refuses it: `pending`, when a later activity or a later slice will refuse it; `by_construction`, when construction's own code makes it hold and a test of construction proves it; or `not_platform`, when the requirement binds the standard rather than a platform |
| `title` | No | A few words that say what the requirement asks, shown beside the invariant's identity in reports |
| `proof` | For `by_construction` | What proves the row: the test of construction that would fail if the requirement broke, or `test to write` while none exists |
| `reason` | No | Why the row is decided this way, in one or two sentences |

## Conditions

**`conditions` states each rule that spans artifacts as data.** Each entry names the condition the
checker reports, when it runs (`over`: on each block in admission, over the admitted closure, or over
the admitted candidates), and the kind it ranges over. Expressions in the condition language
(`doc/CONDITION_LANGUAGE.md`) give optional `let` bindings, an optional `when` guard, an optional
`each` list, the `check` that must hold, an optional `blame` list and the `says` message. The checker
refuses each artifact, and each item, where `check` is false. A condition has exactly one home: the
constitution whose requirement it serves first.

A row without `refuses_when` makes a property. The tool reports each one as a coverage finding,
grouped by its `gap`, because EN-1 asks for an assertion that can refuse. Each row names one
condition at most. Several conditions may still refuse a violation of the same requirement, through
other requirements' rows. The constitution still lists every generated
invariant in `invariants`, and the tool refuses a list that disagrees with the rows.

## References

**`invariants` is the declaration's only reference field.** Each entry must resolve exactly, to an
admitted `platform_invariant`, and that invariant must name this constitution. Construction refuses
the pair if either side is missing (GS-2). The invariant
`platform::PPIV_GS_2_V0` does the refusing.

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
    standard_revision:
      required: false
      holds: word
    enforcement:
      required: false
      holds: list
      min_items: 1
      of: mapping
      fields:
        requirement: {required: true, holds: standard_requirement_id}
        checked: {required: true, holds: word}
        refuses_when: {required: false, holds: word}
        evidence: {required: true, holds: one_of, values: [observational, structural, comparative, derivational]}
        gap: {required: false, holds: one_of, values: [pending, by_construction, not_platform]}
        title: {required: false, holds: text}
        proof: {required: false, holds: text}
        reason: {required: false, holds: text}
    conditions:
      required: false
      holds: list
      min_items: 1
      of: mapping
      fields:
        condition: {required: true, holds: word}
        over: {required: true, holds: one_of, values: [block, closure, candidates]}
        kind: {required: false, holds: kind}
        let:
          required: false
          holds: list
          min_items: 1
          of: mapping
          fields:
            name: {required: true, holds: word}
            value: {required: true, holds: text}
        when: {required: false, holds: text}
        each: {required: false, holds: text}
        check: {required: true, holds: text}
        blame: {required: false, holds: text}
        at: {required: true, holds: word}
        says: {required: true, holds: text}
  closed: true
  trace_fields: []
  versions:
    new_version_when: [restates, obligations, applies_to, defines, invariants, standard_revision, enforcement, conditions]
    same_version_when: [prose]
  projection: none
```
