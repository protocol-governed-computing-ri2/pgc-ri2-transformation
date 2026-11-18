# Invariant compiler — pilot results

## In one paragraph

The pilot worked. For the kind vocabulary, a person now writes one table row per requirement, and a
tool writes the invariants. Construction admits the result, every check passes, and a reviewer reads
less than a third of the words. The pilot also turned up four design points and one old defect,
which is now fixed.

## What we tried

Part `2d` of the standard, the kind vocabulary, states ten requirements, KV-1 to KV-10. Before the
pilot, five hand-written invariants covered them. Each invariant restated its requirements in new
words.

The pilot replaced those five files with a decision table inside the constitution
`PPCN_KIND_VOCABULARY_V0`. Each row answers three questions about one requirement:

- **Where does the rule run?** For example, when construction admits the candidates.
- **What does the checker report when it refuses?** For example,
  `version_raised_without_semantic_change`.
- **What evidence proves it?** Observation for a refusal, otherwise structure, comparison or
  re-derivation.

The new tool `tools/derive_assertions.py` reads the table and the standard, and writes one invariant
per row: `PPIV_KV_1_V0` to `PPIV_KV_10_V0`.

## Who writes what now

| Part | Who writes it | Who reads it |
|---|---|---|
| The ten requirements | The standard, at revision `06749db` | The reviewer, through the reading view |
| The decision table, ten rows | A person, inside the constitution | The reviewer |
| The ten invariants | The tool | Construction and the checkers |
| The reading view | The tool, into a scratch folder | The reviewer, beside the table |

Each generated invariant says it is derived, and names its constitution and the standard's
revision. It copies no text from the standard. The standard calls such an element an assertion,
and requires it to be derived from its obligation (GO-9, Enforcement and Refusal §3).

## Results

| Test | Result |
|---|---|
| Genesis admitted | Yes: 210 policy artifacts and 13 candidates. It seals and passes acceptance |
| Every planted defect still names the right invariant | Yes, 31 of 31, with matching reports from both checkers |
| Every construction record fits its shape | Yes, 31 of 31 |
| Baseline and acceptance cases | 12 of 12, and 5 of 5 |
| Same inputs give the same files | Yes, byte for byte |
| Text copied from the standard | None |
| Words a reviewer reads for this part | 1,594 before. 674 after: the table's 457 and the standard's own 217 |

## What we learned

### 1. One check often serves several requirements

An unknown kind breaks KV-2, KV-4, KV-5 and KV-7 at once, and a machine-block invariant already
refuses it. Before the pilot, the checker linked each condition to one invariant, and a second
invariant on the same condition silently replaced the first. Now both checkers report every
invariant linked to the condition that fired.

The risk: a broad condition marks many requirements violated at once. That is accurate for an
unknown kind. A future row should link a broad condition only when every requirement on it really
breaks.

### 2. Three rows needed judgment

- **KV-6**, revising the vocabulary through governance: the pilot links it to the refusal of a
  policy artifact among the candidates, because a vocabulary change can arrive only that way.
  Before, a property covered it and refused nothing.
- **KV-7**, aliases: RI-2 accepts no alias, so construction refuses an alias as an unknown kind.
- **KV-9**, requiring no particular kind: this rule binds the standard's authors, not a platform.
  Nothing can refuse it, so the tool reports it as a coverage finding.

These calls are what a reviewer should check. The other seven rows follow directly from the
existing checks.

### 3. Coverage became honest

The tool reports every row that nothing refuses, because EN-1 asks for an assertion that can
refuse. Before the pilot, a property counted as coverage even when nothing refused anything. Across
all 21 constitutions, 111 invariants are properties. A rollout will show how many of them are real
gaps.

### 4. Some generated content is still a placeholder

Each invariant names its evidence with generated words, such as `kv_8_holds`. They point at
conformance cases that do not exist yet. The conformance repository should own those cases later.

### 5. Versions follow their sources

A generated invariant changes whenever its row or the standard's revision changes. So moving the
pinned revision after genesis gives every generated invariant a new version. That follows the rule
that a derived element's version follows its sources. The tool's own version stays out of the
invariant. It belongs in a derivation record, which the tool does not write yet.

### 6. Two changes from the plan

- **The checkers changed.** The plan kept them unchanged. Lesson 1 required the change in both
  readers.
- **The constitution still lists its invariants.** The list repeats the table, so the tool refuses
  a list that disagrees with the rows. A later step can drop the list.

### 7. An old defect surfaced, and is fixed

The snapshot format refused any string starting with `0b`, `0o` or `0x`, so that no YAML reader
would read it as a number. That rule also caught digests: about one digest in 256 starts with `0b`.
The redrafted genesis proposal hit it, and construction could not write its record. The snapshots
sealed so far simply never drew such a digest.

The fix makes the rule match how YAML really reads numbers: the word counts as a number only when
every character after the prefix is a digit of that base. `0b101` is still refused, and a digest
like `0b5f68…` is a word. No sealed identity changes. The defect lives on `dev/1` too.

## Next steps

1. **Review the pilot.** Read `PPCN_KIND_VOCABULARY_V0` beside its reading view, and check the
   three judgment rows. Then decide: roll out, adjust, or return to `design-checkpoint-1`.
2. **Carry the format fix to `dev/1`.** It is independent of the experiment.
3. **Roll out constitution by constitution.** Start with those whose invariants refuse at
   construction. Retire each constitution's hand-written invariants as its table lands, and record
   the reading load each time.
4. **Try rows only.** Once a few constitutions use tables, test whether construction can read the
   rows directly and drop the generated files and the repeated list.
5. **Write derivation records.** The tool should record what it generated, from which inputs, as
   the architecture's `derivation` record type.
6. **Send the evidence to the standard.** The pilot validates the parked candidate answer on the
   provenance of generated declarations. It also shows requirements, like KV-9, that bind the
   standard rather than a platform.
7. **Design the condition language.** Today each condition still needs checker code. A small
   condition language would let one row state the rule and its check together. This is the largest
   step, and it can wait until the rollout shows which conditions recur.
