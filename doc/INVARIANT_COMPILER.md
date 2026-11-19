# Invariant compiler

RI-2 generates its invariants from the standard's requirements. A person writes one row per
requirement in a constitution's decision table. A tool writes the invariant. Each cross-artifact
rule is data in a constitution, written in a small condition language, and both checkers evaluate
the same data. This page records why RI-2 works this way, what it built, what it proved, and what
is still open.

## Why

The invariants were the largest body of authored artifacts: 152 files, against 21 constitutions.
Each restated a requirement in new words, because RI-2 never copies the standard and every artifact
must stand alone. The restatement read worse than the standard. It lost the context the
requirement had.

The standard already separates a rule from its check (Enforcement and Refusal §2 and §3):

| Element | What it is | Provenance |
|---|---|---|
| Obligation | What a governing element requires of a subject | Declared |
| Assertion | The evaluable form of the obligation | Derived |
| Rule | A predicate and consequence over (S, π) | Evaluated |

The obligation governs, and the assertion derives from it (EN-4). A derived element carries
provenance and holds no authority (GO-9). RI-2's invariants are assertions. Generating them gives
them the provenance the standard requires, and shrinks what people write.

The standard parks a related question, "Provenance of a generated declaration". Its candidate
answer admits one authored layer, and treats every layer generated from it as derived and
unedited. The compiler fits that answer exactly: the constitution's table is the authored layer,
and the invariants are derived. So RI-2 can offer its result as evidence for that ruling.

## What a person writes

Each constitution restates one part of the standard and names the standard's revision. Its
`enforcement` table holds one row per requirement of that part:

| Field | Holds |
|---|---|
| `requirement` | The requirement's identity, such as `KV-8` |
| `title` | A few plain words, shown beside the invariant in reports |
| `checked` | Where the rule runs: a construction step or a later activity |
| `refuses_when` | The condition the checker reports, for a row that refuses |
| `evidence` | `observational` for a refusal, otherwise `structural`, `comparative` or `derivational` |
| `gap` | For a row with no condition: `pending`, `by_construction` or `not_platform` |

The gap says who catches a violation when no condition does:

- **`pending`:** a later activity or a later slice refuses it.
- **`by_construction`:** construction's own code makes it hold, and a test of construction proves
  it.
- **`not_platform`:** the requirement binds the standard's own documents.

A constitution's `conditions` field defines the rules its rows need, in the condition language
(`doc/CONDITION_LANGUAGE.md`).

## What the tools do

| Tool | Does |
|---|---|
| `tools/derive_assertions.py` | Writes one invariant per row, named after its requirement: `PPIV_KV_8_V0`. Each carries its requirement, title, gap, proof and provenance, and no text from the standard. With `--view`, it also writes a reading view that joins each row, its proof and its reason with the requirement's text |
| `tools/condition_language.py` and the construction's `src/conditions.rs` | Evaluate the conditions. Both readers read the same data, and parity keeps them equal |
| `tools/census.py` | Checks that every requirement belongs to exactly one place |

A generated invariant changes whenever its row or the pinned revision changes. Nobody edits it.

## What it proved

**The pilot.** The kind vocabulary's ten requirements became ten rows, and the tool replaced five
hand-written invariants. Every check passed, and the tool wrote identical bytes on every run. A
reviewer reads 674 words for the part instead of 1,594.

**The condition language.** Every rule that spans artifacts moved out of code and into ten
constitutions: 17 conditions in all. The Python checker lost 238 lines of rule code, and the Rust
construction lost 365. Each gained one evaluator and no dependency. Both readers agree on all 37
planted-defect cases, and every rule refuses at least one of them. A rule broken in the data makes
both readers stop refusing it. The genesis identity stayed the same through the move.

**The partition.** Each constitution restates exactly one document of the standard, and its
obligations are exactly that document's requirements. The profile names every document no
constitution restates, with a reason. The census checks both against the standard's document map:

| Place | Requirements |
|---|---|
| Restated by the 21 constitutions | 299 |
| Left out as `specification_subject` (1a) | 8 |
| Left out as `facility_not_selected` (5a) | 15 |
| Left out as `domain_side` (6c) | 11 |
| Left out as `conformance_subject` (7a, 7b) | 31 |
| **Total, in 26 documents** | **364** |

No two constitutions overlap. The count of constitutions follows from that test, and nobody
chooses it.

**The rollout.** All 21 constitutions now hold their decision tables, and the tool generates all
299 invariants. They replaced 147 hand-written ones. People wrote 40,543 words of invariants; the
rows that replace them hold 7,456. Both readers agree on all 39 planted-defect cases, the
baseline and acceptance cases pass, and regenerating every invariant gives identical bytes.

**Rows only.** A constitution no longer lists its obligations or its invariants. Its rows state
both: each row is one obligation, and the row for KV-8 stands for `PPIV_KV_8_V0`. The standard
lets one side of a governing relation be derived from the other (`2a` §3.2), so each invariant's
`constitution` field holds the other side. Construction refuses a row that none of its invariants
cites, and an invariant that cites a requirement its constitution does not decide. The kind
vocabulary keeps its `registry`, because the standard names the kind registry as a concept of its
own (`2d` §2).

**Honest coverage.** EN-1 asks every obligation for an assertion that can refuse. Before the
compiler, a property counted as coverage even when nothing refused anything. Now every row says
who catches a violation:

| Row | Who catches it | Rows |
|---|---|---|
| Refusal | Construction refuses it under a named condition | 79 |
| `pending` | A later activity or slice. 14 of these need only a condition written now | 127 |
| `by_construction` | Construction's own code, proved by the test the row names. 23 name `test to write` | 89 |
| `not_platform` | Nobody: it binds the standard | 4 |

## Decisions

- **One condition per row.** A condition may serve several rows, and a refusal then names every
  invariant on it. No condition may lose its last row.
- **Names follow the requirement**, in capitals: `PPIV_TR_15A_V0`. The title carries the meaning.
- **Every condition has one home:** construction's own procedure, or exactly one constitution.
  An invariant whose condition nothing evaluates refuses nothing, and the standard calls it vacuous
  (EN-5). Construction refuses one under `condition_has_no_home`, a condition the enforcement
  constitution states as data. Each reader exposes its own conditions to it as `built_in`.
- **Code implements construction's procedure. Constitutions state every rule it applies.** Shape
  checks stay in the field language. Construction's own steps stay in code.
- **The condition language is a subset of CEL**, with its own small evaluator in each reader. Every
  expression it accepts is valid CEL.
- **A snapshot is judged by its own policy.** Snapshots sealed before the conditions existed apply
  none of them, so RI-2 retired them.

## What is open

1. **Conditions and tests to write.** 14 rows need only a condition. 23 `by_construction` rows
   need their test, mostly four small ones: construct twice and compare, move a file, shuffle the
   candidates, and run without the evidence folder.
2. **Rows to confirm.** 10 rows give a reason that starts with "Check", a fact still to confirm.
   80 titles are shared by more than one row, because they came from the retired invariants. Each
   needs its own few words.
3. **Two experiments.** First, construction works out the generated invariants again and refuses
   a hand edit. Second, a change after genesis.
4. **Notes for the standard's v2.** One requirement format in every part, a title on every
   requirement, a table of the decisions each part leaves to a profile, and the evidence for the
   parked provenance ruling.
