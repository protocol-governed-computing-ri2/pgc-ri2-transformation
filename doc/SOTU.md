# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-01 · D46: a reader is a declared platform actor

### Changes Made
The owner committed the D46 work on `dev/4` in `pgc-ri2-snapshot` (`5e83138`),
`pgc-ri2-transformation` (`24d004e`), `pgc-ri2-platforms` (`a08d6c2`), `pgc-ri2-domains`
(`add4513`) and `.github` (`f3c9aec`). This entry is the only uncommitted change.
`pgc-ri2-construction` and `pgc-ri2-execution` are unchanged.

- **Idea P25 is settled as option B, actors only.** The owner chose it over a rule per read.
- **A new kind, `platform_actor`, code `PBAC`, in platform behavior.**
  - `PPKV` lists it, and `PPKC_PLATFORM_ACTOR` is its contract. `PPAU_PLATFORM` governs it.
  - Each actor holds `actor`, a word, and `identified_by`: `operator_token`, `declared_name`,
    `verified_credential` or `not_identified`.
  - A-2 admits `PBAC` on both platforms. Each decision log has a new A-2 entry.
- **The lane map writes one actor for each reader class A-26 chooses.**
  - A new rule, `only_when: [<item>, <option>]`, writes an artifact only when the item chose that
    option. `tools/generator/platform_lanes.py` removes the file otherwise.
  - A-24 sets the operator's method. A client or checker takes `declared_name` when A-24 chooses
    the name a caller gives, and `verified_credential` otherwise. `every_caller` takes
    `not_identified`.
  - A-24 now seeds `PBAC`, and A-26 seeds `PPNP` and `PBAC`. The template and both ledgers carry
    the new metadata lines. No answer changed.
  - `local_unsigned` gets `PBAC_OPERATOR`. `signed_federated` gets operator, client and checker.
- **The profile keeps standing.** `read_surface.readers` names actors by their word.
  `read_surface.identified_by` is gone.
  - The profile names an actor by word, never by reference. A normative artifact may not refer to
    a participatory one, and a domain ingress names its actors the same way.
- **CA-13 is now a refusal row.** The condition `reader_not_a_declared_actor` in
  `PPCN_GOVERNANCE_CLOSURE_AND_AUTHORITY` refuses a profile whose readers name a word that no
  actor declares.
  - It runs `over: candidates` and blames the proposed actors. At the closure stage, the actors
    are not admitted yet.
- **The inspector identifies a reader as an actor first, then checks standing**
  (`pgc-ri2-snapshot/crates/inspector/src/access.rs`: `actors`, `token_holder`, `named_actor`,
  `standing`).
  - The token identifies the actor declared with `operator_token`. `--as` and `?as=` name an actor
    declared with `declared_name`.
  - A read record's `principal` is the actor's identity, such as `platform::PBAC_OPERATOR`.
  - The page needs `--token` whenever an actor is declared with `operator_token`.
- **Planted cases.** Parity gains the CA-13 defect and its lookalike, a second declared actor
  (82 cases). `inspector_cases.py` expects the actor's identity as the principal.
- **Regenerated.** Genesis and every domain were regenerated. `crypto_wallet` CR 1 was rebased
  onto its first release, `1b10dea5…`.
- **Written up.** D46 is in `DESIGN.md`. `ROADMAP.md` settles P25 and parks P26. Both snapshot docs
  are updated, as is the runbook's parity count.

### Build & Test Status
- **PASSING.** `regression.sh --clean`, run after the D46 commits: **580 passed, 0 failed**.
  - Every regenerated file equals its committed bytes, and no new file appears.
  - 395 of 395 planted defects refused, 43 of 43 removed rules noticed, 0 unplanned escapes.
  - 36 of 36 conditions have a planted defect, and 33 of 36 have an admitted lookalike.
  - Parity 82 cases, 0 failed. Inspector cases pass.
- **Genesis: `local_unsigned.0:binding` `4dae1084f85e…`.** The workspace `CLAUDE.md` names it.
- **Live check on the sealed genesis:**
  - `inspect … platform::PBRO_ARTIFACTS_BY_KIND kind=platform_actor` without `--token` gives
    `refused: the reader unidentified has no standing`, exit 1.
  - With `--token state/platform/operator.token` it answers `platform::PBAC_OPERATOR`.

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

### Next Session Should Start With
Audit the 146 `pending` constitution rows, starting with IN-13: make `--show` a declared read
operation, or retire it.
