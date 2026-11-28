# Constitution rows

RI-2 states each rule as one row of a constitution. A person writes one row for each requirement
of the part of the standard the constitution restates. The row names the condition that refuses
a violation, or its gap. Each cross-artifact condition is data in a constitution, written in a
small condition language, and both checkers evaluate the same data. This page records why RI-2
works this way, what it built, what it proved, and what is still open.

## Why

**The standard separates a rule from its check** (Enforcement and Refusal §2 and §3):

| Element | What it is | Provenance |
|---|---|---|
| Obligation | What a governing element requires of a subject | Declared |
| Assertion | The evaluable form of the obligation | Derived |
| Rule | A predicate and consequence over (S, π) | Evaluated |

The obligation governs, and the assertion comes from it (EN-4). The standard asks that each
assertion name its obligation, and that each obligation have one (`2f` §3, §4.1). It also says
"declaring an obligation and declaring its enforcement are one act". A row does exactly that: its
requirement is the obligation, and its condition is the assertion.

**RI-2 first wrote invariants by hand**, 152 files against 21 constitutions. Each restated a
requirement in new words, and read worse than the standard. RI-2 then generated one invariant per
row. Generation proved that the invariant added nothing: every field it held was the row's own, or
followed from the row. So RI-2 folded the invariants into their rows (D16). The rows are the rules.

## What a person writes

Each constitution restates one part of the standard and names the standard's revision. Its
`enforcement` table holds one row per requirement of that part:

| Field | Holds |
|---|---|
| `requirement` | The requirement's identity, such as `KV-8` |
| `title` | A few plain words, shown beside the row in reports |
| `checked` | Where the rule runs: a construction step or a later activity |
| `refuses_when` | The condition the checker reports, for a row that refuses |
| `evidence` | `observational` for a refusal, otherwise `structural`, `comparative` or `derivational` |
| `gap` | For a row with no condition: `pending`, `by_construction`, `not_platform`, `revised_in_v2` or `added_in_v2` |
| `proof` | For `by_construction`: the test of construction that proves the row |
| `reason` | Why the row is decided this way |

The gap says who catches a violation when no condition does:

- **`pending`:** a later activity or a later slice refuses it.
- **`by_construction`:** the platform's own code makes it hold, and a test proves it. The code is
  construction's for a construction row, and the runtime's for an execution row.
- **`not_platform`:** the requirement binds the standard's own documents.
- **`revised_in_v2`:** the proposed revision `v2` changes the requirement
  (`PROPOSED_STANDARD_REVISION.md`). The row's `reason` names the change and states the rule the
  platform keeps. RI-2 runs ahead of the standard until `v2` is cut.
- **`added_in_v2`:** the proposed revision `v2` adds the requirement. The row's `reason` names the
  change and states how the platform already meets it.

A constitution's `conditions` field defines the rules its rows need, in the condition language
(`doc/CONDITION_LANGUAGE.md`). A domain's constitution has the same rows, generated from its ledger
(`tools/generator/generate_policy.py`).

## How a rule is named

**A refusal names a row by its constitution and its requirement:**
`platform::PPCN_KIND_VOCABULARY#KV-8`, or `collatz_conjecture::DPCN_COLLATZ_CONJECTURE#CC-1`.
The checkers print the row's title beside it. A determination record lists every row its closure
supplies in `rules_supplied`, and marks each one `holds` or `violated` in `results`.

## What the tools do

| Tool | Does |
|---|---|
| `tools/checker/check_rows.py` | Checks one constitution's rows against the part it restates: one row per requirement, observational evidence for a refusal, a gap for a property, a proof for `by_construction`. With `--view`, it writes a reading view that joins each row with the requirement's text and the conformance cases that prove it |
| `tools/checker/condition_language.py` and the construction's `src/conditions.rs` | Evaluate the conditions. Both readers read the same data, and parity keeps them equal |
| `tools/checker/census.py` | Checks that every requirement belongs to exactly one place |

## What construction checks

The enforcement constitution states three rules over rows, as conditions:

| Condition | Refuses | Requirement |
|---|---|---|
| `obligation_without_assertion` | A row that names neither a condition nor a gap | EN-1 |
| `row_form_and_evidence_disagree` | A row that names a condition and takes other evidence, or a gap; a row without one that takes observational evidence | EN-5 |
| `condition_has_no_home` | A row whose condition construction does not report itself and no constitution defines | EN-11 |

## What it proved

**The condition language.** Every rule that spans artifacts moved out of code and into ten
constitutions. The Python checker lost 238 lines of rule code, and the Rust construction lost 365.
Each gained one evaluator and no dependency. Both readers agree on every planted-defect case, and
every rule refuses at least one of them.

**The partition.** Each constitution restates exactly one document of the standard, and its rows
are exactly that document's requirements. The profile names every document no constitution
restates, with a reason. The census checks both against the standard's document map:

| Place | Requirements |
|---|---|
| Restated by the 23 constitutions | 325 |
| Left out as `specification_subject` (1a) | 8 |
| Left out as `conformance_subject` (7a, 7b) | 31 |
| **Total, in 26 documents** | **364** |

**The fold.** Folding the invariants into their rows removed 325 platform invariants, 2 domain
invariants, two kinds and their contracts. The genesis fell from 413 leaves to 86. Two conditions
that kept rows and invariants in step went away, and so did one planted-defect case that only an
invariant could show. Both readers agree on all 38 remaining cases.

**Honest coverage.** EN-1 asks every obligation for an assertion that can refuse. Every row says
who catches a violation:

| Row | Who catches it | Rows |
|---|---|---|
| Refusal | Construction refuses it under a named condition | 83 |
| `pending` | A later activity or slice. 14 of these need only a condition written now | 146 |
| `by_construction` | The platform's own code, construction's or the runtime's, proved by the test the row names. 24 name `test to write` | 92 |
| `not_platform` | Nobody: it binds the standard | 4 |

## Decisions

- **One condition per row.** A condition may serve several rows, and a refusal then names every
  row on it. A row that needs a second condition will make `refuses_when` a list.
- **Every condition has one home:** construction's own procedure, or exactly one constitution.
  A row whose condition nothing evaluates refuses nothing, and the standard calls it vacuous
  (EN-5). Construction refuses one under `condition_has_no_home`. Each reader exposes its own
  conditions to it as `built_in`.
- **Code implements construction's procedure. Constitutions state every rule it applies.** Shape
  checks stay in the field language. Construction's own steps stay in code.
- **The condition language is a subset of CEL**, with its own small evaluator in each reader. Every
  expression it accepts is valid CEL.
- **A snapshot is judged by its own policy.** RI-2 retired every snapshot sealed before the fold.

## What is open

1. **Conditions and tests to write.** 14 rows need only a condition. 24 `by_construction` rows
   need their test, mostly four small ones: construct twice and compare, move a file, shuffle the
   candidates, and run without the evidence folder.
2. **EN-3 and EN-4.** Nothing yet checks that a condition refuses only what its requirement
   forbids. Conformance will compare each condition with its requirement's text.
3. **Rows to confirm.** 10 rows give a reason that starts with "Check", a fact still to confirm.
   80 titles are shared by more than one row. Each needs its own few words.
4. **Notes for the standard's v2.** One requirement format in every part, a title on every
   requirement, a table of the decisions each part leaves to a profile, and the evidence for the
   parked provenance ruling.
