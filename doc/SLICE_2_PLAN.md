# Slice 2 — the web federation

## Mid-course correction · dev/8

This sequence supersedes the original sweeps and checkpoints below.

1. **Done.** Every binding clause carries a permanent name, such as
   `rule.positive_start`. Row order is the evaluation order. Names replace the
   numbered package ids. The templates and guidelines sit in `catalogs/`.
2. **Done.** `conform.sh` covers standalone `web_contacts` at `CR_0`. The tools
   build the package from the contracts and the translation, and keep no
   legacy format. `tools/tests/contract_cases.py` proves that names survive a
   new note, heading, message and refusal, and that the review shows the new
   refusal order. The conversion was mechanical, and a clean rebuild
   reproduces every file.
3. Restore the other members in dependency order, each through the same
   conversion, and add each to `conform.sh` as it builds:
   1. **Done.** `web_mail_client` `CR_0`: the owner's inbox, on its own. Its
      seals equal the legacy build's;
   2. **Done.** `web_wallet` and `web_shop` at their standalone `CR_0`;
   3. **Done.** The [security binding](SECURITY_BINDING.md): every grant that
      starts a workflow moves to one `DESB` per workflow, in the domain binding
      part, proven on the four standalone `CR_0`s;
   4. **Done.** The cross-member changes, in the order the federation took them: each
      member's later CR, with the federation change that pins it, under the
      name `web`. Each grant a change adds goes into the receiver's security
      binding. A later CR folds into the member's `CR_0` in place when no case
      needs its upgrade and no instance has published it (D150). `web_mail_client`'s `CR_0` holds the notice and the
      wallet notice, and its `CR_1` the notice's words. `web_contacts` holds
      one CR per federation path: `CR_1` mail, `CR_2` wallet and `CR_3` shop.
      `web_wallet`'s `CR_0` folds in all three of its legacy CRs, and
      `web_shop`'s `CR_1` links the shop to web_contacts. The federation
      `web` seals three versions on them, one per path, and its cases,
      planted defects, link and one-server checks pass again. Step 3.4
      closes with F3's defects, and F4's waits for the first
      cross-member event.
   5. **Done.** Restore the checks the instance-7 suite held and this one dropped:
      the release test, the web interface probe and web_shop's scenario.

   `web_fun` is back at a standalone `CR_0`, and stays standalone until sweep 4. The federation's planted defects return with
   step 3.4, and with them the law coverage.
4. Verify the full suite and publish `instance-8` to close Slice 2.
   Runtime scaling belongs to Slice 3.

## Original plan · instance-7 reference

The suite's members join `web_contacts` as a true federation, under at least two authorities. Each
member keeps its own release, store and authority. Members trust each other only through declared
service requests and events. People use the whole system through one web interface.

The slice starts with one complete pair, `web_contacts` and `web_mail_client`. The pair proves recovery,
privacy, duplicate prevention and an upgrade before any other member joins. The instance 7 review
recommends this order, and its four strategic proposals shape the decisions below. The owner
settles the pair's registration, retry and disclosure rules in their CRs before either seals.

The slice runs in four sweeps. Each sweep ends at a checkpoint: the owner reviews what it built,
and commits it in every repository it touched. Sweep 3 and the members after it start only once
checkpoint 2 passes.

## Decisions

