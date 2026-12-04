# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-03 · D48: a computation that uses the domain's secret is a side effect

### Changes Made
The two ledger-reader fixes are committed on `dev/4`, and `regression.sh --clean` passed: 580
passed, 0 failed. This entry records D48, the domain half of PGSpec-RI1's R-1 (its decision D-50);
D47 gave the platform half. The owner committed it on `dev/4` in `pgc-ri2-platforms` (`a74d9e4`),
`pgc-ri2-transformation` (`6c28c47`), `pgc-ri2-domains` (`07b18c5`) and `.github` (`0287729`). This
entry is the only uncommitted change.

- **A C-2 computation says what it reads, in closed words.** `reads_only` is `its inputs`, the
  default, or `its inputs and the domain's secret`. The ledger check refuses any other words
  (`ledger.READS_ONLY`, `ledger.uses_secret`).
- **The side-effect kind contract gains a third effect, `{reads: domain_secret}`,** and a law each
  way: a side effect that reads the secret imports exactly `keyed_hash` and is deterministic, and
  one that imports `keyed_hash` reads the secret.
- **The generator writes a computation that reads the secret as `DBCS_<NAME>`,** realizing the same
  `DBCC_<NAME>`, with that effect, `idempotent: true` and `imports: [keyed_hash]`. It refuses one at
  stage 2 when the baseline serves no `keyed_hash` (`Baseline.serves`), and on a domain that keeps
  no state. Its M-1 place is `domain_secret`.
- **`generate_behavior.main` passes an injected baseline on to `lane`.** It dropped it, so a test's
  stand-in baseline never reached a domain with lanes.
- **Genesis is resealed: `local_unsigned.0:binding` `3ed69b616bf7…`.** The workspace `CLAUDE.md`
  names it. Every domain's proposals, bindings and derivation record regenerate. `crypto_wallet`'s
  CR 1 is rebased onto its rebuilt first release, baseline `b209b112…`.
- **Three planted defects join the regression:** two in webmail's behavior defects (7 cases), one in
  `crypto_wallet`'s ledger defects (12 cases).
- **DESIGN D48 and the runbook** say how to write, bind and check a keyed computation.

### Build & Test Status
- **`regression.sh`, scratch mode: 219 passed, 0 failed,** on genesis `3ed69b61…`. 399 of 399
  planted defects refused, 43 of 43 removed rules noticed, 0 unplanned escapes.
- **End to end, in scratch only:** a fixture of PGSpec-RI1's `web_wallet`, with a developer-written
  keyed component, built through stage 7 on `local_unsigned`: "web_wallet is complete", 14 of 14 run
  cases pass, and each created record holds the exact HMAC-SHA-256 that Python's `hmac` gives with
  `STAND_IN_SECRET`. Neither the stand-in nor the domain's own secret appears in any snapshot, record
  or evidence. The generator refuses the computation on a baseline without the door. The fixture
  stays out of `pgc-ri2-domains`, as PGSpec-RI1's D-46 asks.
- **PASSING. `regression.sh --clean`, run by the owner after the commits: 580 passed, 0 failed,**
  on genesis `3ed69b61…`. It regenerated no file that differs from its committed bytes. 399 of 399
  planted defects refused, 43 of 43 removed rules noticed, 0 unplanned escapes.
- **A first `--clean` failed 42 checks, none of them D48's.** A repeated `pgc-ri2-domains` commit and
  a second `--clean` ran while it rebuilt, and the commit recorded 292 generated files as deleted.
  That commit was dropped before any push. Run `--clean` alone, and commit only after it ends.

### Open Issues
- **`signed_federated` cannot serve clients or checkers.** They are declared with
  `verified_credential`, and this inspector verifies no credential. A credential method waits on a
  ledger answer and an inspector change.
- **`--show` prints any leaf.** It needs standing and leaves a record, but it is no declared read
  operation. Row IN-13 stays `pending`.
- **The standard's `v2` is drafted, not declared.** Rows for ID-16, SU-13, EX-19 to EX-21 and IB-16
  still carry `added_in_v2`. When the owner declares `v2`, RI-2 drops that gap and cites the
  revision.
- **A-24's question reads "How does the platform identify who reads it?"** It now sets only the
  operator's method and whether clients and checkers give a name. The wording is unchanged, so no
  answer moved. Reword it at the next template revision.
- **Four changes for `web_wallet` wait, in this order** (`RI2_CHANGES_FOR_CR_0.md` in PGSpec-RI1):
  R-2 an identifier in a declared form, Ethereum's among them; R-3 the next number for a key,
  diagnosed first, trying the earlier-step route because a keyed step links no store; R-5 chained
  execution records; R-6 keyed request entries for a domain that names personal data. R-4 and R-1
  are done. PGSpec-RI1's Q-24 may add R-7: a created record takes fixed values, such as an account's
  kind. Each has a note for the standard's `v2-draft`, and fixes
  nothing there now.

### Architectural Concerns
- **Idea P26, a rule per read operation.** It would add an `authorization` field to `PBRO`, and the
  inspector would evaluate the condition language. A rule may only narrow what the profile allows
  (`6a` §7).
- **Stable numbering** (P24) and **whether the ledger enters the snapshot** (`ROADMAP.md`, open
  decision 3) are unchanged.

### Next Session Should Start With
R-2, an identifier in a declared form, after its own plan, with PGSpec-RI1's Q-24 beside it. RI-2's
own next step stands beside them: audit the 146 `pending` constitution rows, starting with IN-13.
