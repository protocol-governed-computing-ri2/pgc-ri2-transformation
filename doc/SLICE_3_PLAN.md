# Slice 3 — principals and roles, then runtime scaling

Slice 3 has two parts, in this order.

- **Part A, principals and roles.** Every run names the person or system who acted, and the role
  they acted in. A person signs in once, through a link sent to their email address.
  [The design note](PRINCIPALS_AND_ROLES.md) states the decisions.
- **Part B, runtime scaling.** The runtime runs many runs at once, on one node with many workers, and
  gives the same outcomes as running them one at a time.

Both parts reseal every member. Part A comes first, so Part B proves the run records RI-2 keeps.

Scaling adds no lane, no kind and no domain artifact. Design 3c §7.6 promises that a domain built
on one node runs on many unchanged. The work sits in the platform's ledger, its binding and the
runtime.

## What RI-2 holds today

| Part | Today | What scaling needs |
|---|---|---|
| Store | One `records.json` per domain. Each commit rewrites the whole file under one file lock, and checks the whole store's revision. A lookup by a unique field scans every record | One store per subdomain, behind its store class. A commit writes only what changed, and checks the revision of each record the run read. Unique fields have indexes |
| Requests | `serve` handles one request at a time, and moves events between requests | Each run goes to a partition by its key, and a pool of workers runs the partitions in parallel |
| Listener | One partition. Cursors are already kept per workflow and partition | Many partitions, spread across workers, and reassigned when a worker is lost |
| Leases | None | A run across partitions waits behind a lease sized from its earned fuel |
| Queued runs | None. Design 3b §9 describes "accepted for processing" | A caller gets an acceptance and the request identity, and asks for the outcome later |
| Measures | None | Throughput, commit latency and queue depth for each subdomain, in the evidence |

## Decisions

The owner accepted each recommendation on 2026-12-23.

| # | Question | Decision |
|---|---|---|
| 1 | Who replaces a domain owner? | A run of `assign role` that the federation steward co-signs. A CR stays for changes to policy |
| 2 | **The execution-record chain.** D52 links each run record to the domain's previous one, so parallel commits queue for one chain | One chain per subdomain store, assigned at commit under that store's lock. Law M2 already holds each run to one subdomain, so the chain follows the commit order the store sees |
| 3 | **Identifiers depend on order.** A store gives each new record the next number of its type, so two parallel creates may swap numbers | Keep readable numbers, such as contact 1 and contact 2. The serial-equivalence check matches records by the request identity that made them, and compares their content |
| 4 | **Which store technology?** | SQLite, one database per subdomain, as a declared dependency of the runtime: transactions, row-level writes and indexes. Every store moves to SQLite, and `records.json` goes: one store holds the truth. People read the JSON views beside each store, and open any database with `sqlite3` |
| 5 | **The platform's environment.** Platform ledger B-1 answers `single node` | `single node, multi-worker`, with 8 listener partitions. B-3 answers that a lost worker's partitions move to the others, and each in-flight run retries under its request identity. Genesis reseals, and each domain's later CRs rebase onto it |
| 6 | **What a caller receives for a queued run** (roadmap §3) | `accepted`, with the request identity. The caller asks for the outcome by that identity, and gets the committed reply once it exists |
| 7 | **The evidence mismatch.** The runtime writes `determinative.run`, and the platform's determination record omits it (runbook §7) | Part A changes the execution record anyway, so it defines `run` in `PPCN_EVIDENCE_ATTESTATION_PROVENANCE` and closes the mismatch |

## Part A — principals and roles

A published release's change requests never fold (D150). Each member therefore takes its Part A
changes in a new CR on top of its instance-8 chain.

1. **The platform.**
   - `PPKC_ACTOR` gives each actor a kind: `person`, `role` or `member`. A role may name the roles
     one principal never holds together, in `apart_from`.
   - `PPKC_DOMAIN_AUTHORITY` names the domain's owner, the principal who assigns and revokes its
     roles.
   - The platform keeps each domain's role holdings in the `roles` part of its store, keyed by the
     domain's own reference for the principal. `roles assign` and `roles revoke` change a holding,
     and only the owner may run them. Each change writes a `role_change` record. No domain writes
     holdings in its CRs.
   - The domain ledger template asks for each actor's kind and separations in B-4, and the owner in
     B-2.
   - Genesis reseals.
