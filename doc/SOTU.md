# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-10 · law K9, and slice 2 designed in three steps

### Changes Made

All work is on `dev/5` and uncommitted.

1. **An audit of the snapshot found no defect.** In every release, CS/CT, RB and the components
   match one to one by name. The extra CCs are the `DBCC_CHECK_<WF>` contracts (D44): the runtime
   runs a check contract against the constitution's rules, so it has no capability, binding or
   component. One workflow may call several capabilities, so neither WF nor CC counts equal CS/CT.
   Construction and the runtime already enforce each link, so the regression adds no count check.
2. **Law K9 (D67).** A check step runs at least one rule. Construction refuses a workflow whose
   check contract matches no request rule in its domain constitution, since that step would pass
   every request. The rule is a condition in `PPKC_WORKFLOW` (`pgc-ri2-platforms`), so both readers
   evaluate it and no code changes. It guards the computing-domain generator
   (`tools/lanes/ledger_to_behavior.py:593`), which writes a check contract for every operation.
   web_mail's `BEHAVIOR_DEFECTS.json` plants the defect, and `regression.sh` expects 11 cases.
3. **The genesis resealed.** K9 changes platform policy, so `local_unsigned.0`'s genesis is now
   `ee176f24…`. web_mail's and web_wallet's CR_1 are rebased onto their new first releases
   (`check_ledger.py rebase`), and `package_to_ledger.py` projected each CR_1's full ledger again,
   since it pins the DIFF's digest. `regression.sh --clean` regenerated every proposal, binding and
   derivation record, and resealed the live `snapshots/`.
4. **Slice 2 design.** Paper 04 gains section 7, parallel listening: an EV_ `subject` is the
   partition key, the listener keeps one cursor per atom and partition, a run started by an event
   commits its records, trail entry, delivery record and cursor together, and a parked event holds
   only later events about its own record. Paper 05 gains the deadline path (2.4) and section 3,
   waiting: an atom never blocks, a wait is the state of a record, `correlate` and `when` on the
   event path, a join is the waiting record's lifecycle, and time enters a run only through a time
   event.
5. **Roadmap §5 splits slice 2** into 2a, the event's shape (envelope, EV_ `meaning`, `version`,
   `subject`, typed `carries`, TI_ `paths`, outbox); 2b, the listener with one partition; and 2c,
   waiting. Slice 4 gains more than one partition and GPU-backed capabilities that declare their
   determinism as bit-exact or within a tolerance.

### Build & Test Status

**PASSING**, once the regenerated files are committed.

- `regression.sh --clean`, second run: 546 passed, 10 failed, in 20m20s. Genesis `ee176f24…`,
  bindings `7d8311c7…`. Law coverage 25 of 25, defect detection 423 of 423 (K9's planted defect
  included), mutation detection 49 of 49.
- The 10 failures are all "regenerates unchanged" on web_mail. The bytes they compared against were
  the first release's, which a failed scratch run had copied back into the live folder. Against git,
  web_mail differs only in digests the new genesis explains.
- The first `--clean` run failed 122 checks: the two CR_1 full ledgers still pinned the digests of
  their DIFFs from before the rebase.

### Open Issues

- `process/RUNBOOK.md` and `INSTANCES.md` are frozen until the release, and still name the old
  genesis.
- Paper 05 §3.3 leaves one point open: the continuing atom's `when` reads the carried record's
  state, so an event path needs that record among its atom's declared reads.

### Architectural Concerns

- **GPU capabilities and determinism.** Replay and evidence assume bit-exact runs. A GPU capability
  must declare bit-exact or a stated tolerance, and the evidence must say which. Slice 4 decides it.
- **Asynchronous commands** ("accepted now, outcome later") wait for the deferred outcome in TE_.
- **A contract no workflow reaches** is admitted and shown in the operations view. That stays a
  visible absence, by D44.

### Next Session Should Start With

Review papers 04 §7 and 05 §3 and roadmap §5's slice 2 split. Then write `doc/PLAN_SLICE_2A.md`
for step 2a, the event's shape, and start it.
