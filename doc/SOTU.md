# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-18 · design 2c's roles, the CR template by role, and the acceptor rule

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
- **The owner approved `CR_0`,** and `conform.sh` builds it as release 0.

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

### Sweep 2, stage 3: the interactive request

- **A workflow step may `ask` another member's interactive service** (D123, design 2a §7.4). Rules
  S1, S11 and EX-7 cover it. Construction compiles an ask step with the contract's identity as text.
  The runtime asks through `Places.ask`, and the reply stays in the run that asked.
- **The domain template asks for O-1 `asks`** (D124). The generator writes the ask step between the
  check and an outside action, and the first service build fixed four stage 1 gaps.
- **Both `CR_1`s were approved in stage 3.** web_contacts waits for its notice before a contact
  registers, and web_mail_client asks web_contacts for the address, sends the notice and replies
  with the outcome alone. Q9 is settled for web_contacts, and web_mail_client keeps Q9.7 and Q9.8 open.
- **`conform.sh` builds each domain as a release chain** (release 0 from a `CR_0` copy, release 1
  from the live dossier), prints one line per section, and repaired five gaps (D125).

### Sweep 2, stage 4: the federation manifest

- **The manifest permits each request and feeds the asker** (D126). The federation ledger asks F-4
  `requests`: caller, provider and service. The kind contract `PPKC_FEDERATION_MANIFEST` renames the
  member field `binding` to `seal`, and gains F7 and F8. Construction checks both ends of each
  request in `check.rs`.
- **The runtime builds the asker from the manifest.** `federated(...)` in `listener.rs` refuses a
  caller release the manifest does not pin and opens each provider by its seal. `run`, `deliver` and
  `serve` take `--federation <manifest snapshot>`. `run_federation_scenario.py` drives a federation
  until nothing new arrives.
- **The federation `conformance` joins `pgc-ri2-conformance`.** Its dossier holds the manifest, the
  ledger and the decisions, with a scenario and 8 planted defects. web_contacts may ask
  `web_mail_client::DBSC_NOTICE` (queued), and web_mail_client may ask `web_contacts::DBSC_ADDRESS`
  (interactive). Both `CR_1`s gained a Q2 section, and the owner approved them again.
- **`conform.sh` gained the section "the conformance federation".** It seals the manifest under 2
  authorities (SF-14), plants the federation defects, checks that `run` refuses an unpinned release,
  and runs `federation_probe`. After stage 4, `conform.sh` passed 62 of 62, and the owner committed.

### Sweep 2, stage 5: the recovery and privacy cases

- **D127: each case runs on one platform with a store of its own.** `run_federation_cases.py` gives
  each case an empty store, the members' secrets and a stand-in mail server. Each case states its
  expected outcomes, deliveries, stages and send count before it runs.
- **Four platform changes came with D127.**
  - The caller takes a relayed reply only from the contract's provider, and only when the reply
    answers the latest request the trail made about the record. A forged reply settles as `not_taken`
    and runs nothing.
  - `PGC_STOP_AT=<point>@<operation>` stops a process before a side effect, after it, or after the
    commit, as a crash would. Only the cases set it.
  - The stand-in mail server can take a message and lose its acknowledgement, so a send is uncertain.
  - `serve` refuses a person who signs in, or holds a cookie, with a domain's name (web_contacts,
    web_mail_client).
- **The case runner reads steps.** The steps are `run`, `settle`, `deliver`, `again`, `stop`,
  `activate` and `check`. A case that names `open` and its reason reports what the runner observed
  and counts no failure. The docstring of `run_federation_cases.py` holds the full list.
- **`CASES_CONFORMANCE.json` holds 12 cases.** In a scratch run against the sealed store, 11 hold and
  1 stays open.
  - Holding: SF-01, SF-02, SF-03 (stop before the send), SF-04, SF-05, SF-10, SF-12 with SF-18's "no
    after failure", SF-15, two SF-16 cases, and SF-18 (no while waiting, yes after success).
  - Open: SF-03's second half. The receiver stops after it sends and before it replies, and on
    restart it sends again (the mail door began 2 sends). The mail door is a platform component that
    writes its own intent and receipt, so the run has no receipt to replay.
- **SF-11 holds in conform.sh's federation probe.** `serve` refuses a sign-in or a cookie that names
  a domain, and the mailbox owner still sees the inbox.
