# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-16 · one web interface for the whole system, and CR_0 made whole

### Changes Made

1. **CR_0 reads as one dossier.** It states the rules the sweeps closed: Web wallet takes only Yes
   or No, verify answers only yes or no, and a retry repeats the first outcome with no personal
   field. Slice 2's registration waits at a pending stage until the notice goes out. The owner's
   requirements, Q2.1 to Q2.12, are rewritten for clarity with the owner's leave, and the worker's
   lines use plain, active English. Example Q10.29 and case RN-27 cover a blank verify address.
2. **Staff and members neither register nor change an email.** The web interface showed that
   CR_0's rules let them, against Q3.2 and Q3.3. Both rules now admit people only.
3. **One web interface serves the whole system** (D122).
   - `serve` takes every domain release, readies each store, and routes each request to the domain
     that owns it.
   - A person signs in by name. Their page offers only the operations their name may call.
   - Each form has typed controls: Web wallet is a Yes/No choice set to No, and required entries
     are marked.
   - Each result shows the CR's message and the public response.
   - The administrator reads the contacts database, read-only.
   - The server holds no code for any one domain, and the hand-built mail page is gone.
4. **conform.sh drives the pages** as people do, in eight observations.

### Build & Test Status

**PASSING after commit.** `conform.sh` runs 29 checks. Every check of behavior passes, including
the web interface. "Every regenerated file equals its committed bytes" lists this work's
uncommitted files.

### Open Issues

The hardening entry's open issues stand: F8, `TEST_CR_2`, `READ_RECORD_TYPE`, the owner's digest,
runtime mutants, the storage generator, and law coverage.

### Next Session Should Start With

Run `conform.sh --clean` twice. Then plan slice 2: web_mail joins the same server, and
registration waits at a pending stage until the notice goes out.

## SOTU Handoff — 2026-12-16 · slice 1 hardening: the instance 7 review's findings fixed

### Changes Made

The expert review (`doc/REVIEW_INSTANCE_7.md`) found seventeen defects, F1 to F17.
`doc/SLICE_1_HARDENING_PLAN.md` answers them with decisions H1 to H15, recorded in design 3b and
1b and as D112 to D121.

1. **Contacts is safe to call.**
   - Ingress refuses a yes or no entry that holds anything else (F2).
   - Both email fields are stored lower case and trimmed (F15).
   - One reservation covers both email fields (F3).
   - Verify answers only `registered: true` or `false`, and refuses nothing for an empty address (F1).
   - Each run returns one public response, built from its egress, so no stored field leaks (F4).
   - A create or a selection tests its guard against the caller, and construction refuses a record
     test there (rule S10, F9).
   - Reads and updates give their real revisions (F12).
2. **The commit is authoritative.**
   - An attempt opens its store once, so two requests under one identity commit at most once (F5).
   - A run that does not commit shows nothing it staged.
   - Views are written under the store's lock, and a failed view is written again by the next run.
     The evidence folder is checked before a run starts (F6).
   - Run and event identities come from the store's commit sequence, not the clock (F10).
   - Readiness accepts only a successor release, and refuses a migration that drops a field (F7).
   - A retry returns the committed response's plain values (F16).
3. **The model is better proven.**
   - The build reprojects the signed CR and refuses a stale ledger (F11).
   - The measures count only explicit law references, report controls apart, and call mutation
     detection predicted (F13).
   - The checker and construction share YAML fixtures and condition cases, and agree on the integer
     range and the key alphabet (F14).
   - Planted defects for S1, S7 and S10 join the others.
   - The host's store door and `check-store` are gone.
   - The runbook names `conform.sh` (F17).
   - `IDENTITIES.txt` records every sealed identity, so a second clean run must seal the same ones.
4. **State cases SW-14 to SW-22** reproduce F1, F2, F3, F15, F5, F12, F16, F6 and F10. All pass.

### Build & Test Status

