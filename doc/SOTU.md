# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-16 · slice 1 closed; slice 2 planned

### Where RI-2 stands

1. **The eight state workflows alone read and change records** (D104). `web_contacts`, in
   `pgc-ri2-conformance`, runs every operation through them, with no component.
2. **The commit is authoritative** (D105 to D111).
   - A commit checks the store's revision under its lock.
   - A request identity makes a retry safe: the retry returns the first outcome.
   - A release readies, migrates or retires each record type, and accepts only a successor release.
3. **The instance 7 review is answered** (`doc/REVIEW_INSTANCE_7.md`, D112 to D121).
   - Contacts stores both email fields lower case and trimmed, under one reservation.
   - Verify answers only yes or no.
   - Each run returns one public response, built from its egress, so no stored field leaks.
   - Run identities come from the store's commit sequence.
   - The build reprojects the signed CR and refuses a stale ledger.
4. **One web interface serves the whole system** (D122). `serve` takes every domain release. A
   person signs in by name and sees only the operations their name may call, as typed forms drawn
   from the declarations.
5. **CR_0 reads as one dossier.** It states every rule the sweeps closed, in plain English.
6. **`conform.sh` is the regression.** It runs the machines, the two readers, the platforms,
   `web_contacts` (build, planted defects, 20 state cases, the scenario), the web interface, the
   `TEST_CR_1` release test, a check that people's files match their regeneration, and the measures.
7. **Slice 2 is planned** in `doc/SLICE_2_PLAN.md`: `web_contacts` and `web_mail` first, under two
   authorities, then `web_wallet`, `web_shop` and `web_fun`. The slice 1 working plans are retired.
   Their decisions live in `design/DESIGN.md`.

### Build & Test Status

**PASSING at the last run.** `conform.sh` ran 29 checks before the web interface's commit, and every
check of behavior passed. The one failure listed the uncommitted files, which are now committed.

- Defect detection: every planted defect refused, beside one control.
- Mutation detection: 10 of 10, as predicted by the run-case model.
- Law coverage: 0 of 47, since no `web_contacts` defect names a coherence law.

### Open Issues

Slice 2's first sweep takes each of these:

- A workflow calls each state workflow at most once (rule S6, review F8).
- No later CR can remove an element, so `TEST_CR_2` cannot retire a record type through construction.
- `READ_RECORD_TYPE` has no runtime answer.
- The manifest does not bind the owner's acceptance to the package digest.

Later sweeps take these:

- A person has no read that shows their own contact. `web_contacts` `CR_1` adds it in sweep 2.
- No runtime mutant runs, so mutation detection stays a prediction.
- The storage generator code in `ledger_to_components.py` remains.

### Next Session Should Start With

Run `conform.sh --clean` twice. Then start sweep 1 of `doc/SLICE_2_PLAN.md`: give each step its own
identity in the plan, so a workflow can create several records in one transaction.
