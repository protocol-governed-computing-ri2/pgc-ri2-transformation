# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-11 · slice 2 closed

### Changes Made

All on `dev/5`. Slice 2c, waiting, is complete, and with it slice 2. Its working plan is deleted.
`reference/` records what it built in D82 to D87, and `web_shop/dossier/BUSINESS_WEB_SHOP.md` keeps
the proving case's business description for later change requests.

1. **Contracts and laws.** The event path gains `when: {carried, in}`, the ingress gains the
   `deadline` path, and a constitution row may authorize `on_deadline`. Laws C1 (the key is the
   correlation), W1 (a join waits on a record the workflow reads) and D1 (a deadline waits in a state
   its record can leave) hold in both readers, and T3 covers deadlines. book_library plants them.
2. **The ledger.** O-6 gains `when`. O-7 `waits` names the operation time starts, the record, the
   state, the seconds and a reason. The ledger checks C1, W1 and D1 itself. The change request gains
   the `DL` element. web_wallet plants 12 new ledger defects.
3. **The runtime.** The listener takes a join only while its record stands in a listed state, and
   settles any other delivery as `not_taken`. The scheduler alone reads the clock: after each request
   it raises each due time event in a trail entry of its own, and the listener delivers it like any
   event. `deliver --now` sets the time.
4. **Run cases and scenarios name what their events start.** A run case's `delivers` lists the
   outcome of each run its own events start, or none. The runner checks them, and a transition only
   a listener takes counts as run when a case delivers it. A scenario step may name `delivers`, and a
   `time` step lets time pass (D86).
5. **The proving case, `web_shop`** (D87). A signed `CR_0`: a unit carries its order's stage,
   shipping joins on the pick, and an order left unpaid for an hour cancels itself and puts its unit
   back on the shelf. 28 run cases, eight components with input sets, and a 41-step scenario that
   reaches 30 of 30 outcomes. Its page on the web edge plays any story by hand.
6. **The roadmap** marks slice 2 done, adds host-credited fuel as the next item, parks fuel as a time
   slice, and parks a move from one of several states (a join over two steps in either order). Slice
   4 notes that a join's and a deadline's state reads join the run's revision set.

### Build & Test Status

**PASSING.** `regression.sh --clean` passed 777 checks with 0 failed, on genesis `61f3096f…`. Law
coverage is 39 of 39, defect detection 489 of 489, and mutation detection 60 of 60. The runtime
passes 41 unit tests.

### Open Issues

- **A join over two steps in either order** needs an operation that may move a record from one of
  several states. `web_shop` pays before it picks until a change request needs it.
- **A generated component does no arithmetic,** so stock is units, not a count.
- **The canonical form refuses text that reads as a decimal number,** so a price is in pence. A
  decimal input from a page stops at the store unless a rule refuses it first.
- **The web page has no clock control.** `deliver --now` lets time pass from a terminal.
- **A record kept before a field existed** still stops a run that carries the field. Slice 4's store
  engine owns migrations.
- `process/RUNBOOK.md` and `INSTANCES.md` stay frozen until the instance-5 release.

### Architectural Concerns

- **The store's guard checks for outside changes when a run opens the store, not when it commits.**
  Two processes writing one domain at once could lose a commit. Slice 4's revision check replaces it.
- **Fuel budgets** still use D71's margin of 64. Host-credited fuel replaces it.
- **Federation's open questions** (paper 01 §14) come before slice 3.

### Next Session Should Start With

Plan host-credited fuel, from roadmap §5.3:
- the component check measures `a`, the fixed cost of the longest path, `b`, the fuel per record
  read, and `c`, the fuel per input byte, and the binding records all three;
- the runtime starts a run with `a + c·bytes`, and adds `b` for each record a store read returns;
- a query reads at most one page of a declared size;
- D71's margin goes.

Write its working plan as `doc/PLAN_FUEL.md`, and get it approved before building. Instance 5's
release may come first, at the user's call.

