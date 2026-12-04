# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-04 · `collatz_conjecture` rehosted from PGSpec-RI1

### Changes Made
D49 to D52, `web_wallet` and runbook §7b's new path are committed. This entry rehosts
`collatz_conjecture`: PGSpec-RI1 now specifies it, from a signed problem statement (its D-73,
D-74), as it does `web_wallet`. Nothing here is committed yet.

- **Collatz's dossier is projected by PGSpec-RI1.** Its ledger and decision log come from the
  package in `pgspec-ri1-domains/collatz_conjecture/dossiers/cr_0/problem_statement.md`. Every
  generated artifact regenerates. Three answers change what the domain does:
  - **It keeps an activity trail** (C-5, PGSpec-RI1 D-19), in place of no record of requests. The
    profile now names C-5, and run cases take `request_log: true`.
  - **It announces `sequence computed`** (`DBEV_SEQUENCE_COMPUTED`, new). The event carries no
    record, and nobody hears it yet. The success outcome takes the event's name, so `shows the
    sequence` becomes `sequence computed` here, in `ARCHITECTURE.md`, the runbook and
    `regression.sh`.
  - **A refusal by name shows its message,** as every other refusal does.
- **`run_cases` counts lines only in the bound places** (`crates/checks/src/run_cases.rs`), such as
  collatz's result log. It now skips the record store, `records.json` and its guard, which holds the
  request log; and a case that keeps "only a trail entry" keeps no line.
- **The decision log confirms each list answer as a whole too.** The profile cites B-3 and C-5
  whole, and the legacy logs held those entries by hand. PGSpec-RI1's `project.py` now writes them,
  for `web_wallet` as well, so every artifact traces to a confirmed answer.
- **Collatz's planted defects follow the new wording:** five ledger defects, the case defect's
  outcome, and build defect G2, whose names now end with C-5. The count stays 403.

### Build & Test Status
- **`regression.sh`, scratch mode: 222 passed, 0 failed,** on genesis `ab80f098…`. 403 of 403
  planted defects refused, 43 of 43 removed rules noticed, 0 unplanned escapes. Collatz's release
  traces 15 of 15 artifacts to a confirmed ledger answer. `cargo test` in `pgc-ri2-execution`
  passes: 35 runtime tests, 11 and 3.
- **`web_wallet`, built in scratch with its new decision log: "web_wallet is complete", 17 of 17 run
  cases pass,** executable snapshot `75ed835c…`, unchanged. Its derivation record names the new log.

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
- **One change for `web_wallet` waits:** R-6, keyed request entries for a domain that names personal
  data, after the owner settles what EV-18 promises (PGSpec-RI1 D-44). R-1 to R-5 and R-7 are done.
- **`web_wallet` is outside the regression** (PGSpec-RI1 D-46). `--clean` moves its live snapshot
  aside; rebuild it with runbook §7b.

### Architectural Concerns
- **Idea P26, a rule per read operation.** It would add an `authorization` field to `PBRO`, and the
  inspector would evaluate the condition language. A rule may only narrow what the profile allows
  (`6a` §7).
- **Stable numbering** (P24) and **whether the ledger enters the snapshot** (`ROADMAP.md`, open
  decision 3) are unchanged.

### Next Session Should Start With
The owner commits, runs `regression.sh --clean` alone, and rebuilds `web_wallet` with runbook §7b.
Then R-6, keyed request entries, once the owner settles EV-18. RI-2's own next step stands beside it:
audit the 146 `pending` constitution rows, starting with IN-13.
