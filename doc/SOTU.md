# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-10 · slice 2a closed

### Changes Made

All on `dev/5`. Slice 2a is complete. Its working plan is deleted, and `reference/` now records
what it built.

1. **What slice 2a built, by decision.**
   - D68: the shared writer and field positions (law O1).
   - D69: the event contract, with `meaning`, `subject` and typed carried records (V1, V2, V3).
     No event carries a version: the snapshot fixes an event's shape (D36).
   - D70: typed record inputs (I1) and `intent.key` (K10).
   - D71: measured fuel budgets (B1). A budget is the most fuel the component check measured, times
     the platform's margin of 64. The node's ceiling is 1,000M.
   - D72: the event envelope, filled by the runtime on each announced event.
   - D73: ingress paths, each one command or one event (T1, T2). Each execution record names its
     `trigger`.
   - D74: the fuel profile, `PBRO_PROFILE`, with the inspector's Profile page.
   - Collatz's CR_1 restates EV-1 with its meaning. `tools/lanes/draw_meta_model.py` draws the
     meta-model from the sealed kind contracts, one Mermaid class diagram per lane.
2. **The close.**
   - Papers 03, 04 and 05 state what holds now and what comes next.
   - `catalogs/COHERENCE_LAWS.md` and ARCHITECTURE §5 list the ten new laws: K9, K10, I1, V1 to
     V3, T1, T2, B1 and O1. The law coverage measure now counts them.
   - `doc/PLAN_SLICE_2A.md` and `doc/TRACER_WEB_WALLET.md` are deleted. The writer's comments cite
     D68.

### Build & Test Status

**PASSING.** `regression.sh --clean`: 662 passed, 0 failed, in 4m56s, down from 28m44s. Every
regenerated file equals its old bytes. Genesis `1a014895…`, bindings `18493874…`. The default
mode passes 300 checks in about 6 minutes.

- Law coverage 35 of 35. Defect detection 445 of 445. Mutation detection 49 of 49. Escapes 0
  unplanned.

### Open Issues

- `process/RUNBOOK.md` and `INSTANCES.md` stay frozen until the instance-5 release. They still name
  an old genesis.
- web_mail and web_wallet answer no event meanings until slice 2b. `doc/EVENT_MEANINGS.md` waits
  for them.
- book_library's scenario never changes a title. Only a regression probe exercises a carried field.
- Paper 05 §3.3: the continuing atom's `when` reads the carried record's state. An event path
  therefore needs that record among its atom's declared reads.

### Architectural Concerns

- **Budgets follow the run cases.** A store-backed component's fuel grows with its records. A large
  store can exhaust a budget its run cases never reached. No workflow routes `budget_exhausted` yet.
- **Retry after an outside-world change** (paper 03, open question 5). Slice 4 decides it.
- **The store engine.** One JSON file per domain is rewritten whole. Slice 4 picks a transactional
  store per subdomain.
- **Federation's open questions** (paper 01 §14, questions 3 to 5) come before slice 3's plan.

### Next Session Should Start With

Start slice 2b, the listener, from roadmap §5. The regression now runs in about 5 minutes, so it
needs no parallel jobs. The canonical reader in `pgc-ri2-snapshot` checked the rest of the input as
UTF-8 once per string character. Every snapshot read was quadratic, and a full run took 29 minutes.
It now reads each character from the text it checked once. `inspect --release --trace` takes
several artifacts and verifies the package once. `checks.log` records each check's seconds.

