# Invariant compiler — dry run over all 21 constitutions

## In one paragraph

A script drafted the decision tables for all 21 constitutions from today's 152 invariants, and
changed nothing in the registry. The approach holds up. Five gotchas need a decision before the
rollout, and one finding matters more than all of them: today, construction can refuse a violation
of only 78 of the 299 requirements the constitutions restate. The other 221 refuse nowhere yet.
The compiler did not cause that gap. It makes the gap visible.

## How the draft works

For each requirement of each constitution's part, the script looks at the invariants that cite it:

- **A refusal invariant cites it:** the row takes that invariant's condition and check point. No
  judgment needed.
- **Only property invariants cite it:** the row has no condition. A person must decide whether some
  check can refuse a violation, or whether the row stays a coverage finding.

## What the draft found

| Rows | Count | What a person does |
|---|---|---|
| Mechanical: one condition refuses it | 74 | Nothing. The draft is final |
| Refused under several conditions | 4 | Nothing, once a row can hold several conditions (gotcha 1) |
| Property: nothing refuses it | 221 | Decides each one (the main finding) |
| **Total** | **299** | |

Every requirement already has at least one invariant, and every constitution's obligations match
its part exactly.

## The main finding: most requirements refuse nowhere yet

221 of 299 rows are properties. Most of them name rules that execution, the runtime or
transformation would refuse, and slice 1 runs none of those. Some bind the standard itself, like
KV-9. Today each one counts as covered because a property invariant cites it. Under EN-1 it is a
gap.

The compiler reports these honestly. To keep the report useful, a property row should say which
of two cases it is:

- **Pending:** a later activity will refuse it, once that activity exists. Example: an execution
  rule waits for the runtime.
- **Not a platform rule:** it binds the standard's authors, so no platform can refuse it.

Per constitution, the share of property rows ranges from 1 of 10 (the kind vocabulary, after the
pilot) to 27 of 28 (governed transformation, which waits for slice 2).

## The five gotchas

### 1. Four requirements are refused under several conditions

CA-2, CA-3, MB-11 and PJ-3 each have two or three conditions. For example, MB-11 covers a missing
envelope field, an undefined declaration field and a misfitting value. A row holds one condition
today. **Fix:** let `refuses_when` hold a list.

### 2. Six requirement identities carry a lower-case letter

TR-3a, TR-5a, TR-15a, SM-5a, SM-7a and SM-7b would make names like `PPIV_TR_3a_V0`, which the
identity rules refuse. **Fix:** write the letter in capitals: `PPIV_TR_3A_V0`.

### 3. Part 1c uses a different format

Part `1c` states its 17 requirements as headings, `### AI-1 — Behavior originates in declaration`,
not as list entries. **Fix:** teach the tool the second format, or ask the standard to use one
format everywhere. The second fix is cleaner and belongs in the v2 work.

### 4. Many decisions move to another constitution

41 invariants cite requirements from several parts. 66 requirements are covered only by an
invariant that belongs to another constitution. For example, all of RT-2 to RT-5 are covered by
snapshot invariants. In the new layout, each requirement's row lives in the constitution that
restates its part. So the runtime constitution will hold rows that point at snapshot conditions.
That is correct, but each such constitution's prose must say so.

### 5. Hand-written names appear in many places

The descriptive names appear in about 400 places: 352 in the constitutions' invariant tables, 23
in invariants, 14 in kind contracts and 20 in the test tools. The constitution tables go away with
the rollout. The kind contracts and tests need rewording. A refusal then names requirements, such
as `PPIV_MB_11_V0`, instead of `PPIV_DECLARATION_FITS_V0`. That is precise, but a reader needs the
reading view to know what MB-11 says.

## One risk to watch

Some conditions serve many requirements. `classification_misses_the_evidence_floor` serves 7, and
`kind_absent_or_unregistered` serves 6. One defect then marks every one of them violated. The
review of the mechanical rows should confirm that each of those requirements really breaks.

## Decisions taken after the dry run

- **One condition per row.** CA-2, CA-3, MB-11 and PJ-3 each keep their main condition. The
  migration must then check that every condition the checker can report still belongs to some
  row. A condition with no row would make construction report a gap.
- **Property rows name their gap:** `pending` when a later activity will refuse a violation, or
  `not_platform` when the requirement binds the standard. The tool reports each group apart, so
  the pending rows become slice 2's list of checks to build.
- **Rows carry an optional title**, such as "a new version needs a new meaning". Reports show it
  beside the identity, and records keep the identity only. The identity stays short and derived
  from the requirement. Changing a title makes a new version of the generated invariant, and keeps
  its name. The standard's v2 work could give every requirement a title, so the tool could take
  it from there.

The tool now writes requirement identities in capitals (`PPIV_TR_15A_V0`), and reads part `1c`'s
heading format.

## The set of constitutions follows from one test

**No two constitutions overlap, and every requirement belongs to exactly one place.** That is the
whole criterion. The count of constitutions follows from it, and nobody chooses it.

Each constitution restates one document of the standard, and its obligations are exactly that
document's requirements. The profile names every document no constitution restates, with a reason,
under `standard_coverage`. `tools/census.py` checks both against the standard's own document map
(`0z` §2):

| Place | Requirements |
|---|---|
| Restated by the 21 constitutions | 299 |
| `1a`, left out as `specification_subject` | 8 |
| `5a`, left out as `facility_not_selected` | 15 |
| `6c`, left out as `domain_side` | 11 |
| `7a` and `7b`, left out as `conformance_subject` | 31 |
| **Total, in 26 documents** | **364** |

The census refuses a document restated twice, a document neither restated nor left out, and a
constitution whose obligations differ from its document. It also checks each document's
requirements against the range the map gives, which would have caught the missed part `1c`.

The partition of requirements among constitutions comes from the standard. The partition of
requirements among the 152 hand-written invariants came from the order of authoring, and the
rollout retires it.

## Every condition keeps a row

Under one condition per row, CA-2, CA-3, MB-11 and PJ-3 each keep one condition. Two of the four
choices are forced, because otherwise a condition would lose its only row:

- **CA-3 keeps `two_authorities_claim_one_decision`.** CA-2 then keeps `authority_not_constituted`,
  and `authority_lacks_jurisdiction_over_subject` stays with CA-11.
- **PJ-3 keeps `projection_contract_misnamed_or_shared`.** `selected_projection_has_no_contract`
  stays with PJ-1.
- **MB-11 may keep any of its three.** Each has another home: MB-4, AI-5 and MB-5.

The migration applies one rule: a row keeps the condition that would otherwise lose its only row.

## Recommended next steps

1. **Done: the row changes and the tool fixes.** One condition per row, typed gaps, titles,
   capital letters, the heading format, and the census.
2. **Run the migration script.** It drafts all 21 tables, keeps every condition on a row, and
   proposes a gap and a title for each property row.
3. **Review the 221 property rows**, constitution by constitution. This is the real work of the
   rollout. Start with the constitutions that refuse most at construction: identity, machine
   block and inspection.
4. **Roll out.** Generate, retire the hand-written invariants, and reword the kind contracts and
   tests (gotcha 5).
5. **Report the coverage to the standard.** The pending rows tell slice 2 which checks to build
   first. The rows that bind the standard go back to the v2 work.