| # | Decision |
|---|---|
| 1 | **Registration waits for its notice.** A registration commits the contact at the stage `awaiting notice`, with a pending service request to `web_mail_client`. A successful reply from `web_mail_client` starts a run that moves the contact to `registered`. A failed notice moves it to `notice failed`. The administrator retries a failed notice only under the settlement rules below |
| 2 | **The local commit is the unit of recovery.** One commit holds the record changes, the request binding, the public response, the execution record's content and each pending outgoing request. Each outgoing request takes a stable request identity from its run and its step. After a crash, the platform rebuilds what is missing from committed state, and delivers each pending request again |
| 3 | **A receiver acts once on a repeated request.** In one commit, the receiver binds the verified sender and the request identity to the target, the operation and the canonical input. An identical retry gets the pending status or the committed reply. The receiver refuses a retry whose content changed. A mail provider that loses an acknowledgement leaves the send `uncertain`, and the record says so. A local commit cannot promise one outside send |
| 4 | **Membership, identity and permission are separate.** The federation manifest says which member may call which service. The receiver authenticates the peer apart from the payload. It then checks the intended recipient, the service, the operation and the sealed manifest version, and applies its own policy. The caller accepts a reply only from the authorized provider, and only when it matches the pending request |
| 5 | **A person is known to another member by an opaque reference.** `web_contacts` gives each member its own reference for a contact: a keyed hash of a contact identity that is never reused and of the receiving member's identity. `web_contacts` alone keeps the mapping. A separate interactive service lets `web_mail_client` resolve a pending notice's reference at send time |
| 6 | **Forget reaches every member.** Forgetting a contact cancels its pending work, and sends each subscribed holder that holder's own reference. Each holder records completion under its retention policy. `web_contacts` tracks its own deletion apart from the acknowledgements still outstanding. A departed member receives no fresh personal data, even through a retry |
| 7 | **Release admission is apart from store activation.** A store records which releases may read and write it. Readiness only checks and reports. An authorized activation establishes, migrates or retires record types, with preconditions, a recorded result and a recovery procedure. An old release cannot migrate a store back |
| 8 | **Each member answers to its own authority.** `web_contacts` and `web_mail_client` each declare a domain authority in `B-2`, and each accepts the federation in `B-8`. Construction counts the manifest's authorities (D102) |
| 9 | **One web interface serves every member** (D122). `serve` takes every member's release. Each member's pages come from its declarations, including `web_mail_client`'s inbox. Sign-in by name serves the test cast only: it proves the authorization decision for a given name, and leaves mailbox ownership unproven. Login with a link waits for a later slice |
| 10 | **Each rehosted member retires its original.** `pgc-ri2-domains` and `pgc-ri2-federations` retire with the last one |
| 11 | **A domain's new requirements come in a new CR.** The signed `CR_0` of `web_contacts` stays as slice 1 sealed it. `CR_1_REQUEST_WEB_CONTACTS` carries sweep 2's changes, and `CR_2_REQUEST_WEB_CONTACTS` carries sweep 3's. Each CR makes one release, which succeeds the one before it on a store that already holds records. Platform changes still go into the platform's `CR_0` in place, during development. A new member starts with its own `CR_0` |
| 12 | **Each service contract declares its delivery class.** An `interactive` request keeps its caller waiting until a reply deadline. Past the deadline, the caller's run ends in an outcome the contract declares. A `queued` request is delivered at least once, retried and then parked. A deadline path settles a request that waits too long. A policy row states each class's rule, and the contract names that row. The platform's interaction binding chooses the wire, so a change of protocol changes no domain artifact. The local relay and the authenticated HTTP binding enforce the same contract. The stores keep only durable content |

## How the pair settles each failure

### Registration and verification

- The first response says pending. Only a successful reply to the active notice attempt completes
  registration.
- Verify answers no while the notice waits, after it fails and after forget. Every other member
  refuses personal service while registration waits.
- The notice runs under `web_contacts`' own service authority, so sending it needs no registered
  person. `CR_1` amends Q3.5 and Q4.23, and names the event that announces completion.
- A pending person checks their status, or asks to be forgotten, through `web_contacts`.
  `web_contacts` resolves their name and passes the member only that member's reference.
- The member checks a reference under the authenticated sender's identity. A reference alone
  grants no permission.

### Address disclosure

- The manifest permits one reverse call, from `web_mail_client` to `web_contacts`, for each active notice.
  `web_contacts` authorizes it again on every delivery, a replay included.
- `web_contacts` returns the address only to the send operation, and nothing stores it: no relay
  envelope, replay cache, event, log or evidence record. The evidence keeps only the decision and
  the correlation identities.
- Design 2a §7.4 gains this transient reply rule.
- A resolution timeout stops the send. A retry checks eligibility again. Forget cannot recall a
  send already handed to the provider.

### Delivery and settlement

