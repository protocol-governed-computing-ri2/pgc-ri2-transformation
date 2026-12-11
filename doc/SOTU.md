# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-10 · plan 2a, step 1, features 1 to 4

### Changes Made

All on `dev/5`. Step 1 of `doc/PLAN_SLICE_2A.md` lands feature by feature, and
features 1 to 4 share one genesis reseal.

1. **The shared writer and field positions (D68).** `tools/lib/writer.py` lays out every generated
   artifact from its kind contract. Each field definition holds its `position`, and law O1 checks
   that positions run 1 to n at every level, in both readers. All four generators hand the writer
   values. `tools/tests/writer_cases.py` proves every generated file round-trips.
2. **The event contract (D69).** `PPKC_DOMAIN_EVENT` gains `meaning` and `subject`, and types each
   carried record as a reference with its `with` fields. Laws V1, V2 and V3, with planted defects in
   book_library. The event carries no `version`: D36 rules versions out, so the snapshot fixes an
   event's shape. Paper 01 §7.4, paper 04, the plan, the roadmap and the tracer say so. address_book
   and book_library answer the meanings in `doc/EVENT_MEANINGS.md`.
3. **Typed record inputs and `intent.key` (D70).** An input named after a C-1 state holds a
   reference to its object type (I1). A workflow that moves a record from a state names that input
   in `key` (K10). `tools/lib/model_view.py` holds the rule for the ledger check and the generator.
4. **Measured fuel budgets (D71).** Both platform ledgers answer C10-1 `yes` and the new C10-2
   `sixty-four times`. `PBBG` declares `margin: 64`. Each binding's `budget` is the most fuel
   its component check measured, times 64. Margins of 4 and 16 ran out in the address_book
   scenario: `review_activity` uses about 1.9M fuel per log entry, and step 38 needs 47.5M of its
   105M budget. The node's fuel ceiling rose from 100M to 1,000M. The run cases then run under these budgets (B1). The runtime
   gives each step its budget, and `--fuel` is the node's ceiling. The capability map lost the
   `PBCT_BUDGET_REMAINING` row, which named nothing.
5. **The event envelope (D72).** `PBEV` declares `event_envelope`. The runtime fills it on each
   event the log announces, with a run identity that a replay reproduces, and copies carried fields
   at commit. book_library's `book corrected` carries `title`. `check_envelopes.py` holds the log's
   events to the declaration.
6. **Fixes along the way.** Six parity anchors and two book_library ledger-defect anchors followed
   the new layouts. `seeds_to_platform_lanes.py` now leaves out a field whose rule gives null, as
   the lane map says.
7. **The reseal.** Genesis `6644c7a8…`. web_wallet's and web_mail's first releases were rebuilt,
   each CR_1 rebased onto them, and both full ledgers projected again.

### Build & Test Status

**PASSING**, apart from the two checks that compare the seeds with git: they pass once the seeds are
committed. The third `regression.sh --clean`: 646 passed, 2 failed, in 26m40s. Genesis `6644c7a8…`,
bindings `14cb037d…`. Every regenerated file equals the bytes of the run before it.

- Scratch builds: collatz 24/24, address_book 21/21, book_library 40/40, web_wallet's first release
  27/27, web_mail's 9/9; each derivation complete.
- Parity 84/84. Lane map 0 findings on both platforms. Runtime tests 37/37. book_library behavior
  defects 10/10, Collatz binding defects 4/4, book_library ledger defects 20/20.
- The first `--clean` run (567 passed, 81 failed) found stale planted-defect anchors, a check-record
  reader that ended the derivation suite, and the budget overrun. All are fixed and verified alone.
  The overrun probe moved from Collatz, which no longer reaches its budget, to address_book's
  `review_activity` on a grown log.

### Open Issues

- `process/RUNBOOK.md` and `INSTANCES.md` are frozen until the release, and still name an old
  genesis.
- web_mail and web_wallet answer no event meanings, by decision, until slice 2b.
- book_library's scenario never changes a title, so only a regression probe exercises a carried
  field.
- Paper 05 §3.3: the continuing atom's `when` reads the carried record's state, so an event path
  needs that record among its atom's declared reads.

### Architectural Concerns

- **Retry after an outside-world change** (paper 03, open question 5). Slice 4 decides it.
- **Budgets follow the run cases.** A store-backed component's fuel grows with its records, so a
  large store can exhaust a budget its run cases never reached. `budget_exhausted` is the declared
  outcome, and no workflow routes it yet.
- **The store engine.** One JSON file per domain is rewritten whole. Slice 4 picks a transactional
  store per subdomain.
- **Federation's open questions** (paper 01 §14, questions 3 to 5) come before slice 3's plan.

### Next Session Should Start With

Features 1 to 5, Collatz's CR_1, the fuel profile and the meta-model view are committed. The fuel
profile (D74): `PBRO_PROFILE` answers one row per binding, with its runs, median, 95th percentile
and maximum fuel against its budget, and the inspector's Profile page shows it. `draw_meta_model.py`
draws the PGC meta-model from the sealed kind contracts: each kind a class, each reference an
association, each law a constraint, one Mermaid diagram per lane. Genesis `1a014895…`.

Plan 2a's last step is the close: papers 03, 04 and 05 state what holds now, the regression's
sections, and this SOTU. The plan's "fuel per millisecond" stays undone: it differs by machine, so
it can only be an observational note. The roadmap keeps P28, a domain lane map, for after slice 2.
