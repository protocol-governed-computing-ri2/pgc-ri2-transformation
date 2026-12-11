# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-11 · instance 5 ready to cut

### Changes Made

All on `dev/5`. Instance 5, event-driven subdomain execution, is ready to cut. Slice 2 and
host-credited fuel are complete. A run now earns its fuel from the data it is handed, and D71's margin
of 64 is gone. `reference/` records it in D88 and D89 and in paper 03, section 7.7. The working plan
is deleted.

1. **The binding.** `DERB` declares `base`, `per_record` and `per_byte` in place of `budget`. Law B1
   requires a base of at least one and rates of at least zero. `PBBG` loses `margin`, and the platform
   ledger loses question C10-2. Collatz plants five binding defects.
2. **The host and the runtime.** A run starts with `base` plus `per_byte` for each request byte.
   Each store reply adds `per_record` for each record and `per_byte` for each byte, up to the node's
   ceiling. A loop that calls no host function stops at what it started with. Each run record keeps
   a step's `credit` beside its `fuel`.
3. **The component check measures the costs.** It runs each input set again three times: with each
   listed record handed back eight times, with each input eight times as long, and with each text
   the store hands back eight times as long. Each run keeps its outcome, fuel, records and bytes.
4. **The build works out the costs.** Each rate is the steepest rise a measuring run shows that keeps
   its set's outcome, as though that rate alone paid for it. The base is the dearest measured run.
5. **The profile.** `PBRO_PROFILE` gives each binding's costs and its peak: the most any run used of
   the fuel it earned. The inspector's Profile page shows it.
6. **The roadmap** marks host-credited fuel done, and parks bounded pages.
7. **The release documents.** `process/RUNBOOK.md` is current: `web_shop` builds directly, §6 reads
   the fuel profile, §7b builds web_wallet's three CRs, §7c runs events, joins, deadlines and
   scenarios, and §11 cuts instance 5. `INSTANCES.md` holds instance 5's entry, with every snapshot
   identity and component digest.

### Build & Test Status

**PASSING, apart from two git checks.** `regression.sh --clean` passed 775 of 777 on genesis
`54710b16…`. The two failures compare the regenerated seeds with git `HEAD`, and pass once the seeds
are committed. Law coverage is 39 of 39, defect detection 490 of 490, and mutation detection 60 of 60.
The host passes 4 unit tests and the runtime 41.

### Open Issues

- **A binding whose measuring runs all change outcome earns no rate,** so its credit is the dearest
  measured run. `sign_in`, `add_contact_to_group` and `retire_physical_copy` peak at 100%. Their cost
  does not grow with the data they are handed, so the peak is exact, with no headroom.
- **Collatz's transform earns 114,320 fuel per byte,** since a longer number takes more steps. Its
  own step budget bounds it.
- **Bounded pages wait,** so one request's total work has no ceiling beyond the node's.
- **A join over two steps in either order** needs an operation that may move a record from one of
  several states.

### Architectural Concerns

- **The store's guard checks for outside changes when a run opens the store, not when it commits.**
  Slice 4's revision check replaces it.
- **Federation's open questions** (paper 01 §14) come before slice 3.

### Next Session Should Start With

Check that instance 5 is cut: `main` carries `instance-5` in every repository, and development is on
`dev/6`. Then ask the user whether federation's open questions (paper 01 §14) come next, before
slice 3.

