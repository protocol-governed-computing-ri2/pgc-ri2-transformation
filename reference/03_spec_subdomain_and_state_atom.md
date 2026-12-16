# Subdomain and State Atom Specification

This paper specifies the PGC architecture's state level: the subdomain, which owns state, and the
State Atom, the unit of persistent data. It builds on RI-2's object and link types and lists the
changes that RI-2 needs.

## Contents

1. Terms
2. The subdomain
3. Subdomain laws
4. The State Atom
5. Reads and projections
6. Transports and State Atoms
7. Storage and concurrency
8. Promotion to a domain
9. Worked example: web_wallet
10. RI-2 changes
11. Open questions
12. Invariants

---

## 1. Terms

| Term | Meaning |
|---|---|
| Subdomain | A bounded context inside a domain. It owns record types |
| Record type | An object type (`DPOT`) or a link type (`DPLT`) |
| State Atom | One record of a record type |
| Transition | One lifecycle change of a record type, taken by one operation (`by`) |
| Owning atom | The atom whose workflow takes a transition |
| Declared read | A record type an atom reads, listed in its intent |
| Projection | A record type that copies another subdomain's or domain's facts. It is never authoritative |

**A PGC subdomain covers both halves of the domain-driven design pair.** It addresses one part of
the business problem, as a DDD subdomain does. It also owns the model and records for that part,
as a DDD bounded context does. PGC uses one name for both roles.

## 2. The subdomain

### 2.1 Declaration

A new kind declares each subdomain: `subdomain`, code `DPSD`, in the domain policy lane. Because
it is definitional, object types, link types, and workflows may reference it (rule GO-5).

| Field | Required | Holds |
|---|---|---|
| `subdomain` | Yes | Its name, as a word |
| `purpose` | Yes | One sentence: the business it covers |
| `terms` | No | Its vocabulary: each term and what it means |
| `provenance` | Yes | The ledger answers it came from |

### 2.2 Membership

Each member names its one subdomain in a `subdomain` field:

- each object type;
- each link type;
- each workflow.

A child names its parent, so GO-5 holds and a subdomain never lists its members. The inspector lists
each subdomain's members.

### 2.3 Default

When ledger answer B-7 is empty, the generator supplies one subdomain named after the domain. WebWallet explicitly names two subdomains, Identity and Wallet.

## 3. Subdomain laws

| Law | Rule | Checked by |
|---|---|---|
| M1 | Each object type, link type and workflow names exactly one subdomain of its own domain | The kind contracts |
| M2 | A workflow's `affects` names only record types of its own subdomain | The workflow contract |
| M3 | A link type's two ends are object types of the link's own subdomain | The link type contract |
| M4 | Each transition's `by` names an operation whose workflow is in the record type's subdomain | The object type contract |
| M5 | A workflow declares every record type it reads through `affects` or `reads` | The workflow contract, then the runtime |
| M6 | A term has one meaning in its subdomain | The subdomain contract |

**M2 makes the subdomain a transaction boundary.** A run writes only its own subdomain's types, so each
commit stays inside one subdomain.

**M3 prevents cross-subdomain cascades.** A link may be removed or refused at either end. If the
ends belonged to different subdomains, a run in one subdomain would change the other. Use a reference
field for a relation across subdomains (section 4.3).

**M4 ties write authority to ownership.** One atom owns each transition, and it belongs to the
record type's subdomain.

## 4. The State Atom

### 4.1 Definition

A State Atom is one record of a declared record type. The record type gives it:

- its fields and their types;
- its identity rule: assigned, a keyed address, or a list of fields;
- its uniqueness rules;
- its lifecycle: states, initial states, final states and transitions.

The laws S1 to S4 and S7 keep judging the record type unchanged.

### 4.2 Identity

A State Atom's identity combines its record type's identity with its own identifying value:

```
<namespace>::<CODE>_<NAME>/<record id>
nhc.identity::DPOT_PERSON/8f21c0…
```

- The identity is independent of storage, region and provider.
- The identity stays stable across revisions.
- An address grants no access.

### 4.3 References

A field may hold a reference to a State Atom of a named record type:

```
user: {type: reference, of: web_wallet::DPOT_USER}
```

- A reference may point into another subdomain or another domain.
- A reference never cascades. When its target goes, the reference stays and names a gone record.
- Integrity across subdomains is eventual. The owning atom learns of the change through an event.

### 4.4 Revision and history

- Each committed change gives the State Atom a new revision number.
- The run record already holds each change and its authority. History consists of the current record and
  the run records.
- A record type declares whether its store keeps only the current revision or every revision.
  `append_only_log` keeps every revision. `mutable_record` keeps the current one.

### 4.5 Runtime envelope

Each stored State Atom carries:

| Field | Holds |
|---|---|
| `identity` | Its State Atom identity |
| `type` | Its record type identity |
| `revision` | Its revision number |
| `state` | Its lifecycle state |
| `written_by` | The workflow and run that wrote this revision |
| `snapshot` | The snapshot that run executed under |