**PASSING after commit.** `conform.sh` runs 28 checks. Every check of behavior passes. "Every
regenerated file equals its committed bytes" lists this sweep's uncommitted files.
- Defect detection: every planted defect refused, beside one control.
- Mutation detection: 10 of 10, as predicted by the run-case model.
- Law coverage is 0 of 47. No web_contacts defect names a coherence law yet, and the old count
  was wrong.

### Open Issues

- **F8 is not fixed.** A workflow still calls each state workflow at most once (S6). Several creates
  in one transaction need a per-step identity in the plan (H12).
- **`TEST_CR_2` is not built.** Retiring a record type through construction needs a later CR that
  removes an element.
- `READ_RECORD_TYPE` has no runtime answer yet.
- The manifest does not yet bind the owner's acceptance to the package digest.
- No runtime mutant runs: mutation detection stays a prediction.
- The storage generator code in `ledger_to_components.py` remains.
- No web_contacts defect names a coherence law, so law coverage reads 0.

### Next Session Should Start With

Run `conform.sh --clean` twice. Then plan slice 2. It starts with web_contacts and web_mail under
two authorities: registration waits in a pending stage until the notice is sent. Fold H12 and
`TEST_CR_2` into slice 2's first sweep.

## SOTU Handoff — 2026-12-16 · slice 1 closes: releases migrate records, and conform.sh is the regression

### Changes Made

1. **A release brings the store's record types in line with its snapshot** (D108). `ready` calls
   `CREATE_RECORD_TYPE`, `UPDATE_RECORD_TYPE` with the platform's migration, or
   `DELETE_RECORD_TYPE`. A new optional field takes its empty value in every record, and each
   migrated record gains one revision. A required new field or a changed type is refused, and so is
   retiring a type that still holds records.
2. **`TEST_CR_1`** sits in `pgc-ri2-conformance/web_contacts/verification/release_tests/cr_1/`. It
   adds an optional phone field. The release test builds it as release 1 of a scratch copy, fills
   the store on release 0, and migrates it.
3. **`conform.sh` is RI-2's regression** (D111). It builds the machines, both genesis seals and
   `web_contacts`. It runs the CR checks, the build defects, the state cases, the scenario and the
   release test, then reports the four measures. `.github/process/regression.sh` is retired, and every
   canonical document points at `conform.sh`.
4. **The design batch.** Design 3b gains the step syntax, the platform's migration, the
   whole-store revision check and readiness at a release. Design 3a says that a read announces an
   event. Design 1b gains *view* and *migration*. `DESIGN.md` records D105 to D111. The roadmap
   closes slice 1, and the CR schema is redrawn. CLAUDE.md lists `pgc-ri2-conformance`.

### Build & Test Status

**PASSING.** `conform.sh --clean` rebuilt the workspace from what people write and passed 23 of 24
checks. The 24th, "every regenerated file equals its committed bytes", found one change: the
execute bit on `conform.sh` itself. Every generated file came back byte for byte. With the file mode
committed, every check passes. The scenario's records are in `data/web_contacts/`. Measures: defect detection 7 of 7, mutation detection 10 of 10, and 0 unplanned escapes.
Law coverage is 4 of 47, because the old domains that planted most law defects are frozen.

### Open Issues

- `TEST_CR_2` is not built. web_contacts has one record type, and a later CR cannot yet remove an
  element, so retirement is proved by the runtime test `a_release_creates_updates_and_retires_record_types`.
- Law coverage needs the conformance federation's members (slice 2).
- The host still holds the dead store door (`Door`, `run_store`, `check-store`), and
  `ledger_to_components.py` still holds its old storage code.
- The registration email is stored as entered. The view lowers its case.
- The RUNBOOK still names `regression.sh` until the instance release brings it current.

### Next Session Should Start With

An outside expert reviews instance 7 as it stands: the code, the workflows and the design. Plan
slice 2, the conformance federation, once the review's findings are triaged.

## SOTU Handoff — 2026-12-16 · slice 1 sweeps 1 and 2: web_contacts runs on the state workflows

### Changes Made

