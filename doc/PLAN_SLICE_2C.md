# Plan — Slice 2c: waiting

Working plan. Delete it when slice 2c closes.

Slice 2c lets a process wait. An atom never blocks: a wait is the state of a record. One event
advances the waiting record, a join takes the next step once the record has reached the state that
ends the wait, and time enters only as a time event the platform raises. Paper 05 §2.4 and §3 give
the design.

## 1. What holds today

| Part | Today |
|---|---|
| Finding a record | A workflow that changes an existing record names it in `intent.key`, through a reference input of that record's type (K10, D70). The runtime finds the record by that input, and `finds` gives the outcome when it is missing or in another state |
| Event path | `event`, `authorized_by` and `inputs` under laws T1 to T3. An input can take a carried record's identity, so a path can already fill the key |
| Listener | One cursor per listening workflow and partition. It settles each delivery, parks a stop, and releases on the operator's word (D78, D79) |
| Trail | Each log entry names the time, the run and every record the run changed. So the trail already says when a record entered its state |
| Run record | `trigger` takes `command`, `event` or `deadline`. Slice 2b writes the first two |
| Time | No component reads a clock. The runtime reads one only to stamp the observational `at` and `occurred_at` |

## 2. Decisions

| # | Decision |
|---|---|
| 2c-1 | **Correlation is the key.** An event path into a workflow that changes an existing record fills the workflow's `key` input from a record the event carries, of the key's type. Law C1 states it. RI-2 adds no `correlate` field, because `intent.key` already names the record the run advances. Inside one domain, the trail's commit order means an event never arrives before its record exists. A missing record ends in the workflow's own `finds` outcome |
| 2c-2 | **A join is `when` on an event path: `{carried, in}`.** The path takes the event only when the carried record stands in one of the listed lifecycle states. The listener reads the state from the store. When the record stands elsewhere, the delivery settles as `not_taken`, with a delivery record and no run. Law W1: each state is in the record type's lifecycle, and the record type is among the workflow's reads. A list of states, not a condition, keeps the join checkable at construction |
| 2c-3 | **The deadline path.** `deadline: {record, state, after}`, with `authorized_by` and `inputs`, each input `from: record`. `after` is a whole number of seconds. Law D1: the state is a non-final lifecycle state of the record type, and the workflow's key takes the record |
| 2c-4 | **The scheduler raises time events into the trail.** A time event is an entry of its own in the domain's log, committed alone. Its identity is the digest of the record type, the record, the state and the time the record entered it. That time comes from the trail entry that last changed the record. The listener then delivers it to the deadline path like any event, so cursors, parking, release and repeats apply unchanged. Raising the same deadline again finds its identity on the trail and adds nothing |
| 2c-5 | **Only the scheduler reads the clock.** `serve` raises due time events after each request, and `deliver --now <time>` raises them at a given time, so a test needs no waiting. A run a deadline starts records `trigger: deadline`, and its `cause` is the time event |
| 2c-6 | **A standing policy authorizes a deadline too.** A constitution row's `authorizes` holds `on_event` or `on_deadline`, the record type and state, and law T3 covers both paths |
| 2c-7 | **The ledger asks O-7, `waits`.** It names the operation that time starts, the record type, the state, the seconds and a `reason`. It names no inputs: the run takes only the record that waited, so the operation requires no other input. O-6 gains `when`. The ledger checks C1, W1 and D1 itself, before any lane exists. The change request gains a `DL` element, and an `LS` element may hold `when` |

## 3. The proving case

A new domain, `web_shop`, carries it, as paper 05 §3.5 sketches it. It acts like a small online
shop, and exists to test scenarios. Three roles use it:

| Role | Does |
|---|---|
| shopkeeper | adds an item to the catalog with a price and a stock count, and restocks it |
| customer | places an order for one item and a quantity, and pays for it |
| warehouse | reserves the order's stock |

An order waits for its payment and its stock. Paying and reserving each move the order one step, in
either order, and each announces an event that carries the order. Shipping listens for both events,
and takes the one that finds the order paid and in stock. An order left unpaid past its deadline
cancels itself. Reserving more than the item holds is refused, so the order waits for a restock.

Each operation acts on one record (O-1), so stock moves through events. Reserving takes the
quantity from the item and announces `stock_reserved`, which carries the order. Cancelling moves
the order and announces `order_cancelled`, which carries the order, its item and its quantity.
`release_stock` listens for it, and puts the quantity back only when the order held a reservation.
Every event the shipping join waits on names the order as its `subject`, so all of an order's
events share a partition and arrive in commit order.

`web_shop` arrives as its own signed `CR_0`, with the input sets of each side effect. Its binding
names the web edge, so `serve` gives it a page, and a person can play any scenario by hand. Its
scenario plays one order per case:

| Order | Steps | Ends |
|---|---|---|
| 1 | place, pay, reserve | shipped |
| 2 | place, reserve, pay | shipped |
| 3 | place, reserve, deadline passes | cancelled; the stock goes back |
| 4 | place, deadline passes, pay | cancelled; the payment is refused |
| 5 | place, reserve refused, restock, reserve, pay | shipped |
| 6 | place, pay, deadline passes, the time event repeats | waiting for stock; neither event cancels |

`web_shop` stays small. It takes no real payment, holds no accounts and no carts, and an order names
one item. Orders with several items, refunds and returns arrive later, as its own change requests,
when a slice needs them.

The run cases and the regression prove:

- the process completes whichever of its two events arrives first;
- the join takes the next step only once both have arrived;
- the deadline cancels the process once, across a replay and a repeat of the time event;
- a deadline that arrives after the process has moved on changes nothing;
- every step leaves a run record, or for a join that waits, a delivery record.

## 4. Steps

| Step | Work | Repositories |
|---|---|---|
| 1 | Contracts. The event path gains `when`, the ingress gains the `deadline` path, and the constitution row gains `on_deadline`. Laws C1, W1 and D1 in both readers, with planted defects | platforms, construction, transformation |
| 2 | Ledger. O-6 gains `when`, and O-7 `waits` arrives with its checks, its generators and the change request's `DL` element | transformation |
| 3 | Runtime. The listener evaluates `when`, the scheduler raises time events, and `deliver --now` gives the time | execution |
| 4 | The proving case: `web_shop`'s `CR_0`, its input sets, run cases, scenario and a regression section | domains, .github |
| 5 | Close. DESIGN decisions, papers 03, 04 and 05, the SOTU. §3 moves into `web_shop/dossier/BUSINESS_WEB_SHOP.md`, the shop's business description, so later change requests can start from it | transformation, domains |

Each step ends with `regression.sh --clean` passing.

## 5. Done when

- The proving case completes whichever event arrives first, cancels once on its deadline across a
  replay, and leaves a run record for every step of the wait (roadmap §5.3, 2c).
- Laws C1, W1 and D1 each have a planted defect that construction refuses.
- Every earlier run case passes unchanged.
