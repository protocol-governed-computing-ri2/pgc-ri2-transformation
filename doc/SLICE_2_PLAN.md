# Slice 2 — the conformance federation

The suite's members join `web_contacts` as a true federation, under at least two authorities. Each
member keeps its own release, store and authority. Members trust each other only through declared
service requests and events. People use the whole system through one web interface.

The slice starts with one complete pair, `web_contacts` and `web_mail`. The pair must prove
recovery, privacy, duplicate prevention and an upgrade before any other member joins. The instance
7 review recommends this order, and its four strategic proposals shape the decisions below.

The slice runs in four sweeps. Each sweep ends at a checkpoint: the owner reviews what it built,
and commits it in every repository it touched.

## Decisions

| # | Decision |
|---|---|
| 1 | **Registration waits for its notice.** A registration commits the contact at the stage `awaiting notice`, with a pending service request to `web_mail`. `web_mail`'s reply starts a run that moves the contact to `registered`. A failed notice moves it to `notice failed`, which the administrator can retry |
| 2 | **The local commit is the unit of recovery.** One commit holds the record changes, the request binding, the public response, the execution record's content and each pending outgoing request. Each outgoing request takes a stable identity from its run and its step. After a crash, the platform rebuilds what is missing from committed state, and delivers each pending request again |
| 3 | **A receiver drops a repeated request.** `web_mail` binds each incoming request identity to its first outcome, as D107 does for a person's request. A mail provider that loses an acknowledgement leaves the send `uncertain`, and the record says so. A local commit cannot promise one outside send |
| 4 | **Membership, identity and permission are separate.** The federation manifest says which member may call which service. Each request carries the calling member's verified name, the service, the operation and the manifest version. The receiver checks all four |
| 5 | **A person is known to another member by an opaque reference.** `web_contacts` gives each member its own reference for a contact: a keyed hash of the contact id and the member's name. Email addresses stay inside `web_contacts`. `web_mail` asks `web_contacts` for the address through a declared read, at the moment it sends |
| 6 | **Forget reaches every member.** Forgetting a contact announces an event. Each member that holds the contact's reference drops what it holds. A departed member receives no fresh personal data, even through a retry |
| 7 | **Release admission is apart from store activation.** A store records which releases may read and write it. Readiness only checks and reports. Migration is its own authorized operation, with preconditions, a recorded result and a recovery procedure. An old release cannot migrate a store back |
| 8 | **Each member answers to its own authority.** `web_contacts` and `web_mail` each declare a domain authority in `B-2`, and each accepts the federation in `B-8`. Construction counts the manifest's authorities (D102) |
| 9 | **One web interface serves every member** (D122). `serve` takes every member's release. Each member's pages come from its declarations, including `web_mail`'s inbox |
| 10 | **Each rehosted member retires its original.** `pgc-ri2-domains` and `pgc-ri2-federations` retire with the last one |
| 11 | **A domain's new requirements come in a new CR.** The signed `CR_0` of `web_contacts` stays as slice 1 sealed it. `CR_1_REQUEST_WEB_CONTACTS` carries sweep 2's changes, and `CR_2_REQUEST_WEB_CONTACTS` carries sweep 3's. Each CR makes one release, which succeeds the one before it on a store that already holds records. Platform changes still go into the platform's `CR_0` in place, during development. A new member starts with its own `CR_0` |
| 12 | **Each service contract declares its delivery class.** An `interactive` request keeps its caller waiting until a reply deadline. Past the deadline, the caller's run ends in an outcome the contract declares. A `queued` request is delivered at least once, retried and then parked. A deadline path settles a request that waits too long. A policy row states each class's rule, and the contract names that row. The platform's interaction binding chooses the wire, so a change of protocol changes no domain artifact. Inside one platform, the relay copies each request and reply between the members' stores. Between platforms, it sends the same envelope over HTTP |

## Sweep 1 — the carry-ins

**Goal:** the workflow model can express the pair, and the slice 1 gaps close.

- **Several calls to one state workflow** (review F8). Each step takes its own identity in the plan.
  A workflow may create several records in one transaction, and a failure at the last create
  discards the earlier ones. Rule S6 retires.
- **A later CR removes an element.** `package_to_ledger.py` composes a removal. `TEST_CR_2` retires a
  record type through construction, and readiness calls `DELETE_RECORD_TYPE`.
- **`READ_RECORD_TYPE`** answers with the declaration and revision the store holds.
- **The owner signs `CR_0`.** The manifest records the package digest the owner accepted, and the
  build checks it.

**Checkpoint 1:** `conform.sh --clean` passes, with cases for several creates, a retirement through
construction and a type read.

## Sweep 2 — the pair: web_contacts and web_mail

