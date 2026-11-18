# PPKC_KIND_CONTRACT_V0 — Kind contract: kind contract

identity: `platform::PPKC_KIND_CONTRACT_V0`

This contract sets the rules every kind contract follows, including this one. A kind contract tells
construction what an artifact of one kind may hold. This contract tells construction what a kind
contract may hold. Construction checks this contract against itself, and refuses it if it breaks
its own rules.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `kind_contract`, code `PPKC` |
| **Restates** | Machine Block §9 to §12 (`2c`) and Kind Vocabulary §3 and §5.1 (`2d`) |

## Identity

**Each kind contract's identity takes the form `platform::PPKC_<NAME>_V<version>`.** `<NAME>` is the
kind's full name in capitals, such as `PLATFORM_INVARIANT`. The number after `_V` equals the
`version` in the envelope.

## Governance

**At genesis, a kind contract may write `governed_by: genesis`.** After genesis, every new contract
names the kind vocabulary in `governed_by`.

## The declaration

A contract's declaration holds exactly these fields. Construction refuses any other field.

| Field | Required | What it holds |
|---|---|---|
| `contract_for` | Yes | The full name of the kind this contract governs |
| `identity_rules` | Yes | The namespace, the identity pattern, the characters a name may use, and whether the `_V` number must equal the version |
| `governance_assertion` | Yes | `genesis_may_omit` or `required`. It must match the kind vocabulary |
| `after_genesis_governed_by` | No | What an artifact of this kind names in `governed_by` after genesis |
| `fields` | Yes | Every field the kind's declaration may hold, each with its definition |
| `closed` | Yes | Always `true`. A declaration holds only the fields listed |
| `references` | Yes | The fields that point at other admitted artifacts. Construction resolves each one exactly. The list may be empty |
| `trace_fields` | Yes | The fields that point at things outside the snapshot, such as a seed. Construction records them and never resolves them. The list may be empty |
| `semantic_constraints` | No | Named rules that need more than the field definitions, such as "both ends name each other" |
| `versions` | Yes | Which changes make a new version, and which keep the same one |
| `projection` | Yes | The kind's own projection, or `none` |

## How a field is defined

Each entry under `fields` names one field and says what it may hold. Every definition has
`required` and `holds`. Some kinds of value need one more entry:

| `holds` | Means | Also needs |
|---|---|---|
| `word` | One word or phrase, joined by underscores | — |
| `number` | A whole number | — |
| `yes_no` | `true` or `false` | — |
| `identity` | An artifact's own identity, in the form `<namespace>::<IDENTITY>` | — |
| `kind` | The full name of a kind the vocabulary lists | — |
| `standard_requirement_id` | A requirement of the standard, such as `ID-14` | — |
| `reference` | The identity of an admitted artifact | `to_kind`: the kind it must point at, or `any` |
| `either` | A value that matches exactly one of several definitions | `options`: those definitions |
| `kind_declaration` | A declaration, as the artifact's own kind contract defines it | — |
| `one_of` | One value from a fixed list | `values`: the list |
| `fixed` | Exactly one allowed value | `value`: that value |
| `list` | A list of values | `of`: what each item holds, plus whatever that kind of value needs, such as `fields` for a mapping. Optional `min_items` |
| `mapping` | Named fields of its own | `fields`: their definitions, written the same way |
| `field_definitions` | A set of field definitions like this one | — |

Every mapping is closed too. A field nested inside a mapping must appear in that mapping's `fields`.

Two optional entries add a check to a definition:

- **`unique`** goes on a list of mappings and names one of their fields. Construction refuses the
  list when two items hold the same value in that field.
- **`listed_in`** names another field of the same declaration, by its path from the declaration's
  top. Construction refuses a value that field does not hold. When that field is a mapping, the
  value must be one of its field names. On a list, the check applies to each item.

## Rules that span artifacts

Construction checks five rules that reach beyond one field. The field definition of `contract_for`
checks rule 1. `platform::PPIV_BOTH_ENDS_AGREE_V0` checks rules 2 and 3. The `listed_in` entries on
`references` and `trace_fields` check rule 4. Rule 5 is still waiting for its invariant:

1. **The vocabulary lists the kind.** `contract_for` names a kind in `platform::PPKV_V0`.
2. **Both ends agree.** The vocabulary's registry names this contract for that kind, and this
   contract names that kind (GS-2).
3. **The governance answers match.** `governance_assertion` equals the vocabulary's answer for the
   kind.
4. **Reference and trace fields exist.** Each name in `references` and `trace_fields` is a field in
   `fields`.
5. **Reference fields hold references.** Each `references` entry holds a `reference`, directly or
   inside its value.

A kind without an accepted contract admits nothing. Construction never treats a missing contract as
permission (`2d` §3).

## Versions

**A change to any rule makes a new version.** Changing any declaration field makes a new version
with a new identity, and every artifact of the kind is checked again. Rewording the prose keeps the
same version.

## Projection

A kind contract has no projection of its own. It appears in the snapshot's kind index and identity
index like every artifact.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_KIND_CONTRACT_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: kind_contract
  identity_rules:
    namespace: platform
    pattern: PPKC_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: genesis_may_omit
  after_genesis_governed_by: kind_vocabulary
  fields:
    contract_for:
      required: true
      holds: kind
    identity_rules:
      required: true
      holds: mapping
      fields:
        namespace: {required: true, holds: word}
        pattern: {required: true, holds: word}
        name_characters: {required: true, holds: one_of, values: [capitals_digits_underscores]}
        version_suffix_matches_envelope: {required: true, holds: yes_no}
    governance_assertion:
      required: true
      holds: one_of
      values: [genesis_may_omit, required]
    after_genesis_governed_by:
      required: false
      holds: word
    fields:
      required: true
      holds: field_definitions
    closed:
      required: true
      holds: fixed
      value: true
    references:
      required: true
      holds: list
      of: word
      listed_in: fields
    trace_fields:
      required: true
      holds: list
      of: word
      listed_in: fields
    semantic_constraints:
      required: false
      holds: list
      of: word
    versions:
      required: true
      holds: mapping
      fields:
        new_version_when: {required: true, holds: list, of: word}
        same_version_when: {required: true, holds: list, of: word}
    projection:
      required: true
      holds: word
  closed: true
  references: []
  trace_fields: []
  semantic_constraints:
    - reference_fields_hold_references
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```
