# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-04 · `web_mail` `CR_0` beside `webmail`, and three runtime decisions

### Changes Made
The collatz rehost is committed and passed `regression.sh --clean`, 584 of 584. This entry adds
`web_mail`, PGSpec-RI1's rehost of `webmail` one workflow at a time (its D-79, D-80), and three
decisions it needed. Nothing here is committed yet.

- **`web_mail` enters `pgc-ri2-domains/`, at `CR_0`: list the inbox.** PGSpec-RI1 projects its dossier
  from the package in its signed statement. It stays outside the regression, beside `webmail`, until
  its `CR_3` replaces `webmail`, and builds with its own command (runbook §7c). Its one capability,
  `list_inbox`, is generated, and equals `webmail`'s but for its names; a developer wrote its
  `INPUT_SETS.json`, with a page past the last message added. It differs from `webmail` in four
  answers: only the exact name `mailbox owner` may list; the service checks the page's form before it
  reaches the mail server; the success outcome is `inbox listed`, which announces
  `DBEV_INBOX_LISTED`; and it keeps an activity trail.
- **D53, an event that carries nothing announces only on its own outcome** (`crates/runtime`). Before,
  it announced on any run that no rule refused, such as a mail server's `no_such_page` or Collatz's
  `stopped_by_the_step_budget`. Collatz's run record changes, and with it its derivation record.
- **D54, a page past the last message is no such page** (`crates/mail`), with a new test: the mail
  client now has 12, and `regression.sh` expects 12.
- **D55, the mail page offers what the domain declares, as its declared actor** (`crates/http`). It
  needs only a list operation, links, marks and sends only when the domain can, and runs each mail
  operation as `mailbox owner`; the secrets file's name stays the person's name. `webmail` runs as
  before.

- **PGSpec-RI1 moves into this organization as `pgc-ri2-specifications`** (its D-81), beside the
  other repositories in this workspace. Runbook §7b and §7c name its `domains/` folder, and
  `.github/ARCHITECTURE.md` and the workspace `CLAUDE.md` list it.
- **Orchestration is parked.** The tag `orchestration-parked` keeps `orchestration/`, its document and
  its test. The workspace drops its skills, its hooks and `transformation_log/`.
- **D56, a tool's folder names its stage, and its file name names its kind.** `tools/` holds
  `build.py`, then `ledger/`, `lanes/`, `proposal/`, `evidence/`, `release/`, `lib/` and `tests/`. A
  transformation is `<from>_to_<to>.py`, a check `check_<what>.py`, a view `draw_<what>.py`. Every
  path in the repositories follows. The generated artifacts change only in their provenance line, and
  every snapshot identity stays the same. `regression.sh --clean` passes 584 of 584.
- **PGSpec-RI1's tools move in as `tools/change_request/`:** `number_lines.py`, `cr_to_package.py`,
  `check_cr.py`, `package_to_ledger.py`, `draw_views.py` and `template_to_schema.py`. The CR format, its
  schema and the domain modeling rules move into `doc/`, and the CR template into `catalogs/`. Runbook
  §9f gives the commands. Each projected decision log now names its worker
  `change_request/package_to_ledger.py`, so Collatz's decision log and derivation record change once.
- **Each domain's signed CR moves into its dossier,** as
  `dossier/change_requests/cr_<n>/CR_<n>_REQUEST_<DOMAIN>.md`, with its committed `diagrams/` beside
  it (`draw_views.py` becomes `draw_diagrams.py`, since `pgc-ri2-domains` ignores `views/`). Each CR
  tool takes the CR file, and refuses one whose name disagrees with its folder or its DN-1.
  `package_to_ledger.py` writes the ledger and decision log into `dossier/` and the case requests into
  `verification/`. `check_cr.py` also reports a committed projection that differs from a fresh one,
  and `regression.sh` runs it, with `number_lines.py --check`, for all three CRs. The decision logs
  now say "from the CR", so Collatz's derivation record changes once.

### Build & Test Status
- **`regression.sh`, scratch mode: 222 passed, 0 failed,** on genesis `ab80f098…`. 403 of 403
  planted defects refused, 43 of 43 removed rules noticed, 0 unplanned escapes. `cargo test` passes:
  35 runtime tests, 12 mail, 3.
- **`web_mail`, built in scratch: "web_mail is complete", 9 of 9 run cases pass,** executable snapshot
  `dce1c839…`. Its component passes its five input sets.
- **By hand, in scratch, against the stand-in:** the first-start page asks for the mailbox; once set
  up, `/` lists Bob's message before Ann's, with its unread and attachment marks, no message links
  and no send form; page 2 of one page says "No such page."; `/message` answers 404; `stranger` is
  refused. The trail announces `DBEV_INBOX_LISTED` on `inbox_listed` only, and no evidence record
  holds a sender or subject.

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
- **`web_wallet` and `web_mail` are outside the regression** (PGSpec-RI1 D-46, D-80). `--clean` moves
  their live snapshots aside; rebuild them with runbook §7b and §7c.

### Architectural Concerns
- **Idea P26, a rule per read operation.** It would add an `authorization` field to `PBRO`, and the
  inspector would evaluate the condition language. A rule may only narrow what the profile allows
  (`6a` §7).
- **Stable numbering** (P24) and **whether the ledger enters the snapshot** (`ROADMAP.md`, open
  decision 3) are unchanged.

### Next Session Should Start With
The owner commits, runs `regression.sh --clean` alone, and rebuilds `web_wallet` and `web_mail` with
runbook §7b and §7c.
Then R-6, keyed request entries, once the owner settles EV-18. RI-2's own next step stands beside it:
audit the 146 `pending` constitution rows, starting with IN-13.