1. **Sweep 1 sealed `web_contacts` on the eight state workflows.** The `PBSW` kind and its eight
   artifacts sit in the shared platform registry, so every platform's genesis lists them. The
   `store_records` component, contract and binding are gone. Construction checks each state step
   (S1 to S8). The generators write one state step for each change, and a check step when rules exist.
2. **The runtime runs state steps.** `CREATE_RECORD`, `READ_RECORD`, `UPDATE_RECORD` and
   `DELETE_RECORD` run natively against the record store. A guard refuses with the authorization's
   message, and the run record lists each state call as a step. A domain with no component binds
   nothing, and its behavior seal runs.
3. **A commit takes the store's lock and checks the store's revision** (decision 8). A run that loses
   runs again, up to three attempts, and then ends `unavailable`. The check covers the whole store.
   Uniqueness at commit compares text as the state workflows do: ignoring case and outer spaces.
4. **Request identity.** `run --request <id>` binds the identity to the caller, operation and input
   at commit. A retry returns the committed outcome and changes nothing. Other input under the same
   identity is refused by `<ingress>#request_identity`.
5. **Readiness.** The new `ready` command calls `CREATE_RECORD_TYPE` for each sealed record type in an
   empty store. A run refuses a store that readiness has not established, or one that holds a type
   as another release declared it. The run cases, the scenario and the SW cases run readiness first.
6. **The contacts view.** An object type may declare `key` (C-1, kind contract rule S9). After each
   commit, the runtime writes one view per subdomain that owns a keyed type:
   `data/web_contacts/contacts.json`, keyed by registration email in lower case.
7. **No component reaches a record.** The host no longer provides `pgc.record` or `pgc.store_records`.
8. **Verification.** `SCENARIO_WEB_CONTACTS.json` registers all six cast members and runs every
   operation. `STATE_CASES_WEB_CONTACTS.json` holds SW-01 to SW-11, run by the new
   `run-state-cases`. A race runs a second request just before the first commits.
9. **A read shows only what its O-1 answer makes visible.** O-1 gains `visible`, the fields a read or
   a query shows, and `at_most`, the most records a query shows, in the order they were created.
   Each read step carries both, and construction refuses a read that names no visible fields (S9).
   A view and a list show names, email addresses, the wallet choice and the stage. They never show
   the KYC grounds or the wallet address. A list shows at most 100 contacts. Verify shows no field,
   so it answers only whether the person is registered.

### Build & Test Status

**PASSING.**
- `build.py domain pgc-ri2-conformance/web_contacts` finishes: 26 of 26 run cases pass, and the
  derivation record matches.
- The build defects pass, 7 of 7: the clean copy, plus S2, S3, S4, S5, S8 and S9.
- The scenario reaches 6 of 6 operations and 8 of 14 outcomes.
- `run-state-cases` passes 11 of 11. SW-11 lists 101 contacts and sees 100. SW-07 and SW-08 are proved elsewhere, by a runtime test and by
  build defect S2.
- The execution tests pass: 4, 12 and 45. Both genesis proposals check clean, with 0 refused.

### Open Issues

- The host still holds the dead store door: `Door`, `run_store`, `check-store` and the checks'
  `store_sets`. The same holds for the storage generator code in `ledger_to_components.py`.
- Construction's YAML reader does not unescape `\"`.
- `CR_SCHEMA.md` lacks `clarified`, `guard`, `copies`, `adds` and `key`. It joins the design batch.
- The registration email is stored as entered. Only the view lowers its case.

### Next Session Should Start With

Begin sweep 3 with `TEST_CR_1`.

## SOTU Handoff — 2026-12-16 · slice 1 opens: web_contacts CR_0 projects to its ledger

### Changes Made

1. **The experts' review is in.** Design 1a and 1b take their patches, with the worker's amendments.
2. **The roadmap starts again at slice 1.** `doc/ROADMAP.md` has three slices: the state workflows
   proven by `web_contacts`, the conformance federation, and runtime scaling. `doc/SLICE_1_PLAN.md`
   replaces `SLICE_4_PLAN.md` and holds the slice in three sweeps: declare, run, and change and close.