2. **The runtime.**
   - A grant whose actors declare a kind admits by role first. The caller acts in the role they
     chose, or as the member or person they are, and a role needs a holding.
   - Each execution record keeps the principal, as the domain's own reference, and the role.
   - The evidence definition names both, and `run` (decision 7).
3. **Sign-in by link.** `serve` sends a sign-in link through the platform's mail door: the stand-in
   on an offline drive, and Gmail on a `--gmail` drive. Opening the link starts the session.
4. **People and roles.** One page shows a row per person and a column per role of each domain,
   with a switch in each cell. Each switch runs `assign role` or `revoke role` in the domain that
   owns the role.
5. **The members.** Each member's new CR declares its roles and names them in its grants. Each
   member is pinned by federation version 3, whose scenario starts by assigning roles to cast
   people. Bhash Ganti owns every domain and holds every role but one of each pair kept apart. The
   `--roles` stand-in in `serve` is gone.
6. **The cases.**
   - A run case whose caller is a role runs as the actor's sample person, acting in the role and
     holding it. A case says `holding: none` or `holding: revoked` to start without it.
   - New cases: an unheld role, a revoked role, a role held across a separation, and a person
     acting on their own record where a grant forbids it.

**Checkpoint A:** `conform.sh --clean` passes. Every execution record names a principal and a role.
A drive signs a person in by link, and the People and roles page assigns and revokes a role.

## Part B — runtime scaling

The owner closed Part B after step 2 on 2026-12-23. Runtime scaling changes only the execution
engine, and the research needs no more of it. Steps 1 and 2 stand: each subdomain keeps its own
database, revision check and chain. Steps 3 to 7 are out of scope, and the platform keeps one
listener partition and one worker.

1. **Stores per subdomain** (decision 4).
   - Each subdomain gets its own store, behind its store class.
   - A commit writes only what changed, and checks the revision of each record the run read.
   - Unique fields get indexes.
   - The views and the federation trails read from the new stores.
2. **The chain and the identifiers** (decisions 2 and 3).
3. **Partitions and workers** (decision 5).
   - The runtime routes each run by its key: the record it changes, read from the intent's `key`,
     or the unique value it creates.
   - A pool of workers runs the partitions, each partition in arrival order.
   - The listener spreads its partitions across the workers, and moves a lost worker's partitions to
     the others.
   - `serve` takes requests in parallel and hands each run to its partition.
4. **Leases.** The platform measures its fuel-per-millisecond rate. A run across partitions takes a
   lease on each, sized from its earned fuel. The revision check alone decides correctness.
5. **Queued runs** (decision 6).
6. **Measures.** Throughput, commit latency and queue depth for each subdomain, in the evidence.
7. **The proof.**
   - A load generator replays the conformance scenarios and cases with many concurrent callers.
   - A check compares the parallel run with a serial run of the same requests: the same outcomes,
     refusals, records and events, with records matched by request identity.
   - The check counts commits, and finds none lost or doubled.
   - A worker stopped mid-run leaves no partial commit, and its runs finish on another worker.

## Done when

- Every execution record names a principal and a role, and a person signs in once, by link.
- Each subdomain keeps its own database and its own chain of execution records, and a run writes
  only its subdomain's database.
- `conform.sh --clean` passes, and instance 9 is published.

## Outside this slice

- Several nodes, and members on different platforms.
- Partitions and workers, leases, queued runs, measures, and the proof under load: Part B's steps 3
  to 7, which the owner closed.
- Signed releases, the consent domain and the other entries in roadmap §4.
- The usability items deferred from `dev/9`: a shopper's steps in the federation scenario, and a
  page that lists the mail web_mail_client sent.
