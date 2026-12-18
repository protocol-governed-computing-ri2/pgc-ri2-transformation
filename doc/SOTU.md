# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-17 · slice 2 sweep 1: step identities, activation, retirement, approval; web_wallet's identity drafted

### Where RI-2 stands

1. **The eight state workflows alone read and change records** (D104). `web_contacts`, in
   `pgc-ri2-conformance`, runs every operation through them, with no component.
2. **The commit is authoritative** (D105 to D111).
   - A commit checks the store's revision under its lock.
   - A request identity makes a retry safe: the retry returns the first outcome.
   - A release readies, migrates or retires each record type, and accepts only a successor release.
3. **The instance 7 review is answered** (D112 to D121).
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

### Sweep 3, drafted early: web_wallet's identity

- **The owner set a wallet identity requirement** (`doc/WALLET_IDENTITY_REQUIREMENT.md`). web_contacts
  knows who a person is by the Contact_ID. web_wallet knows them only by a User_ID. The identity
  subdomain of web_wallet alone links the two, and receives the Contact_ID only as web_contacts'
  reference for web_wallet (decision 5).
- **Identity stays a subdomain for now.** RI-2 keeps every run inside its declared reads. Storage,
  inspection standing and traces are shared across the platform, so the platform ledger closes those
  three gaps for every domain alike. Identity becomes a domain when a second domain needs it, and then
  gives each domain its own User_ID.
- **Sweep 3 of `doc/SLICE_2_PLAN.md` follows the requirement.** KYC stays in web_contacts.
  web_contacts' `CR_2` publishes the enrollment and amends Q6.11 and Q6.14, so web_contacts keeps no
  wallet address.
- **web_wallet's draft `CR_0` sits in `pgc-ri2-conformance/web_wallet/`.** It checks with 0 problems.
  - Identity enrolls a person from web_contacts' `enroll` request, and deletes the enrollment from its
    `forget` request, which ends the link.
  - Wallet opens the first wallet when a user is enrolled, and the wallet operator opens more and
    lists them. A wallet workflow reads a User_ID only to check that it exists, and never reads the link.
  - Q9.8 to Q9.12 hold five choices for the owner, each with a proposed answer.
  - The original in `pgc-ri2-domains` stays frozen until that repository retires.
- **The domain template's O-6 names `request`, `reply`, `outcome` and `about` in its first
  sentence.** The projection had dropped them, so no request could start an operation. The schema
  and the three conformance ledgers are regenerated. web_contacts' and web_mail_client's derivation
  records moved only their template and ledger digests, and their approvals still hold.
- **`REVIEW_INSTANCE_7.md` retires.** D112 to D121 answer it, and `doc/SLICE_2_PLAN.md` carries its
  strategic proposals.

### Sweep 2, stage 3, step 1: the interactive request

- **A workflow step may `ask` another member's interactive service** (D123, design 2a §7.4). The
  step names the contract and the reply fields it uses in `gives`. Rule S1 now counts `ask` as a
  third kind of step. Rule S11 makes an ask step name `gives` and route `no_reply`. EX-7 lets a later
  step take a field the ask gives.
- **Construction compiles an ask step** with the contract's identity as text, since the caller's
  snapshot does not hold another member's contract.
- **The runtime asks through `Places.ask`.** `asker` admits only what a permit names, and `answer`
  runs the provider's service path under the provider's own constitution. No asker, no permit, no
  authorizing row, a stop or a late reply each end the step in `no_reply`. Nobody may wait on a
  queued contract.
- **The reply stays in the run that asked.** No public response, trail, request binding or
  evidence record keeps its fields. The test
  `an_interactive_request_answers_the_asking_run_and_leaves_no_trace` proves it.
- **web_contacts plants two new defects,** S1 and S11, and construction refuses each by its rule.
- **Both genesis snapshots reseal** on the new kind contracts. The conformance proposals, bindings,
  derivation records and `IDENTITIES.txt` follow. `conform.sh` passed 48 of 49 checks before
  commit; the last check lists these uncommitted files.

### Sweep 2, stage 3, step 2: the ask in the ledger, and web_mail_client's CR_1

- **The domain template asks for O-1 `asks`** (D124): the service an operation asks before it acts,
  the input each field it takes comes from, each reply field it uses `as` an input of the action,
  and where each reply outcome and `no reply` lead. `requests` and `asks` now sit in O-1's first
  sentence, so a projection keeps them. The ledger checker refuses an ask with no `no reply`, no
  way to go on, or an outcome the operation lacks.
- **The generator writes the ask step** between the check and an outside action, and fills the
  action's inputs from the reply. It joins an ask only to an outside action for now.
- **The first service build fixed four stage 1 gaps** (D124): a service contract is contractual; a
  constitution row names a request by its service word; ingress rule T1 and the workflow's path rule
  count `service` and `reply` paths; the runtime's plan check admits an ask step.
- **web_mail_client's draft `CR_1`** sits in `web_mail_client/dossier/change_requests/cr_1/`, with
  the notice's `INPUT_SETS.json`. web_contacts asks for a notice under its reference; web_mail_client
  asks web_contacts for the address, sends the notice, and replies with the outcome alone. It checks
  with 0 problems. In a copy, release 1 builds on release 0, its run cases pass, and a build from
  scratch gives the same executable snapshot.
- **The draft stays unprojected in the live dossier.** A domain with a `CR_1` builds only as a
  chain, so `conform.sh` needs a release 0 and release 1 section for web_mail_client before the owner
  approves it. Q9.8 of the draft records that the platform's mail door writes the address into
  `intents_and_receipts`.

