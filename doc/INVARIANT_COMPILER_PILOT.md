# Invariant compiler — pilot

The pilot tests the survey's conclusion on one constitution. A person writes one small decision per
requirement. A tool generates the invariants from those decisions and the standard. Construction
then judges the generated invariants exactly as it judges the hand-written ones today. The pilot
runs on the branch `exp/invariant-compiler`. The tag `design-checkpoint-1` marks the design to
return to.

## The pilot constitution

The pilot uses `PPCN_KIND_VOCABULARY_V0`, which restates part `2d`.

- **It is small.** Part `2d` states 10 requirements, KV-1 to KV-10. Five hand-written invariants
  cover them today.
- **It refuses at construction.** Three of the five invariants are refusals. The baseline cases
  already exercise one of them, `VERSION_FOLLOWS_MEANING`.
- **It stretches the mapping.** Two invariants each cover two requirements, and
  `VOCABULARY_CONSISTENT` also cites GS-2 from another part. Invariants of other constitutions cite
  KV-2, KV-4, KV-5 and KV-10.

## What people write

**The constitution gains a decision table**, with one row for each of its requirements:

| Column | Holds |
|---|---|
| `requirement` | The requirement's identity, such as `KV-8` |
| `refused_at` | The determination that refuses a violation: a construction step, acceptance, execution or transformation. `nowhere` marks a coverage gap under EN-1 |
| `condition` | The condition the checker reports when it refuses. It binds the row to checker code |
| `evidence` | The evidence class: observational, structural, comparative or derivational |

The constitution also names the standard's revision it restates. Its prose keeps the summary a
reader needs, and drops the per-invariant restatements.

## What the tool generates

`tools/derive_assertions.py` reads the constitution and the standard at the pinned revision. It uses
only the Python standard library. For each row it writes one invariant,
`PPIV_KV_<n>_V0`, named after its requirement. Each generated invariant holds:

- the requirement it enforces, and the constitution that decided it;
- its form: a refusal when the row names a condition, otherwise a property;
- where it is checked, its condition and its evidence class;
- its provenance: derived, from the constitution, the standard's revision and the tool's digest.

The generated invariant holds no text from the standard. It cites the requirement by identity and
revision. A second output, a reading view, joins each requirement's text with its row for people to
read. The tool writes the view to a scratch folder, and nobody commits it.

The tool refuses and writes nothing when a row names a requirement the part lacks, or when the part
holds a requirement that no row decides. Two runs over the same inputs write identical bytes.

## What changes elsewhere

- The invariant kind contract gains the provenance field, and accepts a generated invariant without
  the prose sections a hand-written one carries.
- The five hand-written invariants go. The constitution lists the ten generated ones.
- Every artifact and test that names a retired invariant names its generated successor instead.
  The checkers stay unchanged: they find each invariant through its condition.
- The genesis is provisional until the review closes, so the pilot reseals it into a scratch
  folder and leaves `snapshots/` alone.

## How the pilot is judged

The pilot succeeds when all of these hold:

1. **Every check passes.** The genesis is admitted, parity agrees on every case, and the baseline
   and acceptance cases pass. Every planted defect still names the right invariant, under its new
   name.
2. **The tool is deterministic.** Two runs produce identical bytes.
3. **Coverage is honest.** Every KV requirement has a row. Each row either names where it refuses,
   or reads `nowhere` and appears as a finding.
4. **People read less.** The pilot counts the words a reviewer must read for part `2d`, before and
   after.
5. **Nothing is copied.** No generated file holds the standard's text.

## Decisions the pilot settles

- **Generated files or rows alone.** The pilot generates invariant files, so construction stays
  unchanged. If it succeeds, a second step tests whether construction can read the rows directly
  and drop the files.
- **Names.** A generated invariant is named after its requirement, such as `PPIV_KV_8_V0`. Records
  and reports then point straight at the standard. The descriptive names go.
- **Where the reading view lives.** The pilot keeps it out of the registry. Whether people review
  the view or the table decides where it lives after the pilot.

## After the pilot

Roll the table and the tool out to all 21 constitutions, or return to `design-checkpoint-1`. Either
way, the pilot's measurements go into the SOTU.
