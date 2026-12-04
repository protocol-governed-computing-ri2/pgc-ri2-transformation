# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-03 · R-4: the request log keeps the events each run announced

### Changes Made
The D46 work is committed on `dev/4` (see its entry in this file's history). This entry records the
first of six changes that PGSpec-RI1's take-2 asks of RI-2 for `web_wallet`'s genesis (its
`take_2/RI2_CHANGES_FOR_CR_0.md`, owner decision D-44). Only `pgc-ri2-execution` changed, and it is
uncommitted.

- **A request-log entry keeps `announced`,** the events its run announced, when there are any
  (`crates/runtime/src/lib.rs`). The log's announcing entries are then the domain's event ledger.
  Each event names the records it carries by identifier, so the entry still holds no content.
- **`run-cases` checks it** (`crates/checks/src/run_cases.rs`). In a domain that keeps a request log,
  the last entry must name exactly the events the run announced.

### Build & Test Status
- **PASSING.** `cargo test --release` in `pgc-ri2-execution`: every test passes.
- **`regression.sh`, scratch mode: 219 passed, 0 failed.** Genesis stays `4dae1084f85e…`. 395 of 395
  planted defects refused, 43 of 43 removed rules noticed, 0 unplanned escapes.
- **The check bites.** With a runtime that drops `announced`, `run-cases` fails 6 of 40
  `book_library` cases and 6 of 30 `crypto_wallet` cases, each with "the log entry names the events
  [], and the run announced …". With the change restored, 40 of 40 and 30 of 30 pass.
- `--clean` has not run. No committed file is generated from the log, so the analyst expects no
  regenerated file to change.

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

### Architectural Concerns
- **Idea P26, a rule per read operation.** It would add an `authorization` field to `PBRO`, and the
  inspector would evaluate the condition language. A rule may only narrow what the profile allows
  (`6a` §7).
- **Stable numbering** (P24) and **whether the ledger enters the snapshot** (`ROADMAP.md`, open
  decision 3) are unchanged.

- **Five more changes wait, in this order** (`RI2_CHANGES_FOR_CR_0.md` in PGSpec-RI1): R-1 a keyed
  hash the platform offers; R-2 an identifier in a declared form, Ethereum's among them; R-3 the next
  number for a key, diagnosed first; R-5 chained execution records; R-6 keyed request entries for a
  domain that names personal data. Each has a note for the standard's `v2-draft`, and fixes nothing
  there now.

### Architectural Concerns
- **Idea P26, a rule per read operation.** It would add an `authorization` field to `PBRO`, and the
  inspector would evaluate the condition language. A rule may only narrow what the profile allows
  (`6a` §7).
- **Stable numbering** (P24) and **whether the ledger enters the snapshot** (`ROADMAP.md`, open
  decision 3) are unchanged.

### Next Session Should Start With
R-1, a keyed hash the platform offers, after its own plan. RI-2's own next step stands beside it:
audit the 146 `pending` constitution rows, starting with IN-13.
