# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-01 · D45: only a reader with standing reads, only a declared proposer proposes

### Changes Made
The owner committed the D45 work on `dev/4` in `pgc-ri2-snapshot`, `pgc-ri2-construction`,
`pgc-ri2-transformation`, `pgc-ri2-platforms`, `pgc-ri2-domains` and `.github`. This entry is
the only uncommitted change. `pgc-ri2-execution` is unchanged.

- **The leak.** The genesis inspector answered any local process through `127.0.0.1`, though the
  profile says `operator_only`. Nothing named who was reading. The standard's `v2-draft` now
  requires it: SM-13, AI-18, CA-13 and CD-18 (Changes 10 to 13).
- **Three platform ledger questions put standing in the profile.**
  - A-24 says how the inspector identifies a reader: by the operator token.
  - A-25 says who may propose: the platform architect for the platform, a domain designer for
    domains.
  - A-26 lists the reader classes. `local_unsigned` names the operator. `signed_federated` names
    operator, client and checker, and the inspector refuses clients and checkers, since only the
    operator can be identified.
  - The lane map writes them into `PPNP` as `read_surface.identified_by`, `read_surface.readers`
    and `proposers`.
- **The inspector determines every read** (`pgc-ri2-snapshot/crates/inspector/src/access.rs`).
  - It refuses a reader the profile gives no standing, also on the same machine.
  - It writes a `read` record of every read and every refusal. The record carries `principal` and
    `standing_ref`.
  - `PBRO_DETERMINATIONS_ABOUT` leaves read records out, so asking never changes the next answer.
  - The web page starts only with the token, prints one address that carries it, and keeps it in a
    cookie.
  - `--new-token` writes a token. `--release` needs none, since a stranger checks a release (AI-16).
- **Construction refuses a proposer without standing.** The condition `proposer_without_standing`
  lives in `PPCN_SEMANTIC_MODEL`. Both readers expose the proposal's `proposed_by` as `proposer`.
  `composition_holds` passes null, since it judges a whole package and no single proposal.
- **The operator token** is `state/platform/operator.token`, readable by its owner alone. The build
  writes it once. `tools/generator/baseline.py` reads `RI2_READER_TOKEN` and `RI2_READER_EVIDENCE`,
  and `build.py` and the regression set both.
- **Rows.** SM-13 is a refusal row. AI-18, CA-13 and IN-16 are `by_construction`, with proofs in
  `tools/tests/inspector_cases.py` (16 cases). CA-1 and EV-15 are restated. CD-18 needs no row,
  since `7b` is not restated.
- **Planted cases.** Parity gains the SM-13 defect and its lookalike (80 cases).
  `baseline_cases.py` drafts a domain change as `domain_designer`.
- **Regenerated.** Every domain regenerated against the new genesis. `crypto_wallet` CR 1 was
  rebased onto release `d58f6f4e…`.
- **Written up.** D45 is in `DESIGN.md`, and Changes 10 to 13 are in `PROPOSED_STANDARD_REVISION.md`.
  The runbook, both architecture files and the snapshot README show the new inspector commands.

### Build & Test Status
- **PASSING.** `regression.sh --clean`, run after the D45 commits: **580 passed, 0 failed**.
  - Every regenerated file equals its committed bytes.
  - 393 of 393 planted defects refused, 43 of 43 removed rules noticed, 0 unplanned escapes.
  - 35 of 35 conditions have a planted defect, and 32 of 35 have an admitted lookalike.
- **Genesis: `local_unsigned.0:binding` `23f5def37224…`.** The workspace `CLAUDE.md` names it.
- **Live check on the sealed genesis:**
  - `inspect … platform::PBRO_ARTIFACTS_BY_KIND kind=authority` without `--token` gives
    `refused: a reader of class unidentified has no standing`, exit 1.
  - With `--token state/platform/operator.token` it answers the three authorities.

### Open Issues
- **Read standing is one profile list, not a rule per read** (idea P25). Domain operations use a
  declared actor and an `authorization.when` rule per ingress. Platform reads use
  `read_surface.readers`. Both are explicit, but they are two models for one thing. P25 declares
  platform actors and gives each read operation its own rule.
- **`signed_federated` cannot serve clients or checkers.** The token identifies only the operator.
  A credential method for the other classes waits on P25 or a ledger answer.
- **`--show` prints any leaf.** It now needs standing and leaves a record, but it is still no
  declared read operation. Row IN-13 stays `pending`, as it was before D45.
- **The standard's `v2` is drafted, not declared.** The rows for ID-16, SU-13, EX-19 to EX-21 and
  IB-16 still carry `added_in_v2`. When the owner declares `v2`, RI-2 drops that gap and cites the
  new revision.

### Architectural Concerns
- **P25 changes the read-operation kind.** Each `PBRO` would gain an `authorization` field, and
  the inspector would evaluate the condition language. Settle P25 before a third platform appears.
- **Stable numbering** (P24) and **whether the ledger enters the snapshot** (`ROADMAP.md`, open
  decision 3) are unchanged.

### Next Session Should Start With
Decide idea P25: declared platform actors with a rule per read operation. Then audit the 146
`pending` constitution rows, starting with IN-13 (`--show`).
