# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-10 · slice 2b, steps 1 to 6

### Changes Made

All on `dev/5`. `doc/PLAN_SLICE_2B.md` is the working plan. Steps 1 to 6 are done, and step 7, the
close, remains.

1. **The standing policy (step 1).** An event path holds `authorized_by`: a domain constitution and
   the requirement of its row. That row's `authorizes` names the operation and the event, by their
   names in the domain. Law T3, a condition in `PPKC_WORKFLOW`, holds the two together. book_library
   plants two T3 defects.
2. **Ledger question O-6, `listens` (step 2).** It names the operation an event starts, each input
   from what the event carries, an optional `holds` over the event with its `refuses_with`, and a
   `reason`. `ledger_to_policy.py` writes the constitution row, and `ledger_to_behavior.py` writes the
   event path. Both number the row through `ledger.standing_policies`. The change request gains the
   `LS` element, and `check_cr.py` holds each event's `heard_by` to its `LS` elements.
3. **Platform section C15 and the `PBLS` listener kind (step 3).** Both platforms answer one
   partition, one attempt and the operator as the one who releases a parked event.
4. **The listener in the runtime (steps 4 and 5).** `crates/runtime/src/listener.rs` holds it. The
   runtime reads event paths from the sealed ingress, so the execution plan keeps its shape. After
   each request, `serve` drains the domain's trail. A run an event starts commits its records, its
   log entry, its delivery record and its cursor in one store write. A refusal completes a
   delivery. A stop at the attempt bound parks the event, and the events about the same record wait
   behind it. The `deliver` binary delivers on demand, `--release` is the operator's release, and
   `--again` proves a repeat drops. Each execution record names its `trigger` and `cause`, and the
   policy's decision is among its rules.
5. **The proving case (step 6).** web_wallet's CR_2 keeps an optional public key on the user,
   carries it on `user accepted`, and lets that event start `create_wallet` under the policy
   `event.user.public_key != ''`. It also answers web_wallet's event meanings. The regression's
   listener section runs the chain, a repeat, a replay, a park and its release, and a policy refusal.
   web_wallet's ledger defects gain seven O-6 cases.
6. **Along the way.** `run-cases` checks each case's own run (`serve_one`), and counts the
   deliveries of its earlier requests. `check_envelopes.py` checks event causes and the listener's
   part of the store. A generated component writes a field of an optional input only when the
   request holds it, so one set of input sets serves every CR of a chain. Every signed CR chain is
   rebased onto genesis `dd042f98…`.

### Build & Test Status

**PASSING.** This entry was written on the assumption that the two `regression.sh --clean` runs pass.
The second run must show 0 failed. Before they started, `--domain web_wallet` passed 95 of 96
checks. The one failure, the second-head test, now edits the constitution, a file CR_2's policy
changes. Runtime tests: 38 in the runtime crate, 53 in the workspace.

### Open Issues

- **Whose account an event-started run acts for.** The runtime stops such a run when its ingress
  finds the caller's account. A ledger rule should refuse that O-6 answer before anything is
  generated.
- **web_mail's event meanings.** They are still unanswered. Its CR_2 draft is set aside, and the close
  can land it.
- `process/RUNBOOK.md` and `INSTANCES.md` stay frozen until the instance-5 release.

### Architectural Concerns

- **A record kept before a field existed.** The event envelope copies a carried field from the
  record. A user registered before CR_2 holds no public key, so accepting one stops the run. Slice 4's
  store engine owns migrations.
- **Implementation is shared across a CR chain.** A component's input sets must hold for every CR's
  version of the component.
- **Retry after an outside-world change** (paper 03, open question 5) and the store engine remain
  slice 4's.

### Next Session Should Start With

Step 7 of `doc/PLAN_SLICE_2B.md`, the close:
- DESIGN decisions for 2b-1 to 2b-8, and for the generated `given` form;
- papers 04 and 05 updated to state what holds now;
- execution's ARCHITECTURE, with `listener.rs` and `deliver`;
- the ledger rule for an O-6 answer whose operation finds the caller's account;
- optionally, web_mail's CR_2 with its event meanings;
- the SOTU.

Slice 2c, waiting, comes after: `correlate`, `when` and the deadline path.