**Goal:** a registration sends its notice through `web_mail`, across two authorities, and survives
every failure the review names.

- **`web_mail` moves to `pgc-ri2-conformance`.** A new `CR_0` states its service: send a notice
  on request, and the owner's inbox. Its people come from the cast.
- **The service request.** The platform gains outgoing requests in the commit (decision 2), their
  delivery and retry, and the receiver's binding (decision 3).
- **The delivery class** (decision 12). The notice service is `queued`. A deadline path moves a
  contact that waits too long to `notice failed`.
- **The HTTP wire.** The relay gains an HTTP binding, which carries the same envelope between two
  `serve` processes.
- **`CR_1_REQUEST_WEB_CONTACTS`** (decision 11) states:
  - the pending stage, `awaiting notice`, and the outcome `notice failed` (decision 1);
  - the notice request to `web_mail`, and the run that its reply starts;
  - each member's reference for a contact (decision 5);
  - forget reaching every member (decision 6);
  - my contact: an operation that shows a person their own contact, found by their name, so a
    person never needs to know their contact id;
  - the migration: contacts registered under release 0 stay `registered`, and `web_mail` sends them
    no late notice.
- **`web_contacts` release 1** seals from `CR_1` and readies the store that release 0's scenario
  filled.
- **The federation manifest** names the pair, their authorities and the notice service
  (decisions 4 and 8).
- **The web interface** serves both members.
- **The cases,** each run against the reference store, with its expected result stated first:

| Case | Required observation |
|---|---|
| SF-01 | A registration commits at `awaiting notice`, `web_mail` sends one notice, and the reply moves the contact to `registered` |
| SF-02 | The sender stops after its commit. On restart, the platform delivers the pending request once |
| SF-03 | The receiver stops after it accepts and before it replies. A retry returns the first reply, and `web_mail` sends nothing more |
| SF-04 | The mail provider accepts a send and loses its acknowledgement. The send is recorded as `uncertain`, and the contact moves to `notice failed` |
| SF-05 | A member the manifest does not name calls the notice service, and `web_mail` refuses it |
| SF-06 | `web_mail` sees no email address in any event or request: only a reference, and the address it reads at send time |
| SF-07 | A person changes their email, is forgotten, and a new person registers at the same address. The new person inherits nothing |
| SF-08 | `web_mail` upgrades while a notice is pending. The pending request completes under a compatible release, or a recorded handover decides it |
| SF-09 | An old release of either member cannot migrate the other's store, or its own, back |
| SF-10 | Release 1 of `web_contacts` readies release 0's store. Each existing contact keeps its stage, and none waits for a notice |
| SF-11 | A person signs in and reads their own contact, and reads nobody else's |
| SF-12 | `web_mail` gives no reply before the notice's deadline. The deadline path moves the contact to `notice failed`, and a late reply changes nothing |
| SF-13 | The pair runs as two `serve` processes over HTTP. SF-01 to SF-04 give the same records and outcomes as on one platform |

**Checkpoint 2:** `conform.sh --clean` passes twice, with SF-01 to SF-13.

## Sweep 3 — web_wallet

**Goal:** a person who asks for a wallet passes KYC and gets one, known to `web_wallet` only by a
pseudonymous address.

- `web_wallet` moves to `pgc-ri2-conformance`, under its own authority.
- **`CR_2_REQUEST_WEB_CONTACTS`** (decision 11) adds the KYC stages, `KYC accepted` and
  `KYC rejected`, and sets the KYC grounds and the wallet address. The address comes from a key,
  never from a personal detail. `web_contacts` release 2 seals from it.
- `web_wallet` hears the address of an accepted person and nothing else, and opens the wallet.
  `web_mail` then tells the person that their wallet is open.
- Cases: an accepted and a rejected applicant, a wallet that never learns who owns it, and a forget
  that leaves the wallet pointing to nobody.

**Checkpoint 3:** the three members pass `conform.sh --clean`, and a person can register, pass KYC
and see their wallet in the browser.

## Sweep 4 — the other members, and the close

**Goal:** the federation holds five members, and the old repositories retire.

- `web_shop` moves to `pgc-ri2-conformance`, and serves only a registered customer.
- `web_fun` joins, upgrades and leaves the federation. After it leaves, it receives nothing more.
- `pgc-ri2-domains` and `pgc-ri2-federations` retire. Their useful defects and cases move to the
  suite first.
- **The design batch.** Designs 2a, 3b, 3c and 3d take the service request, references, recovery and
  release activation. Design 1b gains any new term. `DESIGN.md` records the slice's decisions. The
  roadmap closes the slice, and the open questions it answered leave it.
- The SOTU records the slice.

**Checkpoint 4:** `conform.sh --clean` passes twice, with every member, and the measures report each
law a planted defect names.