- The originating commit holds the request and its deadline. The request keeps its request
  identity across every transport retry.
- `web_mail_client` records each provider attempt before it sends. After a crash with no definite provider
  result, it reconciles the attempt or marks it `uncertain`. The platform never resends an
  `uncertain` attempt on its own.
- A deadline ends the wait, and leaves delivery unproven. The administrator starts a new attempt
  only after a confirmed non-delivery, or when the provider guarantees that one send key sends
  once. The new attempt links to the one before it.
- A reply and a deadline race for one transition under the revision check. A late reply is
  recorded, and the settled attempt stays settled.
- No run holds a store lock while it waits for another member.

### Upgrades and exit

- Pending work stays bound to its original contract and manifest. A successor manifest either admits
  a compatible completion, or records a handover that keeps the request identity and the status of
  any earlier effect.
- A current revocation overrides an older permission.
- A leaving member drains, cancels or hands over its pending work first (design 2a §7.6 and §7.7).

## Sweep 1 — the carry-ins

**Goal:** the workflow model can express the pair, and the slice 1 gaps close.

- **Several calls to one state workflow** (review F8).
  - Each step takes its own identity in the plan, and unique step identities replace rule S6.
  - Routes and earlier outputs name the call, even when two calls use the same contract.
    Construction refuses a repeated step identity and an ambiguous reference.
  - A workflow may create several records in one transaction. A failure at the last create discards
    the earlier ones.
- **A later CR removes an element.** `package_to_ledger.py` composes a removal. `TEST_CR_2` retires a
  record type through construction.
  - Activation calls `DELETE_RECORD_TYPE`, for the last type too.
  - Activation refuses a retirement while records, dependencies or retention rules still need the
    type.
- **Activation takes over every write that readiness made** (decision 7, amending D108, D119 and
  D122).
  - Activation checks the domain, the approved predecessor and the expected store revision. It
    publishes the new active revision only after the checks pass.
  - An interrupted activation resumes safely, or leaves the old revision usable.
  - Starting a server and checking readiness leave the store unchanged. The `ready` command,
    `serve`, the scenarios and the release tests change together.
- **`READ_RECORD_TYPE`** answers with the declaration and revision the store holds.
- **The owner signs each CR.** The dossier manifest binds the owner, the CR number and the accepted
  package digest, and keeps the approval outside the bytes it covers. The build checks the approval
  against the reprojected package for every CR. It refuses a missing approval, a wrong signer and a
  changed package.

**Checkpoint 1:** `conform.sh --clean` passes, with cases that show:

- repeated creates with distinct outputs;
- a failure at the last create, which leaves no earlier write, reservation or success event;
- a type read at a known and an unknown revision;
- a refused and a successful retirement;
- an interrupted activation, and readiness that changes nothing;
- each of the three approval refusals.

## Sweep 2 — the pair: web_contacts and web_mail_client

**Goal:** a registration sends its notice through `web_mail_client`, across two authorities, and survives
every failure the review names.

The sweep runs in six stages. Each stage ends with `conform.sh --clean` passing:

1. **The service request in the platform:** the service contract, the request step, the provider's
   service path and its binding, the reply path, and delivery through the relay on one platform.
2. **`web_mail_client`'s `CR_0`**, drafted for the owner's review: the inbox alone, as the earlier
   `web_mail_client` held it. It builds and runs on its own before the federation needs it.
3. **The notice:** `web_mail_client`'s `CR_1` adds the notice service and the interactive request for the
   address, and `web_contacts`' `CR_1` adds the pending stage. Both are drafted for the owner's
   review.
4. **The pair's federation manifest**, which construction checks at both ends.
5. **The recovery and privacy cases.**
6. **The HTTP wire** between two `serve` processes.

- **`web_mail_client` moves to `pgc-ri2-conformance`.** Its `CR_0` states the owner's Gmail inbox, as the
  old client offered it: list, open, mark and send, with an app password. Its `CR_1` adds a notice
  sent on request. Its people come from the cast. The run cases use the local stand-in mail
  server, and live Gmail stays a manual smoke test.
