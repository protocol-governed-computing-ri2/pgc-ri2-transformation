# RI-2 roadmap

This document holds the work RI-2 has not done yet. The design documents in `../design/` state the
target. `../design/DESIGN.md` records every decision already made, `SOTU.md` the current state, and
`.github/INSTANCES.md` what each instance holds.

## 1. Direction

1. **The design leads.** `../design/` states the target design, and each slice builds toward it.
   RI-2 keeps no compatibility with earlier instances.
2. **The conformance suite is the regression.** `pgc-ri2-conformance` holds the members and the cases
   that prove them, and each slice adds the cases for what it builds. A case states its expected
   result before it runs, and a blocked case never counts as a pass.
3. **One shared platform, autonomous domains.** The eight state workflows alone read and change
   records (D104). Domains declare, and add components only for computations and outside effects.
4. **Federation means independent authorities.** A true federation's members answer to two or more
   authorities, and each accepts it.
5. **The design documents change in batches.** A slice notes its design changes in its working plan,
   and folds them into `../design/` when it closes.

## 2. The slices

### Slice 1 — the eight state workflows, proven by web_contacts

The platform gains its eight state workflows, and every record operation goes through them. A new
domain, `web_contacts`, exercises each one, in the new repository `pgc-ri2-conformance`.

The slice is closed. `web_contacts` runs every operation through the state workflows, with no
component. A commit checks the store's revision under its lock, a request identity makes a retry
safe, and a release readies, migrates or retires each record type. `conform.sh` is RI-2's regression
(D105 to D111). The instance 7 review hardened the slice (D112 to D121),
and one web interface now serves every domain release (D122).

### Slice 2 — contracts and the conformance federation

Instance 7 runs four domains under four authorities. `pgc-ri2-conformance`
now holds the domains, federation and checks. The former domain and federation
repositories have retired. The `cr_pilot` branches demonstrated the parent and
workflow contracts with standalone Collatz.

Follow the [mid-course correction](SLICE_2_PLAN.md#mid-course-correction--dev8)
on `dev/8`. Finalize the templates and prove the new CR process on standalone
`web_contacts` at `CR_0`. Restore each domain and its dependent changes in order.

| Order | Domain | Responsibility |
|---|---|---|
| 1 | `web_contacts` | Registration, contact details and identity |
| 2 | `web_mail_client` | Mailbox access and notices |
| 3 | `web_wallet` | Enrollment and accounts |
| 4 | `web_shop` | Inventory and orders for wallet holders |

Rebuild the federation under the name `web`. Its manifest pins each member's
release independently. The current federation still uses `conformance`.
Keep `web_fun` and its Collatz workflow standalone. The full suite must cover
both the four-member federation and standalone Collatz before instance 8.
See [Releases and rebaselining](RELEASES.md) for the numbering rules.

### Slice 3 — runtime scaling

The runtime uses the boundaries the design already draws.

| Work | Detail |
|---|---|
| Subdomain stores | One store per subdomain, behind its store class. A commit writes only what changed |
| One writer per key | Each run goes to a partition by the record it changes, or by a unique value it creates (design 3b §7.2) |
| Leases | A run across partitions waits behind a lease sized from its fuel. A hint only (design 3b §7.3) |
| Listener at scale | More than one partition, placed across workers (design 3c §7.6) |
| Workers and placement | A pool of workers runs atomic workflows from sealed snapshots, where the placement binding says |
| Measures | Throughput, commit latency and queue depth for each subdomain, in the evidence |

**Done when** the conformance suite, run under load with many workers, gives the same records and
run records as a serial run, with no lost or doubled commit.

## 3. Open questions

**Evidence check for Slice 2.** Reconcile the runtime's `determinative.run`
with the platform determination record definition. Runbook section 7
reproduces the mismatch. Verify both the standalone and federated Contacts
releases before closing it.

Each question is answered when a slice reaches it.

| Question | Where it is stated | Reached by |
|---|---|---|
| Whether `registry` becomes a store class | Design 3b §15 | Slice 3 |
| How a run that changed the outside world retries after a refused commit | Design 3b §15 | Slice 2 |
| Where a system declares its subsystems and the capabilities expected of each | Design 2b §8 | Slice 2 |
| What a caller receives for a run the platform queued | Design 3d §8 | Slice 2 |
| Whether a reference into another domain is checked | Design 2b §8 | Slice 2 |
| Where a projection's freshness bound lives | Design 2b §8 | Slice 2 |
| A join over two steps in either order | Design 3d §8 | A member that needs it |
| Synchronous queries, consent bounds, the owner registry, nested federations, contract mappings and members on different platforms | Design 2a §13 | The NHC-OS case |

## 4. What waits

| Work | Waits for |
|---|---|
| Consent: a consent domain, consent projections and the stale-consent policy | An event that must carry a person's name or address |
| Namespaces `<owner>.<domain>`, with an owner registry | Two members that share a domain name |
| Several nodes, and members on different platforms | Slice 3's workers |
| Signed releases: the package carries the operator's signatures, and the verifier checks them | A federation member on a signed platform |
| Login with a link, which proves that a person owns their email address. Until then, sign-in by name serves the test cast only | A member that serves people outside the cast |
| `web_mail_server`: a mail server for omnibachi.org, such as a self-hosted Stalwart, which gives cast members such as gomer.adams@omnibachi.org working mailboxes, and later encrypted mail | A slice after slice 2 |
| Large-object payloads, retention classes and resolvers | A member that needs them |
| Bounded pages: a query reads at most one page of a declared size | A member that needs a ceiling on one request's work |
| Fuel as a time slice | Profile data showing that parallel load needs it |
| More component languages, under the same rules | Slice 3's workers |
| The independent conformance checker, built from the written formats alone (D10) | A stable design set. Its repository's name is open |
| Standard revision `v2`, from `PROPOSED_STANDARD_REVISION.md` | The owner's cut |

## 5. Rules that hold throughout

1. Each part has one parent, and each domain belongs to one subsystem.
2. A run changes only its subdomain's record types, and only through the state workflows.
3. One atomic workflow owns each transition.
4. Every read is declared.
5. One event per successful run.
6. Authority comes only from an actor rule or a standing policy.
7. A domain is admitted whole.
8. Authored artifacts hold no code, and code holds no rules.
