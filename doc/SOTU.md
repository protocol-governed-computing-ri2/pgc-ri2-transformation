# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-08 · intent merged into the workflow; the atom model settled in four levels

### Changes Made

1. **IN_ merged into WF_ (design D60).** All seven repositories, committed on `dev/4`.
   - The workflow holds a required `intent` section: `operation`, `inputs`, `affects`, `works_out`.
     The intent kind, `PPKC_INTENT` and the code `DBIN` are gone. 47 intent files went.
   - The workflow names its `ingress` and `egress`. Rule GO-5 forbids a contractual ingress or egress
     from referring to an operational workflow, so the reference runs from the workflow.
   - `PPKC_WORKFLOW` holds rules K1, K2, K4 and law N1. The execution plan drops its `intent` entry.
   - Runtime, inspector, construction, generators, model view, run cases (`workflow` field) and
     planted defects follow.
   - The platform ledgers drop `DBIN intent` from A-2, with new decision entries. Seeds regenerate.
   - The `web_mail` and `crypto_wallet` CR diffs were reprojected and rebased onto rebuilt releases.
   - The genesis is resealed: `local_unsigned.0:binding` is `667a755a8720…`. `CLAUDE.md` follows.
2. **The atom model is settled on paper** (`.github/doc/`, committed except the plan):
   - `00` origins; `01` federation architecture (four levels, NHC-OS test case, expert patches);
     `02` Domain Atom; `03` module and State Atom spec (laws M1 to M6); `04` EV_; `05` TI_/TE_
     (command and event paths); `06` the three implementation slices.
   - Four levels: an atom owns behavior, a module owns state, a domain owns governance, a federation
     composes. One module per record type, one atom per transition, every read declared.
   - D-77 stays: one event per atom, one instance per successful run, reads included.
3. **`PLAN_SLICE_1.md`** (uncommitted): slice 1 in 10 steps, with owner decisions D1 to D5 agreed.
4. **`CLAUDE.md`** (workspace root, unversioned): read-first item 4 and the four-level bullet.

### Build & Test Status

**PASSING.**
- `regression.sh --clean` after the merge commits: 581 passed, 0 failed. Law coverage 15 of 15,
  defect detection 405 of 405, mutation detection 46 of 46, 0 unplanned escapes.
- Since then only documents changed. Re-run now: genesis `check_lanes` 27 candidates, 0 refused;
  `check_census` every requirement in one place; Rust tests 61 passed, 0 failed.

### Open Issues

- `PLAN_SLICE_1.md` is uncommitted.
- `crypto_wallet` is to be deleted, only after its ~35 regression checks move to `web_wallet`
  (plan §4).
- `address_book` announces no events, and one `book_library` atom announces three. Both break
  D-77. Slice 1 step 8 fixes them before the D-77 law lands (step 9).
- `01`, `03`, `04`, `05` and `06` hold open questions in their last sections.

### Architectural Concerns

- The module (`DPMD`, definitional) is new. The child names its parent, to keep GO-5.
- Law M3 forbids links across modules. A relation across modules is a reference field and never
  cascades.
- `web_wallet`'s Ethereum alignment: identity (`user`) and wallet (`wallet`, `eth_account`). The user
  supplies a public key (D1). Business custody needs a platform key door later.
- The store layout (one folder per domain) waits for federation, in slice 3.

### Next Session Should Start With

Read `.github/doc/PLAN_SLICE_1.md`, then start step 1: the module kind `DPMD`, the `module` field, and
laws M1 to M6 in the platform policy, in one genesis-reseal batch.
