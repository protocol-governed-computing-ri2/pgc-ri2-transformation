# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-11 · slice 2b closed

### Changes Made

All on `dev/5`. Slice 2b, the listener, is complete. Its working plan is deleted, and `reference/`
records what it built in D75 to D81.

1. **What slice 2b built.**
   - D75, the standing policy: an event path names in `authorized_by` a row of its own domain's
     constitution, and that row authorizes the operation on the event (law T3).
   - D76, ledger question O-6 and the change request's `LS` element.
   - D77, platform section C15 and the `PBLS` listener.
   - D78, the runtime's listener (`crates/runtime/src/listener.rs`) and the `deliver` binary.
   - D79: a declared outcome settles a delivery, and a stop parks it at the bound. A parked event
     holds only the later events about its own record.
   - D80: each execution record names its `trigger`, and its `cause` for a run an event started.
   - D81: a generated component writes a field of an optional input only when the request holds it.
2. **The proving case.** web_wallet's CR_2: accepting a user who gave a public key opens the user's
   wallet through an event path. The regression's listener section runs the chain, a repeat, a
   replay, a park and its release, and a policy refusal.
3. **The close.**
   - The ledger refuses an O-6 answer in a domain whose operations find the caller's account, since
     a run an event starts acts for no caller. address_book plants the defect.
   - web_mail's CR_2 answers its event meanings, so every domain's events now state one.
     `doc/EVENT_MEANINGS.md` is deleted.
   - Papers 04 and 05 and execution's ARCHITECTURE state what holds now. The roadmap marks 2a and 2b
     done.

### Build & Test Status

**PASSING**, on the assumption that the final `regression.sh --clean` passes. The run before the
close passed 682 checks with 0 failed, on genesis `dd042f98…`. Law coverage was 36 of 36,
defect detection 453 of 453, and mutation detection 49 of 49. `--domain web_mail` passed 53 checks,
with CR_2 included.

### Open Issues

- **A record kept before a field existed.** The event envelope copies a carried field from the
  record. A user registered before web_wallet's CR_2 holds no public key, so accepting one stops
  the run. Slice 4's store engine owns migrations.
- **An event-started run acts for no caller.** Domains with accounts can't listen yet. A rule about
  whose account such a run acts for waits for a domain that needs it.
- `process/RUNBOOK.md` and `INSTANCES.md` stay frozen until the instance-5 release.

### Architectural Concerns

- **Implementation is shared across a CR chain.** A component's input sets must hold for every CR's
  version of the component.
- **Retry after an outside-world change** (paper 03, open question 5) and the store engine are slice
  4's.
- **Federation's open questions** (paper 01 §14) come before slice 3.

### Next Session Should Start With

Plan slice 2c, waiting, from roadmap §5.3:
- `correlate`: an event finds the waiting record it advances;
- `when` on an event path: the waiting record's lifecycle is the join;
- the deadline path: the platform scheduler raises a time event, and components never read a clock;
- the proving case: a process waits for two events, and cancels itself when its deadline passes.

Write its working plan as `doc/PLAN_SLICE_2C.md`, and get it approved before building. The 2c work
extends `listener.rs`.

