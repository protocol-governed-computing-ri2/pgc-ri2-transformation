# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-10 · law K9, the slice 2 design, and plan 2a

### Changes Made

All on `dev/5`. Committed unless marked.

1. **An audit of the snapshot found no defect.** In every release, CS/CT, RB and the components
   match one to one by name. The extra CCs are the `DBCC_CHECK_<WF>` contracts (D44): the runtime
   runs a check contract against the constitution's rules, so it has no capability, binding or
   component. Construction and the runtime enforce each link, so the regression adds no count check.
2. **Law K9 (D67).** A check step runs at least one rule. A condition in `PPKC_WORKFLOW` refuses a
   workflow whose check contract matches no request rule in its domain constitution. It guards the
   computing-domain generator (`tools/lanes/ledger_to_behavior.py:593`), which writes a check
   contract for every operation. web_mail's `BEHAVIOR_DEFECTS.json` plants the defect.
3. **The genesis resealed** to `ee176f24…`. web_mail's and web_wallet's CR_1 are rebased, and
   `package_to_ledger.py` projected each CR_1's full ledger again, since it pins the DIFF's digest.
4. **Slice 2 design, in the papers.** Paper 04 §7, parallel listening: EV_ `subject` is the
   partition key, one cursor per atom and partition, one commit per delivery, and a parked event
   holds only its own record. Paper 05 §2.4 and §3, waiting: an atom never blocks, a wait is a
   record's state, `correlate` and `when` on the event path, deadlines from scheduler time events.
5. **Concurrency, in paper 03 §7** (uncommitted). Three layers: the revision check at commit
   guarantees correctness, one writer per key makes it cheap, and a lease sized from the fuel budget
   is only a hint. Creates are idempotent by request key, and a unique value routes like a key.
   Fuel budgets and profiles have their own subsection. Open question 5: how a run that changed the
   outside world retries, since that change happens during the run.
6. **The roadmap** (§5, uncommitted in part) splits slice 2 into 2a (the event's shape), 2b (the
   listener) and 2c (waiting), adds a Profiling step that depends on no slice, and rewrites slice
   4's concurrency rows to the three layers, with GPU-backed capabilities that declare their
   determinism.
7. **`doc/PLAN_SLICE_2A.md`**, the active plan. Step 0, a paper tracer: web_wallet's contracts
   through 2b, 2c, slice 3 and slice 4's key, against 2a's fields. Then a shared writer that renders
   every generated artifact from its kind contract, and the contract changes in one reseal: EV_
   `meaning`, `version`, `subject` and typed `carries`; TI_ `paths`; `intent.key`; a machine-set
   fuel `budget` on each binding, from measured fuel times the platform's margin; the envelope in
   `PLATFORM_EVIDENCE`; a log-only store for Collatz; the inspector's fuel profile. Collatz goes
   first, end to end. `PLAN_SLICE_1.md` is deleted, and the workspace `CLAUDE.md` names the new plan.

### Build & Test Status

**PASSING.**

- `regression.sh --clean` on the committed tree: 641 passed, 0 failed, in 20m48s. Genesis
  `ee176f24…`, bindings `7d8311c7…`. Every one of 359 regenerated files equals its committed bytes.
- Law coverage 25 of 25, defect detection 423 of 423, mutation detection 49 of 49, 0 unplanned
  escapes.
- The uncommitted changes are documents only, so no rebuild is due.

### Open Issues

- `reference/03_spec_subdomain_and_state_atom.md`, `doc/ROADMAP.md` and this SOTU are uncommitted.
- `process/RUNBOOK.md` and `INSTANCES.md` are frozen until the release, and still name the old
  genesis.
- Paper 05 §3.3: the continuing atom's `when` reads the carried record's state, so an event path
  needs that record among its atom's declared reads.
- Plan 2a §9: `check_cr.py` projects every signed CR through the current ledger template, so a CR
  signed before `meaning` existed fails. The template needs a "since" revision per question.

### Architectural Concerns

- **Retry after an outside-world change** (paper 03, open question 5): hold the change until the
  commit, which fails when a later step routes on its outcome, or carry the intent key to the
  outside place, which drops a repeat. Slice 4 decides it.
- **The store engine.** Today one JSON file per domain is rewritten whole. Slice 4 picks a
  transactional store per subdomain.
- **Federation's open questions** (paper 01 §14, questions 3 to 5) and the timing of standard
  revision `v2` come before slice 3's plan.
- **GPU capabilities** declare bit-exact or a stated tolerance, and the evidence says which.

### Next Session Should Start With

Step 0 of `doc/PLAN_SLICE_2A.md` is closed: the web_wallet tracer found five fields 2a lacked
(carried fields, event-path inputs from them, typed reference inputs, the envelope's `trigger` and
`causation_id`, and an event path's version), and step 1 now holds them. Start step 2: the shared
writer, against today's kind contracts, proving every sealed identity unchanged.
