# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-05 · D57 and `web_mail` `CR_1`: a later CR holds only its change

### Changes Made
The pipeline alignment and the `web_mail` rebuild are committed. This session settled the two open
decisions on later CRs as D57, built it into the tools, wrote and built `web_mail`'s `CR_1`, and
moved `web_mail` into the regression.

1. **D57, a later CR holds only what it changes.** The owner signs only the change. An element with
   a new id adds it. One with an earlier id replaces that element's whole value and keeps its
   `since`. An element the CR leaves out stays as it was. Retiring an element takes an explicit
   mark, which the format adds when a change first needs one. `ROADMAP.md` drops the two open
   decisions it settles.
2. **The CR tools compose.** `package_to_ledger.compose()` merges `CR_0` to `CR_<n>` by id, and
   writes each later CR's lines as `CR_1:Q4.2`. `cr_to_package.py`, `draw_diagrams.py` and
   `check_cr.py` read the composed package. `check_cr.py` traces a later CR to its own lines,
   reports what it adds and replaces, and checks an earlier CR against the decision log as it stood
   at that CR. Every `CR_0` projects to the same bytes as before.
3. **The projection writes the diff.** For `CR_<n>`, `package_to_ledger.py` first checks the
   committed `CR_<n-1>` ledger against what the CRs before compose to. It then writes
   `CR_<n>_DIFF_<DOMAIN>.md`, and refuses unless `diff_to_ledger` turns it into the projected full
   ledger byte for byte. The decision log keeps `CR_0`'s entries and adds `cr: <n>` entries for each
   changed question. `--baseline` names the predecessor release's head the first time.
4. **Every change equals a build from scratch.** `build.py` builds a change's full ledger again in a
   temporary store, and compares the two executable snapshots. They may differ only in the chain:
   each root's `name` and `provenance`, and each runtime binding's `check.record`, which names a
   check run on its own chain. The indexes must match once those digests are paired. A planted leaf
   change is refused by name. For a signed CR, the build also refuses a diff that applies to
   anything but the projected ledger. crypto_wallet's `CR_1` passes the same comparison.
   `diff_to_ledger` now replaces the ledger's `merges:` line rather than adding a second, so a
   signed `CR_2` can match its projection.
5. **`web_mail` `CR_1`, open a message.** `cr_1/CR_1_REQUEST_WEB_MAIL.md` holds 13 elements: `WF-2`,
   `RU-2`, `OS-2`, `BD-2`, `EV-2`, `TM-14` and `RN-10` to `RN-16`, and it replaces `DN-2`, `TM-10` and
   `RQ-1`. It rehosts `webmail`'s open, with D-80's two differences: the service checks the message
   id's form itself, and only the exact name `mailbox owner` may open. That form rule, `RU-2`, is the
   analyst's proposal by analogy with the page, labelled `accepted default`. The developer-written
   file is `implementation/open_message/INPUT_SETS.json`.
6. **`web_mail` joins the regression.** It builds `CR_0`'s release from a copy, then `CR_1` on it,
   checks both CRs, and regenerates every `web_mail` file unchanged under `--clean`. Runbook §7c and
   §9a, `CR_FORMAT.md`, `CR_TEMPLATE.md`, `DOSSIER_PROCESS.md` §6a and both READMEs follow.

### Build & Test Status
- **`regression.sh --clean`: 626 passed, 0 failed,** on genesis `ab80f098…`, bindings `3cba3bc2…`.
  It adds 12 `web_mail` checks and 24 regenerated `web_mail` files to the 590 before. The
  regression's `field` and record lists now leave out a change's from-scratch lines.
- **`web_mail` `CR_1`:** 50 composed elements, package `9e3a5f7b…`, 0 problems, 2 notices (EV-1 and
  EV-2 have no listener). The diff changes P-2, P-3, B-5, B-6, O-1, O-2, O-4, O-5, C-5, C-6, M-1
  and T-1. 16 of 16 run cases pass, and the from-scratch build matches.
- **A scratch release chain,** built outside the regression: `CR_0` release `a8a11fa2…` (head
  `dce1c839…`, the live `web_mail.0`), and `CR_1` release `a166f410…` (head `4161c2b2…`), which
  verifies and passes 18 release cases.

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
  aside; rebuild `web_wallet` with runbook §7b and `web_mail` with §7c.

### Architectural Concerns
- **The owner has yet to confirm `RU-2`,** the message id's form, labelled `accepted default`.
- **Idea P26, a rule per read operation,** stable numbering (P24) and whether the ledger enters the
  snapshot (open decision 3) are unchanged.
- **A new idea, "functional atoms",** was discussed and not recorded: a workflow, with its intent,
  event, contracts, binding and transports, as a globally addressable unit sealed and changed alone,
  composed into domains. Its open point is who owns state: each atom alone, or the domain.

### Next Session Should Start With
`web_mail`'s `CR_2`, mark a message, as a CR that holds only its change. Then `CR_3`, send a message,
after which `web_mail` replaces `webmail` in the regression and `webmail` retires.