Payload references for large objects, retention classes and resolvers wait for a domain that needs
them.

## 5. Reads and projections

| Reader and source | Mechanism |
|---|---|
| Same subdomain | A declared read |
| Another subdomain, same domain | A declared read. The inspector lists it as a dependency |
| Another domain | A projection only |

**Every read is declared.** The runtime lets a workflow read types it changes under `affects` and additional types it lists in `reads`. It refuses other reads.

**A projection is a record type of the reading subdomain.** It declares:

- `projects`: the events that feed it;
- `freshness`: the bound within which it may lag its source.

An event-driven atom of the reading subdomain keeps it. A projection is never authoritative, and no
atom outside its subdomain writes it. A consent projection follows the stale-consent policy in the
architecture paper.

**Watch the declared reads.** When most atoms read most record types of other subdomains, the subdomains
are cut wrong. Merge or recut them.

## 6. Transports and State Atoms

- An input or output is a typed value.
- A value may be a reference to a State Atom (section 4.3).
- TI_ never persists. TE_ never persists.
- An atom persists only through a transition its intent declares in `affects`.

## 7. Storage and concurrency

### 7.1 Storage

- A subdomain owns logical record types, not stores.
- The platform maps each subdomain to a store class: `mutable_record`, `append_only_log` or `registry`.
- Several subdomains may share one physical store. A run still commits in one subdomain, by M2.
- Replicas, indexes and projections never transfer ownership.

### 7.2 The problem

Many runs execute at once. Two runs may read the same State Atom, decide, and write it. Without a
rule, the second write can lose the first as a lost update. The platform keeps each State Atom
coherent while it runs atoms in parallel through three layers. The first layer guarantees
correctness. The other two improve efficiency.

### 7.3 Layer 1: the revision check at commit

- A run records the revision of every State Atom that it reads.
- At commit, the store verifies that each revision is still current and writes the new
  revisions in the same transaction.
- When any revision has moved on, the store refuses the commit. The platform runs the atom again,
  from its inputs, on the current records.
- A retry is safe for the run's own records, because a run changes no record before it commits.
- A step that changes the outside world acts during the run. The platform's intents-and-receipts
  log reconciles it after a crash. A retry of such a run must not repeat the change, and section 11
  asks how the platform ensures that.
- A retry is bounded. A run that loses every retry ends `unavailable`, and its run record says why.

M2 keeps the check local: a run commits in one subdomain, so one store checks every revision in one
transaction.

### 7.4 Layer 2: one writer per key

- The platform routes each run to a partition by a key, before the run starts. Paper 04, section 7
  uses the same partitions for events.
- For a run that changes an existing State Atom, the key is that atom's identity, read from the
  input the intent names in `key`. That input holds a reference to the atom's record type (laws I1
  and K10, D70).
- Within one partition, runs execute in arrival order. Across partitions, they execute in parallel.
- Runs on one State Atom therefore never contend, and layer 1 rarely refuses.
- The intent's `affects` and `reads` tell the platform each run's write and read sets before it
  starts (section 5). No run discovers its keys while it runs.

### 7.5 Layer 3: a lease, as a hint

- A run that changes several State Atoms across partitions may take a lease on each: a mark that
  other runs wait behind, for a bounded time.
- The lease's length comes from the fuel the run earned and the platform's measured rate, in fuel
  per millisecond (section 7.7).
- When the lease lapses, the next run may start. Layer 1 still decides which commit holds.
- A lease only saves wasted work under contention. Correctness never rests on it, since a run can
  outlast its lease.

### 7.6 Creating and deleting a State Atom

- A create is idempotent by its request's key. A repeated request finds the State Atom it already
  made, and returns it.
- A rule that a value is unique across State Atoms, such as one account per email address, makes
  that value a key. The platform routes every create with that value to one partition, so two
  creates of the same value meet in order.
- A delete is idempotent by the State Atom's identity. A second delete finds nothing to change.

### 7.7 Earned fuel

- A run earns its fuel from the data it is handed. Each atom's binding declares three costs:
  `base`, `per_record` and `per_byte` (law B1, D88).
- A run starts with `base`, plus `per_byte` for each byte of its request. Each store reply adds
  `per_record` for each record and `per_byte` for each byte it hands back. The node's ceiling caps
  the total.
- Fuel counts executed instructions, not time. The costs therefore mean the same on every machine.
- A loop that calls no host function earns nothing, and stops at what it started with.
- The component check measures the costs. It runs each input set again three times: with each
  listed record handed back eight times, with each input eight times as long, and with each text
  the store hands back eight times as long. The build takes each rate as the steepest rise the
  measuring runs show, as though that rate alone paid for it. The base is the dearest run the check measured (D89).
- A store larger than any the check measured hands back more records, and so earns more fuel. No
  margin is needed, and a run that exhausts its credit is a defect.
