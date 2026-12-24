# Stores per subdomain

Slice 3 Part B, step 1. This note proposes how each subdomain gets its own store, in SQLite, and the
order of the work. The owner approves it before any code changes.

## The store today

Each domain keeps one file, `data/<domain>/records.json`, in canonical JSON. It holds:

- every record, by type and identifier, with its envelope: revision, state, `written_by` and snapshot;
- the counters that assign identifiers;
- the domain's trail: the request log and each event it announced, which the relay reads;
- the listener's place in each publisher's trail, and what the domain still owes;
- the bound request identities, the readiness types, the role holdings and the commit sequence.

A commit takes `records.lock`, compares the whole file with the one the run opened, and renames a new
file over it. `records.guard` names the digest before and after, so the runtime refuses a file
changed outside it. The JSON views beside the store, such as `wallet.json`, are what people read.

This serves one run at a time. Any commit in the domain refuses every other run that opened the
store, and every commit rewrites the whole file.

## The proposal

### One database per subdomain

**Each subdomain keeps its own SQLite database**, `data/<domain>/<subdomain>.db`, such as
`data/web_wallet/identity.db` and `data/web_wallet/wallet.db`. Law M2 holds each workflow to its own
subdomain's record types. So everything a run writes lives in one database, and one transaction
commits it whole:

- the records it changes, with their envelopes;
- its subdomain's counters;
- the request identity it binds;
- its entries in the trail: its request log and the events it announces;
- the listener's place for each of its subdomain's workflows.

**One domain database holds what no run writes**: `data/<domain>/domain.db`, with the role holdings
that `roles assign` and `roles revoke` change, and the readiness types that `activate` sets.

### Generic tables, canonical values

**Every database has the same tables.** A record's fields stay canonical JSON in one column, so a
record type's migration stays data and never changes a table.

| Table | Holds |
|---|---|
| `records` | Type, identifier, fields as canonical JSON, revision, state, `written_by` and snapshot |
| `unique_values` | Each value of a field unique within the service, with its record. Its key enforces uniqueness, and lookup by field (`by:`) reads it |
| `counters` | The next identifier of each type, and of each numbered field within a key |
| `requests` | Each bound request identity, with its run and its plain reply values |
| `trail` | The request log and each announced event, in commit order |
| `listener` | Each workflow's place in each publisher's trail, and what the subdomain owes |
| `commits` | One row per commit: its sequence, and the digest of its canonical change set |

An index on the owner field serves "the caller reaches only their own records".

### The commit

1. The run reads through its scope, as today, and the store notes the revision of each record it read.
2. At commit the store opens a write transaction (`BEGIN IMMEDIATE`), which takes the database's lock.
3. Inside it, the store checks that every revision the run read is still current. A record read
   from a sibling subdomain, such as `web_wallet`'s wallet run reading its user, is checked through an
   attached read of that database.
4. The store writes only the rows that changed, raises their revisions, appends the trail entries and
   the commit row, and commits.
5. A moved revision refuses the commit, and the runtime runs the workflow again, three attempts in
   all, as today.

**The check becomes per record (design 3b §7.1).** Two runs on different records of one subdomain
both commit, where today the second one fails.

### Tamper evidence

**The runtime refuses a database changed outside it**, as `records.guard` does today. Each commit row
holds the digest of its canonical change set, chained to the commit before it. When a process opens a
database, the runtime recomputes one digest over the canonical form of every row. It compares that
digest with the one the last commit recorded. `serve` opens each database once, so it pays this cost
once, at start. The evidence never digests a database's bytes, which SQLite does not keep canonical.

### Identifiers, sequence and the chain

- **Identifiers stay readable** (decision 3): the counters assign `1`, `2` and so on per type, and a
  replay assigns the same.
- **Each subdomain keeps its own commit sequence**, and a run's identity derives from its
  subdomain's sequence.
- **The execution-record chain follows the subdomain** (decision 2): `platform/heads/` keeps one head
  per subdomain, `<domain>.<subdomain>.head`.

### What reads the stores

- **People** read the JSON views, which the runtime rewrites after each commit under the write lock,
  in commit order. They can open any database with `sqlite3`.
- **The relay and the listener** read each subdomain's `trail`.
- **The inspector's store explorer, the web pages and the role holdings** read the databases through
  the runtime's store crate.
- **The Python tools**, such as `run_federation_cases.py` and `check_envelopes.py`, read the
  databases with the standard library's `sqlite3`, so they keep to the standard library.
- **Case fixtures stay JSON.** `RecordStore::begin` loads a canonical JSON starting state into a new
  database, so the run cases and state cases keep their files.

### What stays the same

The component interface (`pgc.record` and its commands), the scope and its ownership rules, every
outcome and refusal, the views, the seed and the evidence's shape all stay. Only the store underneath
changes.

## Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| 1 | Which SQLite does the runtime use? | `rusqlite` with its `bundled` feature. It builds one pinned SQLite version from source, so every machine runs the same engine. It is a declared dependency of `pgc-ri2-execution`. It needs a C compiler, and one network fetch before `Cargo.lock` pins it |
| 2 | Where do the role holdings and the readiness types live? | In `domain.db`. No run writes them, and each belongs to the whole domain |
| 3 | How is a database changed outside the runtime caught? | A digest over every row's canonical form, checked when a process opens the database, plus the chain of change-set digests in `commits` |
| 4 | What happens to a data folder that still holds `records.json`? | The runtime refuses it, and names `--fresh` or `conform.sh --clean`. Everything in `data/` is machine-written, and the seed rebuilds a drive |

## The order of the work

Each step keeps `conform.sh --clean` passing before the next one starts.

1. **The same store, in SQLite.** One database per domain, behind the `RecordStore` interface, with
   the whole-store check kept. This proves the engine alone, since every outcome stays the same.
2. **Split by subdomain.** Each subdomain's database holds its record types' records and
   envelopes, and `domain.db` holds the rest. The domain's trail, sequence, counters and listener stay
   whole in `domain.db`: splitting them changes run identities and the listener's places, so they
   move with the chain and the identifiers, the plan's step 2. A commit attaches every subdomain's
   database to the domain's, so one transaction writes them all.
3. **The per-record revision check**, with attached reads across sibling subdomains.
4. **Indexes**, on unique values and the owner field. Readiness records each type's owner field,
   unique fields and reservation fields in the store's `types` part. Each subdomain's database keeps
   an index row for each value the rules keep unique, so the database itself refuses a commit that
   breaks one, and an indexed `owner` column on each record. Every attempt still loads the whole
   store, so lookups read the index once `serve` keeps each store open and checks its digest once per
   process, with the workers of the plan's step 3.
5. **The readers**: the Python tools, through `tools/lib/stores.py`, and the checks and the web pages,
   through the runtime. `tools/evidence/show_store.py` prints a whole store. Then
   `records.json` and `records.guard` go.

## Done when

- Every store is a SQLite database per subdomain, and no `records.json` remains.
- Two runs on different records of one subdomain both commit.
- A database changed outside the runtime is refused.
- `conform.sh --clean` passes, and a drive starts on the seed.