- **A runtime unit test covers the reply rule.** `only_the_provider_s_reply_to_the_latest_request_is_taken`
  covers the stale, wrong-peer and forged reply (SF-16, SF-18). The runtime now has 52 unit tests.
- **`conform.sh` gains one check:** "the pair's recovery and privacy cases hold, and each open case
  says why (SF-01 to SF-18)". The federation section has 6 checks, and the suite has 63.

### conform.sh runs in streams

- **The domains build at once.** After the platforms, web_contacts and web_mail_client build in two
  streams. Then the conformance federation, the web interface and the release test run in three.
  Each stream keeps its own counts, log and check outputs, and the script prints each stream's lines
  whole, in a fixed order. `--serial` runs the streams one after another.
- **Seals share the store safely.** Construction binds each name through `names::bind`, which takes
  the store's lock, reads the index again and writes it whole. A test binds 16 names at once.
  `build.py` builds the platform under the store's platform lock, since each domain build builds its
  platform first.

### The cleanup (D128)

- **The legacy repositories retire.** Every live system lives in `pgc-ri2-conformance`. The
  workspace docs, `CLAUDE.md`'s repository table and the repositories' READMEs and architectures
  stop naming `pgc-ri2-domains` and `pgc-ri2-federations` as live. Both remotes hold every commit.
  The owner deletes the two local folders and archives the GitHub repositories.
- **`template_to_schema.py` reads the conformance domains.** `catalogs/CR_SCHEMA.md` is regenerated,
  and both `CR_1` approvals still hold (packages `d76ebca8…` and `88b11705…`).
- **`ledger_to_components.py` drops its storage code** (891 lines to 181). It writes a component only
  for an operation that reaches an outside system. web_mail_client's five crates regenerate byte for
  byte, and web_contacts gets none.

### Design 2c and the change request by role (D129)

- **Design 2c defines the system's roles** (`design/2c_design_system_actors_framework.md`). Each
  role is of one kind:
  - governance roles accept artifacts: the domain owner, the platform architect and the federation
    steward;
  - delivery roles answer a change request: the forward-deployed business, software and delivery
    platform architects, the change request worker and the privacy officer;
  - runtime roles call operations, and become `DBAC_` actors: the end user, the software
    administrator, the platform operator and calling systems.

  A role is a responsibility, not a headcount, so one person may hold many roles on a small system.
  Each platform serves one QoS class: the system architect guides which platforms exist, and each
  platform's architect signs off its genesis snapshot. The platform architect and the
  forward-deployed architects answer to the system architect.
- **`catalogs/CR_TEMPLATE.md` groups its questions by role**, in five parts, and keeps every question
  number. A role table at the top names who leads each part. The domain owner opens with Q1 and Q2,
  closes with Q9 and confirms the whole request. A later change answers Q2 when it moves the
  domain's authority, its dependencies or its federations. The owner's drafts stay as
  `design/draft_2c_…` and `catalogs/draft_CR_TEMPLATE.md`.
- **Every artifact names a role from 2c.** The forward-deployed business architect,
  `forward_deployed_business_architect`, proposes every generated domain artifact in place of the
  domain designer, and platform ledger A-25 names it. The generators write the owner as
  `<domain>_domain_owner` whatever words B-1 uses, so no signed CR changed. Both CR_1 diffs were
  rebased onto the resealed genesis, and both approvals hold.

- **Construction checks each domain artifact's acceptor** (D130). CA-13's condition, renamed
  `principal_without_standing`, admits a domain artifact only when `accepted_by` names
  `<domain>_domain_owner`. The condition language gains `identity_namespace` in both readers, and
  web_contacts plants a build defect for the rule, and construction refuses it. Both `CR_1` diffs
  were rebased onto the resealed genesis, and both approvals hold.
- **Signed CRs stay as they are.** The template update kept every question title and table header,
  so both signed CRs still check with 0 problems. Editing one would change its package digest and
  void its approval. Each domain's next CR starts from the new template. web_wallet's draft `CR_0`
  has no approval yet, so sweep 3 moves it to the new template before the owner answers it.

### Build & Test Status

PASSING: `conform.sh --clean` on D130 passed 62 of 63 checks in 104s. The last check failed only
because the regenerated files were not yet committed. The owner committed and pushed them, and every
repository's status is now clean, so that check passes too. Both readers agree on 62 condition
cases.
- The pair's cases: 12 cases, 0 failed, 1 open (SF-03's second half).
- Defect detection: 34 of 34 planted defects refused, beside 1 control that builds. Mutation detection: 16 of 16 removed rules
  noticed.
