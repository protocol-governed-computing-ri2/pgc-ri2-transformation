# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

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