### Sweep 2, stage 3, step 3: web_contacts' CR_1

- **web_contacts' draft `CR_1`** sits in `web_contacts/dossier/change_requests/cr_1/`, with its
  diagrams. Registration now waits for its notice: a new contact stands at awaiting notice, and
  web_contacts asks web_mail_client for the notice under its own reference. The reply completes the
  registration, fails it, or leaves it uncertain. The administrator retries a failed notice and
  confirms an uncertain one. `give address` answers web_mail_client's interactive request only
  while the notice waits. Verify answers yes only for a registered contact.
- **The draft checks with 0 problems.** In a copy, release 1 builds on release 0, its 43 run cases
  pass, and a build from scratch gives the same executable snapshot. `conform.sh` runs that chain.
- **web_mail_client's draft `CR_1` agrees with it.** Its ask reads `current email`, and it ends
  with no address on `refused, notice not pending`. Its chain still passes.
- **The work fixed five gaps** (D125):
  - a policy change removes the domain's behavior and binding in its policy proposal, and the
    behavior proposal lists them again, so the predecessor's behavior never meets the new policy;
  - a workflow's `requests.takes` is a list of `field` and `from`;
  - a read of one record may name `states` (S9);
  - the provider resolves a `reference` input, and a read gives each visible field flat;
  - the run-case checker counts a request's provider in the log as vocabulary.
- **The release test drops the real draft** from its copy before it writes `TEST_CR_1`.

### Build & Test Status

**PASSING, apart from uncommitted files.** `conform.sh` ran 62 checks after step 3: 61 passed,
and the last listed the uncommitted files.
- Defect detection: 13 of 13 planted defects refused, beside one control. The S1 and S11 plants
  refuse with their own rules' messages.
- Runtime tests: 51, including the interactive request end to end.
- Law coverage: 0 of 47.

### Open Issues

- The owner confirms CR_0's approval, or records it again with `package_to_ledger.py --approve`.
- No record type declares a retention rule, so retirement checks only records and dependencies.
- No runtime mutant runs, so mutation detection stays a prediction.
- The storage generator code in `ledger_to_components.py` remains.
- The design batch for sweep 1 waits for sweep 4: designs 3a, 3b and 4b, and `DESIGN.md`.
- web_wallet's `CR_0` waits for the owner's answers to Q9.8 to Q9.12 and for approval. Until then,
  the build refuses it. Its request listeners rest on stage 3's service request work.
- The platform ledger owes the three confidentiality gaps: a store kept apart by record type,
  standing per record type, and traces that keep an identifier's keyed digest.
- The platform's mail door writes each send's request, address included, into
  `intents_and_receipts` (web_mail_client `CR_1` Q9.8). It must keep a digest there before stage 5's
  privacy cases.
- web_contacts' `CR_1` Q9.6 to Q9.9 wait for the owner: forgetting a contact whose notice is not
  settled (an affects `from` names one stage), "my contact" (a query the caller's name binds), the
  pending wording at registration, and the address service's answers.
- `serve` and `run` hold no asker yet, so outside the runtime's tests an ask step ends in
  `no_reply`. The federation manifest's permits feed one in stage 4.

### Next Session Should Start With

This handoff suits a Sonnet session. The work is mechanical and stops before any design.

1. **Check what is committed.** Steps 1 and 2 touched five repositories: `pgc-ri2-platforms`,
   `pgc-ri2-construction`, `pgc-ri2-execution`, `pgc-ri2-conformance` and `pgc-ri2-transformation`.
   Run `git status --short` in each. If anything is uncommitted, ask the owner to commit it before you
   edit. Commits are the owner's, and their messages carry no co-author line.
2. **web_mail_client's release chain is in `conform.sh`.** In a copy, `CR_0` packages release 0,
   the draft `CR_1` projects onto it and checks clean, a stand-in approval lets it build, and release
   1 matches a build from scratch. web_contacts' draft `CR_1` has the same chain. The regression
   passed 61 of 62 checks, the last listing uncommitted files. When the owner approves `CR_1` in the live dossier, the plain
   "web_mail_client builds" check must give way to the chain.
3. **Run `bash pgc-ri2-conformance/conform.sh`.** Every check should pass except "every regenerated
   file equals its committed bytes", which lists uncommitted files. Then ask the owner to commit, and
   run `conform.sh --clean` twice.
4. **Update this SOTU, and stop.** The owner reviews both drafts: `web_mail_client`'s `CR_1` (Q9.6
   to Q9.8) and `web_contacts`' `CR_1` (Q9.6 to Q9.9). When the owner approves them, each live
   dossier projects its `CR_1`, and its plain build check gives way to its chain. Stage 4, the
   federation manifest that lets the two members call each other, is Opus work.

**Rules for this work.** Read the workspace `CLAUDE.md` first: plain active prose, diagnose and plan
before a multi-file change. Edit no tracked file while `conform.sh` runs. Leave the generators in
`tools/lanes/`, `catalogs/DOMAIN_LEDGER_TEMPLATE.md` and the kind contracts alone: any edit there
moves every derivation record and reseals the genesis. Leave `web_mail_client`'s live manifest at
`CR_0` until the owner approves `CR_1`: the plain build accepts only a dossier its `CR_0` projects.
web_wallet's `CR_0` waits for sweep 3 and the owner's answers.