- **The service request.** The platform gains outgoing requests in the commit (decision 2), their
  delivery and retry, and the receiver's binding (decision 3).
- **The delivery class** (decision 12). The notice service is `queued`. A deadline path moves a
  contact that waits too long to `notice failed`.
- **The HTTP wire.** The relay carries the same envelope between two `serve` processes, over an
  authenticated and confidential connection.
  - Each process has its own store and its own peer credentials.
  - A public web form cannot claim a member's identity.
  - A local stand-in for the mail provider and a controlled clock drive the transport failures.
- **`CR_1_REQUEST_WEB_CONTACTS`** (decision 11) states:
  - the pending stage, `awaiting notice`, and the outcome `notice failed` (decision 1);
  - the notice request to `web_mail_client`, and the run that its reply starts;
  - verify's answer at each stage, and the event that announces completion;
  - each member's reference for a contact, and the address resolution service (decision 5);
  - forget reaching every member (decision 6);
  - my contact: an operation that shows a person their own contact, found by their name, so a
    person never needs to know their contact id;
  - the migration: contacts registered under release 0 stay `registered`, and `web_mail_client` sends them
    no late notice;
  - login waits for a later slice, amending Q4.17 and Q7.5.
- **`web_contacts` release 1** seals from `CR_1`, and activates on the store that release 0's
  scenario filled. The test keeps release 0's sealed baseline. A rebuild of both releases on a
  changed platform cannot show an upgrade from the original store.
- **The federation manifest** pins:
  - both releases, and their two accepting authorities;
  - the notice, address resolution and verification contracts, and the direction each may be
    called in;
  - the forget subscriptions.

  Construction checks both ends. It refuses a member that has not accepted the federation, and
  reports one authority as a composition. SF-08 uses a successor `web_mail_client` release and manifest.
- **The web interface** serves both members.
- **The cases.** Each case runs against the reference store, and states its expected result before
  it runs.

| Case | Required observation |
|---|---|
| SF-01 | A registration commits at `awaiting notice`, `web_mail_client` sends one notice, and the reply moves the contact to `registered` |
| SF-02 | The sender stops after its commit. On restart, redelivery keeps the request identity, and `web_mail_client` accepts one request, even when it arrives twice |
| SF-03 | The receiver stops after it accepts and before it sends. On restart it resumes the pending work. Separately, the receiver stops after it records success and before it replies. On restart it replays the success. Each run sends once |
| SF-04 | The mail provider accepts a send and loses its acknowledgement. The send is `uncertain`, and the contact reaches `notice failed`. Neither a restart nor an administrator's retry sends again |
| SF-05 | A member the manifest does not name calls the notice service, and `web_mail_client` refuses it |
| SF-06 | Only the authorized send resolves the address. No notice traffic, durable reply, event, log or evidence record holds it. A resolution timeout stops the send |
| SF-07 | A person changes their email, is forgotten, and a new person registers at the same address. The new person inherits nothing |
| SF-08 | `web_mail_client` upgrades while a notice is pending. The pending request completes under a compatible release, or a recorded handover decides it |
| SF-09 | An old release of either member cannot migrate the other's store, or its own, back |
| SF-10 | Release 1 of `web_contacts` activates on release 0's store. Each existing contact keeps its stage, and none waits for a notice |
| SF-11 | A cast name reads its own contact and nobody else's. A person who claims a service role in a web form gains no member's permission |
| SF-12 | `web_mail_client` gives no reply before the notice's deadline. The deadline path moves the contact to `notice failed`, and a late reply changes nothing |
| SF-13 | The pair runs as two `serve` processes over HTTP. SF-01 to SF-04 give the same records and outcomes as on one platform |
| SF-14 | Construction refuses a member that has not accepted the federation. It reports one accepting authority as a composition, and two as a federation |
| SF-15 | Identical deliveries race, and one binding wins, with one send. A reuse of the request identity with changed input is refused |
| SF-16 | A deadline and a reply race, in both orders, and the attempt settles once. After a confirmed failure, the administrator retries, and the platform refuses the earlier attempt's late reply |
| SF-17 | A person is forgotten while their notice waits. Address resolution and a stale replay are both refused. `web_contacts` tracks the holder's acknowledgement. A reference issued to another member cannot resolve the address |
| SF-18 | Verify answers no while the notice waits or after it fails, and yes after it succeeds. On both transports, the receiver refuses a wrong peer, a forged reply, a wrong recipient, and a permission the current manifest revoked |
| SF-19 | Evidence publication stops after a commit. On restart, the platform restores one determination linked to the original run, one outstanding request and no repeated effect |

