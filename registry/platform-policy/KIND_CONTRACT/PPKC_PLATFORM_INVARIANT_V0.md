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

**`tools/derive_assertions.py` generates every invariant** from one row of its constitution's
`enforcement`. `<NAME>` is the row's requirement, with its letter in capitals: KV-8 gives
`PPIV_KV_8_V0`, and TR-15a gives `PPIV_TR_15A_V0`. Nobody edits a generated invariant.

## Governance

**At genesis, an invariant may write `governed_by: genesis`.** After genesis, every new invariant
names its constitution in `governed_by`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field.

| Field | Required | What it holds |
|---|---|---|
| `constitution` | Yes | The identity of the `platform_constitution` this invariant belongs to |
| `requirement` | Yes | A list of one or more requirements from the standard, such as `[ID-1]` |
| `form` | Yes | `refusal` or `property`. See below |
| `checked` | Yes | The construction obligation or later activity that checks the rule, from the list below |
| `refuses_when` | For a refusal | One word or phrase, joined by underscores, that names what the rule refuses |
| `discharge` | Yes | How conformance proves the rule, by class. See below |
| `title` | No | A few words that say what the requirement asks. Reports show it beside the identity |
| `proof` | No | For a `by_construction` gap, the test of construction that proves the rule |
| `gap` | For a generated property | Why no condition refuses it: `pending`, `by_construction` or `not_platform`. The constitution's contract defines each |
| `provenance` | For a generated invariant | The constitution whose decision table it came from, and the standard's revision. See below |

**An invariant takes one of two forms.**

- **A refusal** names a condition, and construction refuses every candidate that shows it. It
  holds `refuses_when`, and its discharge includes the full observational case: admitted, refused,
  mutation and attribution. Construction's refusal record names the invariant.
- **A property** says how construction itself behaves, such as "construction never executes a
  component". No candidate shows a property, so construction refuses nothing under it. It holds no
  `refuses_when`. Its discharge includes at least one of structural, comparative or derivational
  evidence. It may add an observation of what a run shows.

**`checked` names one construction obligation.** The standard calls these obligations, not stages
(`4a` §5). Each obligation relies only on what the obligations above it established. A property
that holds across every obligation names `construction.throughout`.

1. `construction.reading`: it reads each candidate's machine block.
2. `construction.admission`: it admits each candidate the proposal lists, under its declared
   identity.
3. `construction.classification`: it confirms each candidate's kind.
4. `construction.declaration`: it checks each declaration against its kind's contract.
5. `construction.normalization`: it brings each meaning to one normal form.
6. `construction.resolution`: it resolves every reference.
7. `construction.composition`: it checks the whole set of candidates together.
8. `construction.determination`: it evaluates every applicable rule and decides admissibility.
9. `construction.structure`: it builds the executable structure.
10. `construction.projection`: it derives the projections.
11. `construction.materialization`: it renders them into the form it will carry.
12. `construction.verification`: it checks what it carried against what it decided.
13. `construction.attestation`: an identified party asserts something about the verified result.

Five other activities also check rules. A rule about the snapshot, about changing it, or about
reading it names one of them:

- `transformation`: a governed change to the authored set, such as a deletion (`4d`);
- `sealing`: the act that makes the snapshot immutable and derives its identity (`3b` §3);
- `acceptance`: the check an execution agent makes before it takes a snapshot as input (`3b` §7);
- `execution`: every run against an accepted snapshot;
- `inspection`: every answer to a declared read operation (`5b`).

**`discharge` says how conformance proves the rule, using the standard's four classes.** Each class
answers a different question (`7a` §7.5):

| Class | Proves | Required |
|---|---|---|
| `observational` | What happened | For every refusal |
| `structural` | What *cannot* happen: the code has no path to the forbidden act | When the requirement says something must not or cannot happen |
| `comparative` | What must not change: varying something irrelevant leaves the result the same | When the requirement says a result must not depend on something |
| `derivational` | What a checker can rebuild: it recomputes the result from what was supplied | When the requirement says a result must be re-established |

Each class holds its own fields:

| Class | Field | What it holds |
|---|---|---|
| `observational`, for a refusal | `admitted` | The case construction must admit |
| | `refused` | One or more cases construction must refuse |
| | `mutation` | The change to construction that lets a refused case through. It shows the rule does the refusing |
| | `attribution` | Always `refusal_record_names_this_invariant` |
| `observational`, for a property | `shows` | What a run shows |
| `structural` | `absent` | The path the code must not have |
| `comparative` | `vary` | What the check varies |
| | `unchanged` | What must stay the same |
| `derivational` | `rederive` | What a checker recomputes |

The author picks the classes from the requirement's wording, and the reviewer checks the choice.
Observation alone never proves that something cannot happen. A rule that says *never* needs
structural evidence (`7a` §7.5).

## Generated invariants

**A generated invariant is derived, and nobody edits it.** `tools/derive_assertions.py` writes it
from one row of a constitution's decision table (`platform::PPKC_PLATFORM_CONSTITUTION_V0`). Its
`provenance` names that constitution and the standard's revision, so a checker can trace it to its
source (GO-9). It holds no authority of its own: where it and its requirement differ, the
requirement governs (EN-4). Its prose points the reader to the requirement, and copies no text from
the standard.

## Rules that span fields

Construction checks two rules that span fields. The invariant
`platform::PPIV_EN_5_V0` refuses an invariant that breaks either one:

1. **A refusal holds `refuses_when` and the full observational case.**
2. **A property holds no `refuses_when`, and at least one of structural, comparative or
   derivational evidence.**

## References

**`constitution` and `provenance.derived_from` are the declaration's references.** Each must
resolve exactly, to an admitted `platform_constitution`. The constitution must list this invariant
among its invariants.
Construction refuses the pair if either side is missing (GS-2), under
`platform::PPIV_GS_2_V0`. Every other value is a word, not a
reference.

## Versions

**A change to the rule makes a new version.** Changing `requirement`, `form`, `checked`,
`refuses_when`, `discharge`, `provenance`, `title` or `gap` makes a new version with a new
identity. Rewording the prose keeps the
same version (KV-8).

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
    authority: platform::PPAU_PLATFORM_V0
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
    form:
      required: true
      holds: one_of
      values: [refusal, property]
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
    refuses_when:
      required: false
      holds: word
    discharge:
      required: true
      holds: mapping
      fields:
        observational:
          required: false
          holds: either
          options:
            - holds: mapping
              fields:
                admitted: {required: true, holds: word}
                refused: {required: true, holds: list, min_items: 1, of: word}
                mutation: {required: true, holds: word}
                attribution: {required: true, holds: fixed, value: refusal_record_names_this_invariant}
            - holds: mapping
              fields:
                shows: {required: true, holds: word}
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
    title:
      required: false
      holds: text
    gap:
      required: false
      holds: one_of
      values: [pending, by_construction, not_platform]
    proof:
      required: false
      holds: text
    provenance:
      required: false
      holds: mapping
      fields:
        derived_from: {required: true, holds: reference, to_kind: platform_constitution}
        standard_revision: {required: true, holds: word}
  closed: true
  trace_fields: []
  versions:
    new_version_when: [requirement, form, checked, refuses_when, discharge, provenance, title, gap, proof]
    same_version_when: [prose]
  projection: none
```
