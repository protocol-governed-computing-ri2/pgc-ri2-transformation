# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-05 · `web_mail` complete in four CRs; `webmail` retired

### Changes Made
D57 and `web_mail`'s `CR_1` are committed. This session wrote and built `CR_2` and `CR_3`, retired
`webmail`, and moved its regression coverage to `web_mail`.

1. **`web_mail` holds all four workflows,** each a signed CR that holds only its change (D57):
   - `CR_0` lists the inbox, `CR_1` opens a message, `CR_2` marks it, and `CR_3` sends one.
   - The full package has 83 elements, and 34 run cases pass on `web_mail.3`.
   - Each change builds on the release before it, and equals its full ledger built from scratch.
   - Each mail server answer to a change is one of four words. So "The mark was not set." and "The
     message was not sent." cover no such message, a refused password and no connection.
   - `RU-2` and `RU-3`, the message id's form, are the owner's accepted defaults.
   - `CR_3` adds the terms `to`, `subject` and `text`, which RI-2's ledger law requires of every
     input.
2. **`webmail` is retired.** Its folder is gone from `pgc-ri2-domains`. Its coverage moves to
   `web_mail`: the web page test, the seven behavior defects (`verification/defects/`), a rebuild
   that reproduces the release identity, the reading views, the module and run case regeneration,
   and its run cases in the four measures. Decision logs and records keep the old name.
3. **`build.py --scratch <dir>`** keeps a change's from-scratch build. The behavior defects judge
   against that build's policy seal, which holds no domain behavior yet.
4. **`diff_to_ledger` replaces the ledger's `merges:` line** rather than adding a second, so a signed
   `CR_2` or later matches its projection byte for byte.
5. **`check_cr.py` projects into a temporary folder.** `carry/` keeps only the check report, so the
   committed ledger in `dossier/` is the one copy on disk.
6. **Documents:** runbook §7a is now `web_mail`, with the chain build, the offline page and the Gmail
   smoke test; §7c is gone; §8's release example uses Collatz. The READMEs, `ARCHITECTURE.md`,
   `RELEASE_PACKAGE.md`, `DESIGN.md`'s domain table, `ROADMAP.md` and
   `PROPOSED_STANDARD_REVISION.md` follow.

### Build & Test Status
- **`regression.sh --clean`: 242 passed, 1 failed,** in 18 minutes, after an aborted run had cleared
  the generated files. With no files to compare, it skipped the per-file checks and flagged 366
  regenerated files as new. Every regenerated file equals its committed bytes, or for `web_mail`
  the `CR_3` build's bytes. The next `--clean` run, after the commit, gives the full count.
- **The `web_mail` chain:** `CR_0` 9 cases, `CR_1` 16, `CR_2` 26, `CR_3` 34; each change equals its
  build from scratch. The last release verifies and passes 18 release cases.
- **Six signed CRs check clean:** `web_wallet` `CR_0`, `collatz_conjecture` `CR_0`, and `web_mail`
  `CR_0` to `CR_3`.

### Open Issues
- **`signed_federated` cannot serve clients or checkers.** They are declared with
  `verified_credential`, and this inspector verifies no credential.
- **`--show` prints any leaf.** It needs standing and leaves a record, but it is no declared read
  operation. Row IN-13 stays `pending`.
- **The standard's `v2` is drafted, not declared.** Rows for ID-16, SU-13, EX-19 to EX-21 and IB-16
  still carry `added_in_v2`.
- **A-24's question reads "How does the platform identify who reads it?"** Reword it at the next
  template revision.
- **`web_wallet` builds outside the regression** (PGSpec-RI1 D-46). `--clean` moves the live set
  aside; rebuild `web_wallet` with runbook §7b and `web_mail` with §7a.

### Architectural Concerns
- **Open decision 1 is due.** `ROADMAP.md` says the owner cuts the standard's `v2` once `web_mail` is
  finished. With `CR_3`, it holds every workflow the business intends.
- **Idea P26, a rule per read operation,** stable numbering (P24) and whether the ledger enters the
  snapshot (open decision 3) are unchanged.
- **A new idea, "functional atoms",** was discussed and not recorded: a workflow, with its intent,
  event, contracts, binding and transports, as a globally addressable unit sealed and changed alone,
  composed into domains. Its open point is who owns state: each atom alone, or the domain.

### Next Session Should Start With
A clean `regression.sh --clean` run after the commit. Then the owner's call on open decision 1,
cutting `v2`.