**Checkpoint 2:** `conform.sh --clean` passes twice, with SF-01 to SF-19. The two transports give
the same committed business state, request identities, public outcomes and effect counts. The
comparison leaves out timing and transport detail. A blocked HTTP or recovery case stays open.

### Stage 1: how the service request works

The service request reuses the event machinery: the trail is the outbox, the relay carries entries
between members under the sealed manifest, and the listener delivers them. A request differs from an
event in three ways. It goes to one provider, it carries no record of the caller's, and it expects
a reply.

- **The service contract** is a new kind of the provider's behavior lane, `DBSC`. One contract
  states one request: the fields it `takes`, each reply outcome and the fields it `gives`, its
  delivery class (`queued` or `interactive`), and how many seconds its caller waits for a reply.
  A row of the provider's constitution states the class's rule, and the contract names that row
  (decision 12).
- **The caller asks in its commit.** A workflow names the requests it makes: the contract, the
  outcome that makes it, the record the request is about, and where each field it takes comes from.
  When the run ends in that outcome, the platform writes a request entry into the caller's trail, in
  the run's commit. The request identity is the digest of the run and the contract. The entry keeps
  the record the request is about. That record never leaves the caller's store.
- **A reference stands in for the record.** A contract may take `reference`. The platform fills it
  with a keyed hash of the record's identity and the provider's name, under the caller's domain
  secret, so each member gets its own reference, and only the caller can resolve it (decision 5).
- **The relay carries the request.** For each request the manifest permits, it copies the caller's
  request entries into the provider's trail, without the record, and names the caller as the
  sender. It carries each reply back the same way. It skips an entry the other trail holds already.
- **The provider takes it on a service path.** A provider's ingress gains a `service` path, which
  names the contract and the row of its constitution that authorizes the run. The listener delivers
  each relayed request once. The provider binds the sender and the request identity to the request's
  canonical input and its first outcome. An identical repeat gets the bound reply, and changed input
  under the same identity is refused (decision 3).
- **The platform writes the reply.** When the provider's run commits, the platform adds a reply
  entry to the provider's trail: the request identity, the outcome, and only the fields the
  contract's reply gives.
- **The caller takes the reply on a reply path.** A caller's ingress gains a `reply` path, which
  names the contract, the reply outcome and the row that authorizes the run. The listener finds the
  record the request was about in the caller's own request entry, and starts the run with that
  record as its key. A join's `when` holds the record to the waiting state, so a reply that arrives
  after a deadline moved the record on settles as `not_taken`, and changes nothing.
- **A deadline needs nothing new.** The caller's deadline path waits on the waiting state, as it
  waits on any state today.
- **The ledger asks for each part.** The domain template gains a question for the services a domain
  offers, and O-1 and B-5 gain the requests an operation makes and the reply paths. The federation
  template gains the permitted requests. The generators, the kind contracts, construction, the plan
  and the runtime follow from those answers.

Stage 1 proves the request inside one runtime, with a pair of small test domains in the runtime's
tests, before `web_mail_client` and `web_contacts` use it in stages 2 and 3.

## Sweep 3 — web_wallet

**Goal:** a person who asks for a wallet passes KYC and gets one. `web_wallet` knows them only by a
User_ID, and `web_contacts` never learns the User_ID or the wallet address
(`doc/WALLET_IDENTITY_REQUIREMENT.md`).

- `web_wallet` moves to `pgc-ri2-conformance`, under its own authority, with a new `CR_0`. Its
  original in `pgc-ri2-domains` stays frozen until that repository retires (decision 10).
