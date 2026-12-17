# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-17 · slice 2 sweep 1: step identities, activation, retirement, approval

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
7. **Slice 2 is planned** in `doc/SLICE_2_PLAN.md`: `web_contacts` and `web_mail_client` first, under two
   authorities, then `web_wallet`, `web_shop` and `web_fun`. The slice 1 working plans are retired.
   Their decisions live in `design/DESIGN.md`.

### Sweep 1 of `doc/SLICE_2_PLAN.md`

1. **Each step has its own identity (review F8).** A workflow step names `step`, a word, and each route
   and input names a step by it. Rule S6 now refuses a repeated identity and a route to no step. A
   workflow may call one state workflow several times: a create of several states makes one step
   each. A run that ends in a declining outcome keeps none of its record changes, so a later create
   that finds its value in use leaves nothing behind. The execution record names each step and its
   contract.
2. **Activation replaces the writes readiness made (decision 7).** `ready` only checks and reports,
   with the store's revision. `activate` checks the domain, the release before and the approved
   revision, validates the whole store, and commits once. An interrupted activation leaves the old
   release serving. `serve` changes no store, and refuses one that activation has not readied.
3. **`READ_RECORD_TYPE` answers** with the definition and revision the store holds (`ready --type`).
4. **A later CR removes an element** with the value `removed`. `TEST_CR_1` adds a phone field and a
   note; `TEST_CR_2` removes the note, and release 2 retires its record type, the last one of its
   kind. A note left in the store holds the retirement back.
5. **The owner approves each CR.** The manifest records the owner and the package digest that
   `check_cr.py` prints. The build refuses a missing approval, a wrong signer and a changed package.
   CR_0's approval was recorded at digest `00580435…` for the sweep to run; the owner confirms it.

### Sweep 2, stage 1: the service request

- **The runtime carries a queued request end to end.** A caller's commit writes the request into
  its trail. The relay carries it to the provider without the record it is about, and names the
  sender. The provider's `service` path acts on it once, and its commit writes the reply. The relay
  carries the reply back, and the caller's `reply` path settles the record. A `reference` is the
  provider's own keyed hash of the record. A changed request under one identity never reaches the
  provider. The test `a_service_request_crosses_once_and_its_reply_settles_the_record` proves it.
- **An update that moves only a record's state is a change.** The store tracks each record an
  update reaches, so the state moves, the envelope stamps and the events announce.
- **The platform admits the service contract, `DBSC`.** The kind contract states rules R1 to R3.
  Workflows gain `requests` and rule Q1. Ingresses gain `service` and `reply` paths. Constitution
  rows authorize on a request or a reply (T3). The federation manifest gains `requests`. Both
  platform ledgers admit DBSC in A-2.
- **The ledger asks for the service request.** The domain template gains C-7, the services a
  domain serves. O-6 lets a request or a reply start an operation, and O-1 names the requests an
  operation makes. The CR gains the `SV` block. The generators write the service contract, the
  workflow's requests, the service and reply paths, and their constitution rows. No domain uses
  them yet, so the new conditions have run on no artifact. Stage 3 uses them first.

### Sweep 2, stage 2: web_mail_client's inbox

- **`web_mail_client` moves to `pgc-ri2-conformance`,** inbox only (the owner's decision). Its draft `CR_0`
  merges the earlier `web_mail`'s CR_0 to CR_2: list, open, mark and send, with each event's meaning.
  The notices for the address book and the shop, and the old federation, stay behind. The draft
  checks clean, and a scratch build passes 34 of 34 run cases on the stand-in mail server.
- **The owner reviews and approves the draft.** Until then, `conform.sh`'s `web_mail_client` build refuses
  it for want of approval.

### Build & Test Status

**PASSING before commit.** `conform.sh` runs 46 checks, and 45 pass. "Every regenerated file equals
its committed bytes" lists this sweep's uncommitted files.
- Defect detection: 11 of 11 planted defects refused, beside one control. The two new S6 plants
  refuse with S6's own message.
- Runtime tests: 49, including several creates in one run and activation at the approved revision.
- Law coverage: 0 of 47.

### Open Issues

- The owner confirms CR_0's approval, or records it again with `package_to_ledger.py --approve`.
- No record type declares a retention rule, so retirement checks only records and dependencies.
- No runtime mutant runs, so mutation detection stays a prediction.
- The storage generator code in `ledger_to_components.py` remains.
- The design batch for sweep 1 waits for sweep 4: designs 3a, 3b and 4b, and `DESIGN.md`.

### Next Session Should Start With

Approve `web_mail_client`'s `CR_0`, then run `conform.sh --clean` twice. Then start stage 3 of sweep 2 in
`doc/SLICE_2_PLAN.md`: the interactive request, `web_mail_client`'s `CR_1` and `web_contacts`' `CR_1`.
