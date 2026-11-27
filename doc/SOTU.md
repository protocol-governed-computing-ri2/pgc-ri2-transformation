# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-27 · Every system gains a binding part: PERB and DERB

### What changed
- **D41 and D42 are decided.** Every system has three parts: policy, behavior and binding. One
  snapshot will hold the platform and the domain as members, and each snapshot will carry a name
  such as `address_book.3@local_unsigned.1`. `ROADMAP.md` item 9 holds the two steps still open.
- **The binding kinds are built.** `DBRB` becomes `DERB`, the domain execution runtime binding,
  in `registry/domain-binding/`. The platform gains `PERB`, in `registry/platform-binding/`: the
  component digest moved out of each `PBCS` into its own `PERB`. A binding kind declares `part`
  instead of `lane`, and `PPCN_KIND_VOCABULARY` checks that each entry names one of the two.
- **The platform ledgers changed A-2,** confirmed by the designer, so the kind vocabulary admits
  `PERB` and `DERB`. Both geneses reseal.
- **Law K7** refuses an M-1 binding that places a record-keeping operation outside
  `domain_records`. A planted defect in `address_book` proves it.
- **The kind index carries `part`,** and the inspector groups kinds by lane or part.
- crypto_wallet's `CR_1` is rebased on its rebuilt first release.

### Gate
- `--clean`: 572 passed. The 2 failures are the seeds checks, which compare with git, and pass
  once the regenerated seeds are committed.
- The four measures:
  - 14 of 14 laws have a planted defect;
  - 373 of 373 planted defects are refused;
  - 43 of 43 removed rules are noticed;
  - no unplanned escape.
- Genesis: `local_unsigned` `73f56128…`.

### Open
- D41's member snapshot and D42's names (`ROADMAP.md` item 9).
- `signed_federated` runs every node role in one process; a real federation is open.
- A release package carries no signatures yet.
- The independent conformance checker, and standard revision `v2`.