- A platform's rate, in fuel per millisecond, gives a run's expected time, which sets a lease and a
  scheduler's estimates. The rate differs by machine, so slice 4 measures it on each node.
- Each run record keeps the fuel each step used and the fuel it earned. The inspector reports, per
  binding, its costs, the runs, the median, 95th percentile and maximum fuel, and the peak: the
  most any run used of the fuel it earned (`PBRO_PROFILE`, D74). The same
  evidence gives the same profile on any machine.

## 8. Promotion to a domain

A subdomain becomes a domain when it needs its own owner, release cycle, regulator or placement.

1. The subdomain's artifacts move into a new domain's ledger.
2. The new domain's genesis maps each old identity to its new one.
3. Declared reads into the promoted subdomain become projections.
4. Events between the subdomains become federation events under a manifest.

The state model is unchanged. M2 and M3 already kept the subdomain's commits and links to itself.

## 9. Worked example: web_wallet

web_wallet is built as two subdomains. `CR_0` builds the identity subdomain, and `CR_1` adds the
wallet subdomain on it.

| Subdomain | Record types | Atoms |
|---|---|---|
| identity | user, email fingerprint, issued handle, claims, holds handle | register new user, accept user, reject user, forget user, list users |
| wallet | eth account | create wallet |

**How the cut shows:**

- An Ethereum account names its user through a field, `user: {type: reference, of: web_wallet::DPOT_USER}`.
  No link crosses the cut, as M3 requires.
- `user` is unique within the service. That keeps "a user holds at most one account".
- Create wallet declares `reads: [web_wallet::DPOT_USER]`, to check that the user is accepted.
- Forget user erases names and email and moves the User to `forgotten`. The account reference still identifies that record.

**What this example proves:**

- M3 forces a cross-subdomain relation into a reference.
- Uniqueness replaces the link's cardinality.
- The Wallet workflow declares its read separately from its subscription to `USER_ACCEPTED`. Rule `WW-101` authorizes the event path.

## 10. What RI-2 holds, and what comes next

| Change | Where | Holds |
|---|---|---|
| Kind `subdomain` (`DPSD`), definitional | `PPKV`, kind contract `PPKC_SUBDOMAIN` | Yes |
| `subdomain` field on object types, link types and workflows | Their kind contracts | Yes |
| Laws M1 to M6, with planted defects | The kind contracts' conditions; each domain's defects files | Yes |
| `reads` in the intent | `PPKC_WORKFLOW`; the runtime's read grant | Yes |
| Reference field type, and record inputs typed as references (I1) | The field language; `PPKC_WORKFLOW` | Yes |
| `intent.key`, the input that names the changed atom (K10) | `PPKC_WORKFLOW` | Yes |
| A ledger question for subdomains, with a one-subdomain default | Domain ledger template | Yes |
| Generator writes subdomains, `subdomain` fields, typed inputs and keys | `ledger_to_models.py`, `ledger_to_behavior.py` | Yes |
| Inspector lists subdomains, members and cross-subdomain reads | The atom view: `PBRO_OPERATIONS` and the Atoms page | Yes |
| State Atom envelope fields, with the run's identity | The record store's `envelopes` | Yes |
| Earned fuel per component (B1) | `PPKC_DOMAIN_EXECUTION_RUNTIME_BINDING`; the runtime | Yes |
| Fuel profile per binding | `PBRO_PROFILE` and the inspector's Profile page | Yes |
| Projection fields `projects` and `freshness` | `PPKC_OBJECT_TYPE` | Slice 3 |
| Revision check at commit | The record store and the runtime | Slice 4 |
| Partition routing by key | The runtime's scheduler, from `key`, `affects` and `reads` | Slice 4 |
| Bounded reads and a measured fuel rate | The store door; each node | Slice 4 |

The proving case is web_wallet, built as two subdomains (section 9). The other domains stay one
subdomain each.

## 11. Open questions

1. Is a reference to another domain's State Atom checked at all, or only carried?
2. Does a projection's freshness bound live on the projection or on each reading atom?
3. Should `registry` become the class for records that keep every revision, apart from logs?
4. Does a subdomain's `terms` replace the domain's T-1 terms, or add to them?
5. How does a run that changed the outside world retry after a refused commit? Two candidates: the
   platform holds the change until the commit, which works only when no later step routes on the
   change's outcome; or the change carries the run's intent key, and the outside place drops a
   repeat.

## 12. Invariants

1. Each object type, link type and workflow belongs to exactly one subdomain.
2. A run writes only its own subdomain's record types.
3. A link's ends sit in its own subdomain.
4. One atom owns each transition, and it belongs to the record type's subdomain.
5. Every read is declared.
6. Across domains, a subdomain reads only its own projections.
7. A reference never cascades.
8. A State Atom's identity is independent of its storage.
9. Egress never persists.
10. Storage choices never move ownership.
11. A commit holds only when every revision its run read is still current.
12. Runs on one key execute in order. Runs on different keys may execute in parallel.
13. Correctness never rests on a lease.
