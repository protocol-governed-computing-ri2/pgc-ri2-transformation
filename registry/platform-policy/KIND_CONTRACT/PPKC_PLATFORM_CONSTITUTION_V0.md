# PPKC_PLATFORM_CONSTITUTION_V0 — Kind contract: platform constitution

identity: `platform::PPKC_PLATFORM_CONSTITUTION_V0`

This contract sets the full rules for every `platform_constitution` artifact. A constitution takes
one part of the standard, decides how each of its requirements is enforced, and may define a
structure those rules check. Construction checks every constitution against this contract, and refuses anything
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
| `applies_to` | Yes | The lanes whose artifacts its rules govern, as a stated set: at least one of `platform_policy`, `platform_behavior`, `domain_policy` and `domain_behavior`. A scope is never "everything" (CA-7). Each row's `checked` says when its rule runs |
| `defines` | No | Structures its conditions check, written in the field language of `platform::PPKC_KIND_CONTRACT_V0`. Most constitutions leave it out |
| `standard_revision` | Yes | The revision of the standard this constitution restates, such as `"06749db"` |
| `enforcement` | Yes | One row for each requirement of the restated part. Each row is the rule in force for its requirement. See below |

**`defines` lets a rule check a structure without hiding it in code.** The machine-block
constitution uses it to spell out the envelope. A condition that checks the envelope reads the
definition there. Construction checks each definition with the same rules it uses for kind
contracts, so every definition is closed.

**`enforcement` makes coverage checkable.** Each row's requirement is an obligation of this
constitution, and the row's condition is its assertion. Construction refuses a row that names
neither a condition nor a gap (EN-1). A gap is a finding, never a weaker form of governance
(`2f` §4.1).

## The decision table

**`enforcement` holds one row for each requirement of the restated part.** A person writes each
row. `tools/check_rows.py` checks the rows against the standard at `standard_revision`, and
writes a reading view that joins each row with the standard's text. A refusal names a row by its
constitution and requirement: `platform::PPCN_KIND_VOCABULARY_V0#KV-8`.

| Column | Required | What it holds |
|---|---|---|
| `requirement` | Yes | The requirement the row decides, such as `KV-8` |
| `checked` | Yes | Where the rule runs, from the list in the machine block below |
| `refuses_when` | For a refusal | The condition the checker reports when it refuses. Several rows may name one condition, and a refusal then violates each of those rows |
| `evidence` | Yes | The evidence class: `observational` for a refusal, otherwise `structural`, `comparative` or `derivational` |
| `gap` | For a property | Why no condition refuses it: `pending`, when a later activity or a later slice will refuse it; `by_construction`, when construction's own code makes it hold and a test of construction proves it; or `not_platform`, when the requirement binds the standard rather than a platform |
| `title` | No | A few words that say what the requirement asks, shown beside the row in reports |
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
other requirements' rows.

## References

**The declaration holds no reference field.** Each rule lives in its own constitution's row, so
no other artifact cites it, and no second perspective can disagree with it.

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
    applies_to:
      required: true
      holds: list
      min_items: 1
      of: one_of
      values: [platform_policy, platform_behavior, domain_policy, domain_behavior]
    defines:
      required: false
      holds: field_definitions
    standard_revision:
      required: true
      holds: word
    enforcement:
      required: true
      holds: list
      min_items: 1
      of: mapping
      fields:
        requirement: {required: true, holds: standard_requirement_id}
        checked:
          required: true
          holds: one_of
          values:
            - construction.reading
            - construction.admission
            - construction.classification
            - construction.declaration
            - construction.normalization
            - construction.resolution
            - construction.composition
            - construction.determination
            - construction.structure
            - construction.projection
            - construction.materialization
            - construction.verification
            - construction.attestation
            - construction.throughout
            - sealing
            - acceptance
            - execution
            - transformation
            - inspection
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
    new_version_when: [restates, applies_to, defines, standard_revision, enforcement, conditions]
    same_version_when: [prose]
  projection: none
```
