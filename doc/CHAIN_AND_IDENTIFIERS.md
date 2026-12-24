# The chain and the identifiers

Slice 3 Part B, step 2. This note proposes how each subdomain keeps its own trail, sequence and
chain, so a run writes one database and two runs in different subdomains never wait for each other.
The owner approves it before any code changes.

## Where the stores stand

Each subdomain's database holds its record types' records and envelopes. `domain.db` holds the rest
of the domain's store, whole:

- the trail, which is the domain's request log and the events its runs announced;
- the commit sequence, from which each run's identity derives (H10);
- the counters that assign identifiers, and the bound request identities;
- the listener's cursors, its deliveries and its parked events;
- `owed`, the execution record of the store's last commit;
- the role holdings, the readiness types and the release marker.

So every run writes `domain.db` as well as its own subdomain's database. Every commit takes the
domain's one lock, and spans two databases in one transaction. Two runs in different subdomains still
wait for each other at commit.

The execution records form one chain per domain (D52). Each record names the domain's record before
it in `observational.previous`, read from `data/platform/heads/<domain>.head` when the record is
published, after the commit.

## The proposal

### Each subdomain keeps what its runs write

**Everything a run writes moves into its workflow's subdomain database** (law M2 holds each workflow
to one subdomain):

- its records and envelopes, as now;
- its subdomain's trail: the request log entries and the events of its runs;
- its subdomain's commit sequence, and a run's identity becomes the digest of its interaction, its
  subdomain and that sequence;
- the counters of its subdomain's record types;
- the binding of each request identity its subdomain's workflows serve;
- the listener's cursors, deliveries and parked events for its subdomain's workflows;
- `owed`, the execution record of the subdomain's last commit.

**`domain.db` keeps what no run writes:** the role holdings, which `roles assign` and `roles revoke`
change, and the readiness types and release marker, which activation sets. A run only reads them.

**Each database carries its own commits and digest.** A run's commit writes one database, in one
transaction, under that database's lock. The runtime refuses any database whose tables no longer give
the digest its last commit recorded.

### A run that reads another subdomain

A workflow may read a sibling subdomain's records, as a wallet run reads its user. The commit
attaches the sibling's database read-only, and checks inside its own transaction that each record it
read there still stands. SQLite's rollback journal holds the sibling's shared lock until the commit
ends, so no sibling commit slips in between the check and the write.

### One chain per subdomain

- **The platform keeps one head per subdomain,** `data/platform/heads/<domain>.<subdomain>.head`.
  Each execution record names the subdomain's record before it in `previous`, which stays
  observational (D52, EV-6).
- **A run publishes its execution record under its subdomain's lock, right after it commits.** The
  chain then follows the subdomain's commit order exactly.
- **A commit first publishes what the last commit still owes.** When a process stops between its
  commit and its record, the next commit in that subdomain, in any process, publishes the missing
  record before it writes. `restore` at each start does the same. So `owed` never loses a record,
  even when two processes write one subdomain.

### The listener and the relay

- **The listener keeps one cursor per listening workflow, partition and source subdomain.** An event
  one subdomain announces can start a workflow in another, as the wallet's enrolled user starts its
  wallets. The listening workflow's subdomain keeps the cursor into the announcing subdomain's trail.
- **The relay reads each subdomain's trail of a publishing member,** and keeps what it relayed by
  event identity, as now.

### The domain's request log

**The domain's request log is its subdomains' trails taken together.** Within a subdomain, its
entries keep their commit order. Two subdomains' entries hold no order between them, since nothing
orders their commits. `tools/lib/stores.py` and `show_store.py` give the domain's trail as each
subdomain's trail in turn, named by subdomain.

### Identifiers

The counters keep readable numbers per type (decision 3): contact 1, contact 2. A type belongs to one
subdomain, so its counter lives in that subdomain's database. Two creates of one type in one subdomain
still meet at its counter, and the later one runs again. The serial-equivalence check of step 7
matches records by the request identity that made them.

## Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| 1 | Does the chain stay linked when the record is published, or link at commit? | At publish, under the subdomain's lock, right after the commit. `previous` stays observational, as D52 and EV-6 require, and the chain still follows commit order |
| 2 | May the domain's request log be its subdomains' trails, with no order between subdomains? | Yes. Nothing orders two subdomains' commits, so a total order would be invented. Each subdomain's trail keeps its commit order |
| 3 | Does SQLite switch to its write-ahead log (WAL)? | Not yet. WAL lets readers run beside a writer, but gives each reader a snapshot, so a run that reads a sibling subdomain could commit on a record the sibling had already changed. The rollback journal keeps that check exact. Step 6's measures decide whether WAL is worth a different check |
| 4 | What happens to a data folder from step 1's layout? | The runtime refuses it as layout 4, and names `--fresh` or `conform.sh --clean` |

## The order of the work

Each step keeps `conform.sh --clean` passing before the next one starts.

1. **Each subdomain keeps its own parts.** The trail, sequence, counters, bindings, listener part and
   `owed` move into the subdomain's database, and each commit writes one database. Run identities
   take the subdomain.
2. **One chain per subdomain,** with its head, publishing under the lock, and each commit publishing
   what the last one owes.
3. **The listener and the relay** read each subdomain's trail, with a cursor per source subdomain.
4. **The readers and the documents**: `stores.py`, `show_store.py`, design 3b and 3c, and the
   execution architecture.

## Done when

- Each run writes one database, and two runs in different subdomains commit without waiting for
  each other.
- Each subdomain's execution records form one chain, in commit order, with none lost when a process
  stops after its commit.
- `conform.sh --clean` passes.