- Unit tests: runtime 52, snapshot format 9 (one binds 16 names at once), construction 2.

### Open Issues

- The owner confirms CR_0's approval, or records it again with `package_to_ledger.py --approve`.
- No record type declares a retention rule, so retirement checks only records and dependencies.
- No runtime mutant runs, so mutation detection stays a prediction.
- The design batch for sweep 1 waits for sweep 4: designs 3a, 3b and 4b, and `DESIGN.md`.
- web_wallet's `CR_0` waits for the owner's answers to Q9.8 to Q9.12 and for approval. Until then,
  the build refuses it. Its request listeners rest on stage 3's service request work.
- The platform ledger owes the three confidentiality gaps: a store kept apart by record type,
  standing per record type, and traces that keep an identifier's keyed digest.
- Open pair cases after stage 5:
  - SF-03's second half: the mail door sends again after a stop between its send and its reply.
  - SF-19: restore an execution record for a run that stopped after its commit. The runtime does
    not restore it yet. SF-02 covers the commit-then-stop half: one outstanding request and no
    repeated effect.
  - SF-06: the platform's mail door writes each send's request, address included, into
    `intents_and_receipts` (web_mail_client `CR_1` Q9.8). It must keep a digest there.
  - SF-07 and SF-17: forget must reach every member. This needs a CR decision, since web_contacts
    `CR_1` Q9.5 left it out of scope.
  - SF-08 and SF-09: a successor web_mail_client release and manifest.
  - SF-13 and the HTTP half of SF-18: stage 6, the HTTP link.
  - SF-18's "a permission the current manifest revoked": this needs a second manifest version.
- web_mail_client's `CR_1` Q9.7 waits for the owner: the notice's subject and text.
- Design 2c's roles are formalized in the design, the CR template, the proposer (SM-13) and the
  acceptor (CA-13, D130). Two gaps stay open:
  - the `AC_` role codes live only in design 2c. No kind contract or artifact carries them, and a
    platform-wide role catalog would need a new kind code in the platform policy lane;
  - nothing checks that each `DBAC_` actor a CR's Q3 names traces back to a 2c runtime role.
- Sweeps 3 and 4 rehost web_shop and web_wallet's originals from the archived `pgc-ri2-domains`
  on GitHub.
- `pgc-ri2-execution/ARCHITECTURE.md` §7 still walks through collatz_conjecture in
  `pgc-ri2-domains`. It needs a walkthrough on a conformance domain.
- The ledger example in `pgc-ri2-transformation/ARCHITECTURE.md` names `--laws` paths under
  `pgc-ri2-platforms/registry/` that no longer exist.
- `.github/process/ri2_sloc.py` stops with `ZeroDivisionError` on its last line: it counts `.md`
  files in each `registry/`, and the registries now hold `.yaml`.
- `catalogs/CR_SCHEMA.md` has no worked example for a computation's `ends` and `value`.

### Next Session Should Start With

1. **Close the pair.** Claude walks the owner through each open item with a recommendation, and
   the owner decides:
   - the mail door's replay after a send (SF-03 and SF-19)
   - forget reaching every member, a CR amendment (SF-07 and SF-17)
   - the successor web_mail_client release (SF-08 and SF-09)
   - stage 6, the HTTP link
2. **Take web_mail_client to completion.** The owner reviews its `CR_1` Q9.7 on the way.
3. **Then sweep 3, web_wallet.** Claude moves its draft `CR_0` to the new template, and the owner
   answers Q9.8 to Q9.12.

**Rules for this work.** The owner runs `conform.sh` and other full test runs in the workspace and
pastes back the result. Claude makes the changes and gives the commands. Sonnet subagents do
mechanical work: regeneration, `conform.sh` wiring and the SOTU. Opus keeps CR design, kind contract
rules and refusal diagnosis. Read the workspace `CLAUDE.md` first. Edit no tracked file while
`conform.sh` runs. An edit to a generator in `tools/lanes/`, to `DOMAIN_LEDGER_TEMPLATE.md` or to
`DOMAIN_LEDGER_LAWS.md` moves every derivation record. Commits are the owner's, with no co-author
line. web_wallet's `CR_0` waits for sweep 3 and the owner's answers.