3. **`web_contacts` `CR_0` is written.** It lives in
   `pgc-ri2-conformance/web_contacts/dossier/change_requests/cr_0/`. The CR keeps the owner's
   requirements word for word as lines Q2.1 to Q2.12. The worker, as the owner's proxy, answered
   every clarification. Each `Clarify` table keeps the question and the lines that answer it. The
   domain has one record type, the contact, with every field defined up front, including the KYC
   grounds and the wallet address that slice 2 sets. The registration email is the contact's key:
   unique and never changing. It has six workflows: register, view, list, change email, forget
   (which deletes the contact and frees its addresses), and verify, which every other member calls
   before it serves a caller. So web_contacts is the single source of people for the federation.
4. **The pipeline produced the ledger, decision log, case requests, manifest and diagrams.**
   `CR_0_FULL_DOMAIN_LEDGER_WEB_CONTACTS.md` answers 28 of 28 questions, and `check_ledger.py`
   reports no finding.
5. **The domain ledger template gained four fields,** each driven by this CR: P-2 `clarified`, the
   Q&A behind the statement; B-5 `guard`, the condition over the caller and the record that a state
   workflow checks; `copies` in an O-1 `affects`, such as the registration email copied from the
   current email; and B-6 `adds`, the words a success message gains when a condition holds, such as
   S5's "We will send another email after a wallet is set up." `check_cr.py` reads `adds`.
6. **`web_contacts` keeps one CR.** The slice plan now proves the record type workflows with two test
   change requests on a copy that the suite keeps.
7. **The cast.** `pgc-ri2-conformance/cast/CAST.json` holds the six people every case and scenario
   draws on: Bachi Peachy, Bhash Ganti (the contacts administrator), Bachi, Gomer Adams, Isha Adams
   and Liam Adams. `CR_0`'s 26 run cases use them.
8. **The contacts view.** After each commit, the runtime will write
   `data/web_contacts/contacts.json`, keyed by registration email, for people to read (sweep 2).
9. **The name "change request" stays.** The standard's realization map drives a change request
   through governed transformation, so the CR is the input and transformation is the process.

### Build & Test Status

**PARTIAL.** `number_lines.py --check` passes, with 147 lines. `check_ledger.py` passes, with 0
findings. `check_cr.py` reports 1 problem and 6 notices. The problem: RN-11, a person viewing
another's contact, ends in `refused`, but the old run-case checker knows no guard, so it sees every
rule pass. Nothing else ran.

### Open Issues

- **RN-11 waits on the guard.** Sweep 1 teaches the run-case checker and construction the B-5
  `guard`, and `check_cr.py` then passes. The owner signs `CR_0` after that.
- **The verify read names its caller `member domain`.** Slice 2's federation names each member,
  and the rule then lists them.
- **`CR_SCHEMA.md` is stale** against the template's four new fields. Regenerate it with
  `template_to_schema.py` in the design batch.
- **The lane generators still speak the old model:** account ownership, storage components and
  bindings. Sweep 1 rewrites them for state workflow steps.

### Architectural Concerns

- **Wallet address (Q6.11).** web_wallet knows a person only by a pseudonymous address, as on
  Ethereum. Only web_contacts links a contact to its address, and web_wallet never reads
  web_contacts. Slice 2 decides how the address is made, using a key and never personal details,
  and which event carries it to web_wallet.
- **Lifecycles grow with later CRs.** Construction refuses a stage that no workflow reaches, so the
  KYC stages arrive with slice 2's KYC workflows, while their fields already exist.
- **Open design questions:** the syntax of a state workflow call (design 3b §15), where a system
  declares its subsystems (design 2b §8), and retrying after an outside effect (design 3b §15).

### Next Session Should Start With

Begin sweep 1 of `doc/SLICE_1_PLAN.md`: add the B-5 `guard` to the run-case checker, so that
`check_cr.py` passes on `web_contacts` `CR_0`. Then write the `PBSW` kind and the eight state
workflow artifacts in `pgc-ri2-platforms`.
