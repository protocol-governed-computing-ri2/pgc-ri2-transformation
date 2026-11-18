# PPKC_PLATFORM_INVARIANT_V0 — Kind contract: platform invariant

identity: `platform::PPKC_PLATFORM_INVARIANT_V0`

This contract sets the full rules for every `platform_invariant` artifact: how it names itself,
which fields its declaration holds, what each field may contain, and what it may refer to.
Construction checks every invariant against this contract. Construction refuses anything the
contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `platform_invariant`, code `PPIV` |
| **Restates** | Machine Block §9 (`2c`) and the discharge classes of the Conformance Model (`7a` §7) |

## Identity

**Each invariant's identity takes the form `platform::PPIV_<NAME>_V<version>`.** `<NAME>` uses
capital letters, digits and underscores. The number after `_V` equals the `version` in the
envelope. Construction checks this pattern. It still takes the kind only from the envelope.

## Governance

**At genesis, an invariant may write `governed_by: genesis`.** After genesis, every new invariant
names its constitution in `governed_by`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field.

| Field | Required | What it holds |
|---|---|---|
| `constitution` | Yes | The identity of the `platform_constitution` this invariant belongs to |
| `requirement` | Yes | A list of one or more requirements from the standard, such as `[ID-1]` |
| `checked` | Yes | The construction step that checks the rule, from the list below |
| `refuses_when` | Yes | One word or phrase, joined by underscores, that names what the rule refuses |
| `discharge` | Yes | How conformance proves the rule, by class. See below |

**`checked` names one construction step.** Construction runs the steps in this order:

1. `construction.reading`: it reads each artifact's machine block.
2. `construction.admission`: it admits each artifact under its declared identity.
3. `construction.classification`: it confirms each artifact's kind.
4. `construction.declaration`: it checks each declaration against its kind's contract.
5. `construction.composition`: it checks the whole set of artifacts together.
6. `construction.resolution`: it resolves every reference.

**`discharge` says how conformance proves the rule, using the standard's four classes.** Each class
answers a different question (`7a` §7.5):

| Class | Proves | Required |
|---|---|---|
| `observational` | What happened: construction refused the planted cases, for this rule | Always |
| `structural` | What *cannot* happen: the code has no path to the forbidden act | When the requirement says something must not or cannot happen |
| `comparative` | What must not change: varying something irrelevant leaves the result the same | When the requirement says a result must not depend on something |
| `derivational` | What a checker can rebuild: it recomputes the result from what was supplied | When the requirement says a result must be re-established |

Each class holds its own fields:

| Class | Field | What it holds |
|---|---|---|
| `observational` | `admitted` | The case construction must admit |
| | `refused` | One or more cases construction must refuse |
| | `mutation` | The change to construction that lets a refused case through. It shows the rule does the refusing |
| | `attribution` | Always `refusal_record_names_this_invariant` |
| `structural` | `absent` | The path the code must not have |
| `comparative` | `vary` | What the check varies |
| | `unchanged` | What must stay the same |
| `derivational` | `rederive` | What a checker recomputes |

The author picks the classes from the requirement's wording, and the reviewer checks the choice.
Observation alone never proves that something cannot happen. A rule that says *never* needs
structural evidence (`7a` §7.5).

## References

**`constitution` is the declaration's only reference.** It must resolve exactly, to an admitted
`platform_constitution`, and that constitution must list this invariant among its invariants.
Construction refuses the pair if either side is missing (GS-2). Every other value is a word, not a
reference.

## Versions

**A change to the rule makes a new version.** Changing `requirement`, `checked`, `refuses_when` or
`discharge` makes a new version with a new identity. Rewording the prose keeps the same version
(KV-8).

## Projection

An invariant has no projection of its own. It appears in the snapshot's kind index and identity
index like every artifact.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_PLATFORM_INVARIANT_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: platform_invariant
  identity_rules:
    namespace: platform
    pattern: PPIV_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: genesis_may_omit
  after_genesis_governed_by: constitution
  fields:
    constitution:
      required: true
      holds: reference
      to_kind: platform_constitution
    requirement:
      required: true
      holds: list
      min_items: 1
      of: standard_requirement_id
    checked:
      required: true
      holds: one_of
      values:
        - construction.reading
        - construction.admission
        - construction.classification
        - construction.declaration
        - construction.composition
        - construction.resolution
    refuses_when:
      required: true
      holds: word
    discharge:
      required: true
      holds: mapping
      fields:
        observational:
          required: true
          holds: mapping
          fields:
            admitted: {required: true, holds: word}
            refused: {required: true, holds: list, min_items: 1, of: word}
            mutation: {required: true, holds: word}
            attribution: {required: true, holds: fixed, value: refusal_record_names_this_invariant}
        structural:
          required: false
          holds: mapping
          fields:
            absent: {required: true, holds: word}
        comparative:
          required: false
          holds: mapping
          fields:
            vary: {required: true, holds: word}
            unchanged: {required: true, holds: word}
        derivational:
          required: false
          holds: mapping
          fields:
            rederive: {required: true, holds: word}
  closed: true
  references: [constitution]
  trace_fields: []
  semantic_constraints:
    - constitution_lists_this_invariant
  versions:
    new_version_when: [requirement, checked, refuses_when, discharge]
    same_version_when: [prose]
  projection: none
```
