# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-15 · slice 3g, the federation tightened, done; instance 6 ready to cut

### Changes Made

All on `dev/6`. Slice 3g is complete, and `regression_suite` is now a federation in the standard's
terms. `reference/` records it in D99 to D103, and the roadmap marks the slice done. The working
plan is deleted.

1. **Manifest versions (D99, F5).** The federation's change `n` seals manifest version `n` on
   version `n-1`, and version 0 seals on the genesis. Construction refuses any other baseline.
   `build.py federation` builds each change in order, and `--version` is gone.
2. **Each member accepts the federation (D100, F6).** The domain ledger asks B-8, and the profile
   carries the answer in `federations`. Construction refuses a manifest a member has not accepted.
   collatz_conjecture `CR_2` and web_mail `CR_5` accept `regression_suite`. address_book and
   book_library accept it in `CR_0`.
3. **Domain authorities (D101, D102).** B-2 `authority` generates the domain's own `DPAU`.
   web_wallet `CR_4` and web_shop `CR_2` make each an authority. Construction counts three
   authorities among the members, so `regression_suite` composes a federation.
4. **An erasable value never crosses (D103, P1, V4).** A change names the fields it erases, and no
   event may carry one. The store's `erase` drops them. web_wallet's `forget_user` erases a user's
   names and email address, and publishes `user forgotten`.
5. **The regression and the runbook.** The regression checks F5, F6, the authorities and the
   erasure. Its stale expectations now match slice 3g. The runbook gains section 7d, the federation,
   and every repository loop names `pgc-ri2-federations`. `.github/INSTANCES.md` holds instance 6,
   with every identity a clean rebuild gives.

### Build & Test Status

**PASSING.** `regression.sh --clean` passed 891 of 891, twice. Law coverage is 47 of 47, defect
detection 504 of 504, mutation detection 63 of 63, and no defect escapes unplanned. The genesis is
`480366bb84a4…`.

### Open Issues

- **No subscriber acts on a member's forgetting.** web_shop could retire a customer when the wallet
  forgets the user. A find reads a record only by its store id, and the event carries the wallet's id.
  That waits for a find by a record's identity fields.
- **No published event carries a name or an email address.** web_mail sends a notice in place of an
  introduction, which waits for consent.
- **The shop records customers, and no rule reads them.** That waits for a projection's freshness
  bound.

### Architectural Concerns

- **State and domain atoms need a new approach.** Three drafts start it: `draft_06_design_state_atom.md`,
  `draft_software_system_model_and_mathematical_foundation.md` and
  `draft_pgc_conformance_requirements.md`. They sit outside the repository, in `~/Desktop/dev:7/`,
  and return to `doc/` on `dev/7`. Instance 6 leaves them out.
- **Namespaces, service contracts, consent and placement binding** wait in the roadmap's section
  5.4, each with the need that brings it.
- **Members on different platforms** stay paper 01's open question 6.

### Next Session Should Start With

Bring the three drafts back into `doc/` on `dev/7`. Then plan the new approach to state and domain
atoms from them, as a working plan in `doc/`, before any code changes.