- **`CR_0_REQUEST_WEB_WALLET`** builds two subdomains:
  - **Identity** hears each enrollment and gives the person a random, opaque, immutable User_ID.
    It alone keeps the link between the User_ID and `web_contacts`' reference for `web_wallet`
    (decision 5). It resolves a signed-in person to their User_ID through an authorized workflow,
    and deletes the link when the person is forgotten (decision 6);
  - **Wallet** opens wallets under a User_ID, and one User_ID may hold several addresses. Each
    address comes from a key, never from a personal detail. A Wallet workflow may read a User_ID
    to check that it exists, and never reads the link.
- **`CR_2_REQUEST_WEB_CONTACTS`** (decision 11):
  - adds the KYC stages, `KYC accepted` and `KYC rejected`, and the KYC grounds. KYC belongs to
    `web_contacts`, since it concerns the contact, not the wallet;
  - keeps registration apart from KYC status, and keeps the KYC evidence with the authorized
    reviewer;
  - publishes the enrollment when KYC accepts a person who asked for a wallet. The event carries
    `web_contacts`' reference for `web_wallet` and nothing else;
  - amends Q6.11 and Q6.14: `web_contacts` keeps no wallet address and no link to one. Identity
    keeps the link.

  `web_contacts` release 2 seals from it.
- Identity tells `web_contacts` that a wallet opened, under the same reference. `web_contacts`
  then asks `web_mail_client` to send the notice.
- Each member sees only its own identifiers:
  - `web_wallet` never receives a name, an email address, the contact id or KYC evidence;
  - Wallet never sees `web_contacts`' reference;
  - `web_contacts` never receives a User_ID or a wallet address;
  - `web_mail_client` never receives a User_ID, a wallet address or KYC grounds.
- RI-2 enforces this separation for every run through declared reads. The platform's three
  confidentiality gaps, in the store, the inspector's standing and the execution traces, go to the
  platform ledger. Sweep 3 proceeds without them.
- The cases cover:
  - an accepted and a rejected applicant;
  - a repeated enrollment that keeps one User_ID and opens one wallet;
  - a second address under one User_ID;
  - a signed-in person resolved to their User_ID, and a person with none refused;
  - a wallet that never learns who owns it;
  - a forget that deletes the link and leaves the wallet pointing to nobody;
  - verify answering yes for a registered contact after either KYC decision;
  - release 2 activating on release 1's filled store, with its registrations and pending notices.

**Checkpoint 3:** the three members pass `conform.sh --clean`, and a person can register, pass KYC
and see their wallet in the browser.

## Sweep 4 — the other members, and the close

**Goal:** five members run together, then one leaves through a governed exit. The old repositories
retire once their useful coverage has moved.

- `web_shop` moves to `pgc-ri2-conformance` and serves only a shopper who holds a wallet. Shopping
  stays fake: checkout records the order and moves no money.
  - CR_0 rehosts instance 6's shop on its own. The shopkeeper records each customer by a wallet
    address.
  - web_contacts' CR_6 adds a service, `shopper`, that gives its reference only for a contact in
    `wallet holder`.
  - web_shop's CR_1 signs the shopper in through `shopper` and gives each customer their own orders.
    Federation change 6 adds the shop and the permit.
- `web_fun` joins, upgrades and leaves the federation. The federation shows five members before the
  exit and four after it. Cases cover pending work during the exit, and refuse every new call,
  delivery and replay after it.
- `pgc-ri2-domains` and `pgc-ri2-federations` retire. Their useful defects and cases move to the
  suite first.
- **The design batch.** Designs 2a, 3b, 3c, 3d and 4b take the service request, references,
  recovery, release activation and owner approval. Design 1b gains any new term. `DESIGN.md`
  records the slice's decisions. The roadmap closes the slice, and the open questions it answered
  leave it.
- The SOTU records the slice.

**Checkpoint 4:** `conform.sh --clean` passes twice, through the five-member manifest and the exit
manifest. The report counts executed, failed and blocked cases apart. It counts only explicit law
identities, and keeps predicted mutation coverage apart from observed results (D121).
