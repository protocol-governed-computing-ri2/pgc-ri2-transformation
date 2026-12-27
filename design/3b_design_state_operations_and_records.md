# Design 3b — State Operations and Records

This document specifies how PGC stores business facts. It defines the record and the eight platform
state operations that alone read and change records, and it states how one run's changes commit
together, how concurrent runs stay correct, how a lost reply is recovered, and how a record is
retired or erased.

## 1. The design in one example

When WebWallet registers a user, it creates a user, reserves the email address through a unique
fingerprint, issues a handle, and links both to the user. A successful registration leaves five
records. A failed registration leaves none of them.

An atomic workflow and a state operation share this work.

- **The atomic workflow** `REGISTER_NEW_USER` carries the business capability. It decides whether
  registration may proceed, and which records and links the business requires.
- **The state operation** `CREATE_RECORD` checks and stages the creation of one record, under the
  authority of the calling atomic workflow.

Registration calls `CREATE_RECORD` five times. The platform commits all five records together with
the registration's outcome and event. A later acceptance runs as a separate transaction.

**Only state operations change stored records, and the run decides which changes commit together.**

## 2. Records

A **record type** declares one kind of record: its fields and their types, its identity rule, its
uniqueness rules, and its lifecycle of states, initial states, final states and moves (`DPRT`). A
**relation type** declares how records of two record types connect (`DPRL`). One subdomain owns each.

**A record type marks its protected fields.** Each one carries a class in the domain's own words, such
as `names` or `contact_details`. A field that names a person, or that a workflow erases, always carries
one. Nobody learns a protected value except through a disclosure in the domain's constitution.

A **record** is one stored instance of a record type, such as the user `U17`. A caller may see only
some of its fields. A storage binding may spread one record over several physical structures, and
the record keeps one identity.

The same record serves many business decisions. Registration, acceptance and forgetting each have
their own purpose, and all three use the same user record type and the same state operations
throughout the record's life.

### 2.1 Identity

A record's identity joins its record type's identity with its own identifying value:

```text
<namespace>::<CODE>_<NAME>/<record id>
nhc.identity::DPRT_PERSON/8f21c0…
```

- The identity stays the same wherever the record is stored: any store, region or provider.
- The identity stays the same across every revision.
- An identity locates a record. Access comes from a declared read.

### 2.2 Revision and history

- Each committed change gives the record a new revision number.
- The execution record holds each change and its authority. A record's history is its current revision
  together with the execution records that changed it.
- A record type declares whether its store keeps only the current revision (`mutable_record`) or
  every revision (`append_only_log`).

### 2.3 The record's envelope

Each stored record carries:

| Field | Holds |
|---|---|
| `identity` | Its record identity |
| `type` | Its record type's identity |
| `revision` | Its revision number |
| `state` | Its lifecycle state |
| `written_by` | The atomic workflow and run that wrote this revision |
| `snapshot` | The snapshot that run executed under |

## 3. The eight state operations

The platform defines one set of eight state operations, kind `state_operation`, code `PBSW`, in the
platform behavior lane. Every platform profile references the same eight. A profile may restrict
their use and select storage bindings that meet their contracts. Domains and subdomains use them as
defined.

**Each state operation has one definition, and runs many times at once.** Many runs may call
`UPDATE_RECORD` at the same moment, on different records, record types and domains. The platform may
distribute those runs, and each keeps the workflow's contract.

### 3.1 Record types, in a release

A record type decides which records can exist. Only the release process calls these four, under
explicit administrative authority, and only to establish what a sealed snapshot declares.

| State operation | Input | Result |
|---|---|---|
| `CREATE_RECORD_TYPE` | A record type the snapshot seals | Establishes the record type in the store, at its first revision |
| `READ_RECORD_TYPE` | A record type identity and revision | Returns the record type as the store holds it |
| `UPDATE_RECORD_TYPE` | The current revision and the sealed successor | Establishes the successor, and migrates every record, once the change proves safe |
| `DELETE_RECORD_TYPE` | The revision to retire, and the authority to retire it | Retires the record type once no dependency and no retention rule holds it |

**The snapshot is the authority for every record type.** These four state operations bring the store
in line with what construction sealed. A record type changes in a governed change, a new release
seals it, and the release process then calls `UPDATE_RECORD_TYPE`. The store keeps every
definition needed to interpret existing records and old evidence.

**The platform makes the safe changes, and refuses any other** (law S14). A safe change is one that
every stored record already meets: a new optional field, a field that becomes optional, or a new
state. Each new optional field takes its empty value in every record: empty text, or `false` for a yes
or no value. Each migrated record gains one revision. Construction compares each record type with the
release before it. It refuses a change that drops a field, changes a field's type, makes a field
required or drops a state a record may stand in. `UPDATE_RECORD_TYPE` checks the store itself at
activation. `DELETE_RECORD_TYPE` retires a type once no record of it remains.

**Only a successor release changes a record type.** The store records the release that established
each type. A release changes or retires the type only when that release lies on its own chain of
seals. An older release therefore cannot migrate a store back.

### 3.2 Records, in a run

Atomic workflows call these four during a run. Each result is provisional until the run's
transaction commits.

| State operation | Input | Result |
|---|---|---|
| `CREATE_RECORD` | The record type, typed values, and any identity the record type requires | Stages a new record and returns its identity |
| `READ_RECORD` | A record identity or an authorized selection, and the fields wanted | Returns the permitted view, and records what the read depended on |
| `UPDATE_RECORD` | A record identity, the expected revision, the declared transition and typed values | Stages the permitted change |
| `DELETE_RECORD` | A record identity, the expected revision and the declared removal | Stages the record's removal from active use, under its lifecycle |

A **selection** lets a workflow such as `LIST_USERS` read a governed set of records. Its contract
bounds the selection, the visible fields and the size of the result. A selection reads records, and
grants no wider access to the store.

A create may return an identity that a later call in the same run uses. Other runs see none of the
staged records. When the transaction aborts, the returned identity names nothing.

## 4. Who does what

Three decisions govern a change of state. The atomic workflow decides what the business action
requires. Policy decides whether the actor and the workflow may take that action. The state operation
enforces the permitted operation on the actual record.

| Responsibility | Where it belongs |
|---|---|
| Define the eight state operations and their observable behavior | The platform |
| Constrain their use and the execution guarantees | The platform profile |
| Declare record types, business rules, permissions and retention | The domain |
| Own record types, and bound what commits together | The subdomain |
| Decide a business outcome and request its declared transitions | The atomic workflow |
| Check and stage each read and change | The state operation |
| Coordinate commit, conflict detection, recovery and event publication | The platform's runtime |
| Map records onto physical storage | The platform's storage binding |

`ACCEPT_USER` and `REJECT_USER` both change `stage` and `grounds`. Each owns a different transition
out of `awaiting_review`, and both call `UPDATE_RECORD`. The state operation checks that the calling
workflow owns the transition it requests. The decision whether the user deserves acceptance stays
with the atomic workflow and its reviewer.

**The platform enforces this division where execution meets storage.** Components receive no handle
to the business store. A transform may compute a proposed change, and a side effect acts outside the run. Each durable change passes through a state operation, which alone holds
the storage binding. The platform keeps its own evidence, delivery records and recovery data apart
from business records, and access to them confers no right to change a business record.

## 5. Calling a state operation

**A step names its state operation, its record type and where each value comes from.** The step's
outcomes route through the same `on` list a component step uses:

```yaml
- state: platform::PBSW_UPDATE_RECORD
  record_type: web_contacts::DPRT_CONTACT
  guard:
    - {field: current_email, equals: caller}
  inputs:
    - {input: current_email, from: request, field: current_email}
  on:
    - {outcome: updated, next: {end: contact_email_changed}}
    - {outcome: duplicate, next: {end: refused_email_already_registered}}
```

A guard lists alternatives, and the step passes when one holds. An alternative tests the caller's
name (`caller_is`), a field that names a person against the caller (`field` and `equals: caller`), or
the record's lifecycle state (`in_state`). A create has no record to test, so its guard tests the
caller, or compares the caller with a value the step stores. It answers before the search for a value in
use, so a stranger learns nothing about a value that is not theirs. A guard on a selection tests only
the caller. An update may name the fields it `erases`. A read names the fields it shows
in `visible`, and a selection names `at_most`, the most records it returns, in the order they were
created. A selection may also name `states`, the lifecycle states it lists, and `when_none`, what it
lists when given no filter value. A query that names `answers` returns only whether a record
matches, under that name. Construction checks each step
against rules S1 to S13 of the kind definition `PPKD_ATOMIC_WORKFLOW`.

**A run returns one public response.** The egress names the outputs a caller sees. The runtime
takes them from the step that ended the run, and every client shows that response and nothing
else.

An atomic workflow calls a state operation as a step of its run. The platform binds each call to the
run's transaction, so every call commits with the run or with none of it.

### 5.1 Requests, results and events

| Contract | Role |
|---|---|
| Ingress | The typed inputs the state operation accepts |
| Egress | The result or refusal it returns to its caller |
| Event | Announced by the atomic workflow once its run commits |

A request asks for work. A result tells the caller how that call went. An event reports a fact that
has become true. A provisional result stays inside the run, because another workflow acting on it
could act on a record that a rollback removes.

A state operation call is one step of the run, and the execution record holds it as a step. The atomic
workflow announces its own event once, on success, including after a successful read. A refused or
failed run announces nothing. A change to a record type runs in its own release transaction, with
its own evidence.

### 5.2 Authority and inputs

The caller supplies the operation, the target and the typed values. The platform supplies the
trusted context of the admitted run.

| The caller supplies | The platform establishes or verifies |
|---|---|
| The state operation and the record type | The calling atomic workflow, its admitted release and the platform profile |
| A record identity, a selection or proposed values | The grant, and the permitted records and fields |
| The requested transition and the expected revision | The declared transition, the current state and the record type's constraints |
| References to earlier results in the run | The transaction, the request identity and the causal history |

The runtime refuses an unknown state operation, a missing declaration, an unpermitted field and a
mismatched record type. The runtime takes the caller's privileges from the trusted context alone. A
record identity in the payload names a target, and the declared reads and transitions decide access.

## 6. One run, one transaction

A run may call several state operations, repeat one, and mix reads with changes. All of its changes
stay inside one subdomain and commit together. The runtime coordinates the transaction, and the set
of state operations stays at eight.

### 6.1 Registration

Each row runs in the same transaction.

| Step | State operation | Record staged | Result used later |
|---|---|---|---|
| 1 | `CREATE_RECORD` | User, in `awaiting_review` | The user's identity |
| 2 | `CREATE_RECORD` | Email fingerprint | The fingerprint's identity |
| 3 | `CREATE_RECORD` | Issued handle | The handle's identity |
| 4 | `CREATE_RECORD` | Claims link | Joins the user to the fingerprint |
| 5 | `CREATE_RECORD` | Holds-handle link | Joins the user to the handle |

Before commit, the runtime checks that each decision still holds against the current state. It
enforces uniqueness, link integrity and every other declared constraint. When step 5 fails, the
platform discards steps 1 to 4 as well. A refusal leaves its evidence, and leaves no registration
event and no reserved fingerprint.

On success, the runtime commits the five records, the event in the trail and the request's outcome
together. Only then does it acknowledge the registration or deliver the event. A listener may then
start another run, under its own authority.

### 6.2 What the platform guarantees

| Property | The platform's obligation |
|---|---|
| Atomicity | Commit every change and its success evidence together, or discard the whole proposed change |
| Consistency | Enforce record type, lifecycle, uniqueness, link and declared business constraints at commit |
| Isolation | Stop concurrent decisions from committing incompatible results, including decisions that rest on a record being absent |
| Durability | Recover acknowledged results, committed records and pending event deliveries after a crash |

**A storage binding proves it meets these obligations for the declared transaction.** Construction
refuses a binding that cannot commit a run's changes together. The platform commits each run as one
transaction.

A process that spans subdomains takes separate authorized runs. A later failure leaves the earlier
commits in place. Where the business needs a reversal, the design declares a compensating action
and its authority.

### 6.3 How a run ends

Every trigger occurrence reaches exactly one of five endings.

| Ending | Meaning | Records changed | Event | A repeat of the request |
|---|---|---|---|---|
| **Refused start** | The caller lacks the authority, or no path fits | None | None | Is judged again |
| **Does not apply** | The guard is false | None | None | Is judged again |
| **Declined** | The workflow decided no | None | None | Is judged again |
| **Failed** | The run could not finish | None | None | Is tried again |
| **Committed** | The workflow decided, and the changes hold | All it staged, which may be none | One | Gets the same outcome |

- **Each ending leaves a record.** An execution record names the trigger, the grant, the release, the
  ending and the reason. A trigger that does not apply leaves a delivery record.
- **An event or a deadline counts as handled once it reaches an ending other than failed.** A delivery
  that keeps failing parks (design 3c §6).
- **An uncertain outcome is a committed outcome.** It moves the record to a state that says so, and
  the next workflow starts from that state.
- **A run that caused an outside change ends committed, or leaves an open item.** Section 8 gives
  the rule.

## 7. Concurrency

Many runs execute at once. Two runs may read the same record, decide, and write it, and the second
write could silently replace the first. The platform keeps every record correct while it runs work
in parallel, through three layers. The first guarantees correctness. The other two save wasted work.

### 7.1 Layer 1: the revision check at commit

- A run records the revision of every record it reads, through `READ_RECORD`.
- At commit, the store verifies that each of those revisions is still current, and writes the new
  revisions in the same transaction.
- When any revision has moved on, the store refuses the commit. The platform runs the atomic workflow
  again, from its inputs, against the current records.
- A retry is safe for the run's own records, because a run changes no record before it commits.
- A retry is bounded. A run that loses every retry ends `unavailable`, and its execution record says why.

**Each subdomain keeps what its runs write in a database of its own,** `data/<domain>/<subdomain>.db`:
its record types' records, envelopes and counters, and its own trail, commit sequence, request
bindings, listener part and `owed`. `domain.db` keeps what no run writes: the readiness types, the
release marker, the role holdings, and the domain's own trail, where the platform writes time events
and relayed entries. Each database records its own commits and the digest of its part of the store,
and the runtime refuses a database whose tables no longer give that digest. A run commits in its
workflow's subdomain, so it writes one database, and two runs in different subdomains never wait for
each other.

RI-2 takes the lock of each database a commit writes. It also takes the lock of each other
subdomain's database the run read from, in one order, so two commits never wait on each other's
locks. When another run committed to one of those databases since this run opened the store, the
store checks only what this run read or changed there:

- each record it read or changed, and every record of a type it read whole, as a list does;
- the records whose field holds a value it looked up, as a uniqueness check or an account lookup does;
- the counter of each type it created, and the binding of its request identity;
- the trail, when it read it, and every other part of the store it read or changed.

When none of these moved, the run's changes go on top of the other run's, and the merged store must
keep every declared rule. When one moved, the store refuses the commit. A run takes three attempts in
all. The last attempt holds its subdomain's lock from its start through its commit, so no other commit
in the subdomain slips in, and a run that lost twice, as creates of one type do when many arrive at
once, commits on its third. A run whose attempts all lose commits nothing, and its record names no
run. Two runs on different records of one subdomain therefore both commit, and two runs on one
record commit one after the other.

**An attempt opens its store once.** Readiness, the request identity lookup and every step read the
same opened store. The commit's revision check therefore covers the lookup too, so two requests
under one identity commit at most once. The binding keeps the response's plain values, such as an
identifier or an answer, and never a record's content.

**The commit is the truth.** A run that does not commit shows nothing it staged. The runtime checks
the evidence folder before the run starts. It writes the views under the subdomain's lock, in commit
order. A view that fails to write leaves the commit in place, and the next run writes it again. A
run's identity comes from its interaction, the snapshot, its subdomain and the subdomain's commit
sequence, so no clock enters it.

**Each subdomain's execution records form one chain, in commit order** (D52, D157). A run that writes
publishes its execution record under the subdomain's lock, right after its commit, and the record names
the subdomain's record before it in `previous`. The commit also carries the record's determinative
part as the subdomain's `owed`. A commit that replaces `owed` first publishes what the last commit
still owes, when the chain lacks it, and so does each start. So a process that stops between its
commit and its record loses none. The operating system holds each lock for its process, and lets it
go when the process ends.

Law M2 keeps the check local: a run commits in one subdomain, so one store checks every revision in
one transaction.

**Committed runs behave as if they took turns.** Write $S$ for the records of one subdomain, $R_r$ for
the facts run $r$ relied on, and $W_r$ for its changes. Run $r$ commits only when each fact in $R_r$
has the same value in the current $S$ as it had when $r$ read it. Then:

$$
S_{n+1} = S_n \oplus W_r
$$

The run would have read the same facts and made the same decision at that very moment. So the commit
order is an order in which the runs could have taken turns. The argument rests on three premises:

1. The platform checks the facts and applies the changes as one indivisible act.
2. The remembered facts include every absence and every list.
3. A run decides from its remembered facts and its captured inputs alone.

### 7.2 Layer 2: one writer per key

- The platform routes each run to a partition by a key, before the run starts. Events use the same
  partitions (design 3c).
- For a run that changes an existing record, the key is that record's identity, read from the input
  the intent names in `key`.
- Within one partition, runs execute in arrival order. Across partitions, they execute in parallel.
- Runs on one record therefore wait for each other, and layer 1 rarely refuses.
- The intent's `affects` and `reads` give the platform each run's write and read sets before it
  starts.

### 7.3 Layer 3: a lease, as a hint

- A run that changes records in several partitions may take a lease on each: a mark that other runs
  wait behind for a bounded time.
- The lease's length comes from the fuel the run earned and the platform's measured rate in fuel per
  millisecond (section 12).
- When the lease lapses, the next run may start, and layer 1 still decides which commit holds.
- **A lease saves wasted work, and layer 1 alone decides correctness.** A run may outlast its lease.

### 7.4 Creates, deletes and uniqueness

- A create is idempotent by its request's identity. A repeated request finds the record it already
  made, and returns it.
- A rule that a value is unique across records, such as one account per email address, makes that
  value a key. The platform routes every create with that value to one partition, so two creates of
  the same value meet in order.
- A delete is idempotent by the record's identity. A second delete finds the record already
  removed, and changes nothing.
- A record type may declare one reservation across several fields. A value held in any of them is
  unavailable to every other record, in any of them. A field may declare a normalization, such as
  lower case and trimmed. The platform stores and compares the field in that form, and a guard
  compares the caller in that form too.
- Ingress checks each entry against its declared type before any rule runs. The store checks each
  stored value against its sealed type at commit.

### 7.5 Two reviewers decide the same case

Two reviewers read user `U17` at revision 6, in `awaiting_review`. One accepts and the other
rejects.

1. Both runs call `READ_RECORD`, and receive revision 6.
2. Each calls `UPDATE_RECORD` with its own transition and expected revision 6.
3. The acceptance commits first. `U17` moves to revision 7, in `accepted`.
4. The rejection's commit finds revision 7, and the store refuses it. The platform runs `REJECT_USER`
   again, which finds `U17` outside `awaiting_review` and ends refused.

The losing run leaves the winning decision and its grounds as they are. The revision check and the
change form one indivisible commit decision, and a retry decides again against the current state.

### 7.6 Two registrations claim the same email address

Both runs may find no matching fingerprint. No record exists yet, so there is no revision to
compare. The platform enforces uniqueness at commit, so only one registration succeeds, and the
loser discards all its changes.

The same principle covers any decision that rests on a collection, a count or the absence of a
link. The binding protects the condition the decision depends on, as well as the records the run
writes.

## 8. Retries and outside effects

The runtime ties a stable **request identity** to the caller, the operation and the original input.

- A retry after a lost acknowledgement recovers the committed outcome. The change and the event
  happen once.
- Reusing a request identity with different input fails.
- A new attempt after a conflict checks its inputs and its authority again.

An effect outside the platform, such as sending a notice, needs its own rules for delivery and
duplicates. Where possible, a listener performs it from the committed event, after the commit. A
rollback cannot recall an outside effect.

**One run decides, and another acts outside** (law X2). A workflow that changes an outside system rests
on no record. One run commits the decision, and its event starts the run that acts.

- The platform settles a run's identity before its first attempt. The key of each outside change comes
  from that identity, so every attempt uses one key.
- The door writes to the platform's **effect journal** what it asked the outside world to do, and the
  receipt it got. After a crash, the platform reconciles the journal with the outside world.
- A change that is unsafe to repeat names an **uncertain outcome** (law X1). The run ends there when
  nobody can confirm the change.

**A request identity lasts 30 days.** The platform counts from the moment it first binds the identity.
After that it refuses a repeat, and it never runs a late repeat as a new request.

## 9. Asynchronous execution and recovery

Each run is one transaction. The platform may queue a whole request before its run starts, and
queues whole requests, so each run's changes stay together and the registration guarantee
holds.

| What the caller has heard | What the platform recovers |
|---|---|
| No acknowledgement | The caller may retry with the same request identity. The runtime finds any commit that already happened |
| Accepted for processing | The platform recorded the request durably, with enough context to resume it. The outcome is pending |
| Completed | The committed records, the outcome and the event survive a restart |

A volatile cache holds only work the platform can rebuild or safely ask for again. A resumed run
checks again that it still has authority to act.

## 10. Storage

- A subdomain owns record types. The platform's storage binding owns the stores.
- The platform maps each subdomain to a store class: `mutable_record` or `append_only_log`.
- Several subdomains may share one physical store, and each run still commits in one subdomain. RI-2
  gives each subdomain that keeps record types a SQLite database of its own (section 7.1).
- Replicas, indexes and projections copy records, and ownership stays with the subdomain.
- A replacement storage binding gives the same outcomes for the same requests, including conflicts,
  refusals and recovery.

## 11. Lifecycle: delete, archive, restore, erase

| Intent | Meaning | State operation |
|---|---|---|
| Delete | Remove a record from active use, under its lifecycle | `DELETE_RECORD` |
| Archive | Keep a record for restricted historical access | `UPDATE_RECORD`, to an archived state |
| Restore | Return an eligible record to active use, after validation | `UPDATE_RECORD`, from the archived state |
| Erase | Remove named fields for good, within the declared retention boundary | `UPDATE_RECORD`, with the fields to erase |

The record type and the policy say which of these intents each transition may carry.

**A final state may keep its record.** A change deletes its record only when it says `deleted`. A shipped
order stays on record, and a cancelled one frees its unit: the record type lists, in `held_in`, the
states in which a record holds its unique value.

**Erasure is declared before it happens.** The atomic workflow lists, in its intent's `affects`, the
fields its change erases. The
field is optional, because a record must stay valid without it. `UPDATE_RECORD` drops each erased
field and moves the record to its new state in the same transaction.

web_contacts' `FORGET_CONTACT` moves a contact to `forgotten` and erases every personal detail. The
record keeps its identity, so a late report still finds it.

**Events carry only fields that stay for the record's whole life.** The trail keeps every event, and
the relay copies events into other members' trails. So each erasable value stays in its own record.

A local commit erases the record's fields in its own store. Copies in indexes, replicas, caches,
backups, derived data and outside processors complete later, and each needs its own evidence. The
platform tells apart a committed local erasure from verified completion everywhere. Holds and
retention rules govern when each step may proceed.

## 12. Earned fuel

A run's steps execute as WebAssembly components, and each one runs on fuel: a count of executed
instructions.

- **A run earns its fuel from the data it is handed.** Each component's binding declares three
  costs: `base`, `per_record` and `per_byte`.
- A run starts with `base`, plus `per_byte` for each byte of its request. Each state operation reply
  adds `per_record` for each record and `per_byte` for each byte it hands back. The node's ceiling
  caps the total.
- Fuel counts instructions, so the costs mean the same on every machine.
- A loop that calls no state operation earns nothing more, and stops at what it started with.
- The component check measures the costs. It runs each input set three more times: with each listed
  record handed back eight times, with each input eight times as long, and with each returned text
  eight times as long. Each rate is the steepest rise the measuring runs show. The base is the
  dearest run measured.
- A larger store hands back more records, and so earns more fuel. A run that exhausts its credit is
  a defect.
- A platform's rate, in fuel per millisecond, gives a run's expected time, which sets a lease and
  the scheduler's estimates. Each node measures its own rate.
- Each execution record keeps the fuel each step used and the fuel the run earned. The inspector reports,
  per binding, its costs and the median, 95th percentile and maximum fuel, and the peak share of
  earned fuel any run used. The same evidence gives the same profile on any machine.

## 13. Readiness

A deployment is ready with zero records. Before it accepts any request, the platform verifies the
eight state operations, the sealed record types, the required indexes, the storage bindings, the
authorization rules and the recovery facilities. The release process calls `CREATE_RECORD_TYPE` for
each sealed record type the store lacks.

In RI-2 the release runs `ready` once, before the first request. It calls `CREATE_RECORD_TYPE`,
`UPDATE_RECORD_TYPE` or `DELETE_RECORD_TYPE` for each record type that differs from the snapshot.
A run refuses a store that holds a record type as another release declared it. It refuses a store
that has no record type established. The runtime refuses before any step, so an unready store
changes nothing.

The first registration follows the same path as every later one. A missing record type or binding
blocks readiness, and the release process alone repairs it.

## 14. Observable cases

Each case names the platform profile, the domain snapshot, the workflow, the request and the
transaction in its evidence.

| Case | Required observation |
|---|---|
| Two domains under different profiles | Both reference the same eight state operations. Each enforces its own permissions |
| A component tries to write a record directly | The runtime refuses, and records the attempt |
| A registration requests a record type change | The platform refuses it before the record type changes |
| A deployment with zero records | Readiness succeeds with complete declarations, and the first registration takes the normal path |
| Failure after staging the fourth registration record | No record, reserved value or event of the registration remains |
| Two reviewers decide the same user at once | At most one decision commits, and the stored stage and grounds belong to that decision |
| Two registrations use the same email address | At most one fingerprint and one complete registration commit |
| A successful list | The caller sees only permitted fields. The run announces one event and changes no record |
| A crash after commit and before acknowledgement | A retry recovers the original outcome. The event stays available for delivery, and the registration happens once |
| A crash after acknowledging queued work | The platform recovers the pending request and runs it under valid authority |
| Failure during a local erasure | The record stays as it was, and the run reports no completed erasure |
| A replacement storage binding | The same requests give the same outcomes, including conflicts, refusals and recovery |

**The decisive test is one business decision kept across several record operations.** When
registration can leave a partial user, or announce an event for a failed transaction, the design
fails, even if every state operation did its own part correctly.

## 15. Open questions

1. Should `registry` become a store class for records that keep every revision, apart from logs?

## 16. Invariants

1. Only `CREATE_RECORD`, `UPDATE_RECORD` and `DELETE_RECORD` change records.
2. Only the release process changes record types, and only to establish what a sealed snapshot
   declares.
3. Every platform profile references the same eight state operations.
4. A state operation stages a change only for the atomic workflow that owns the transition.
5. Each run's changes stay in one subdomain and commit together, with its outcome and its event.
6. A record's identity stays the same across stores and revisions.
7. A commit holds only when every revision its run read is still current.
8. Runs on one key execute in order. Runs on different keys may execute in parallel.
9. Correctness rests on the revision check alone, and a lease only saves work.
10. A repeated request returns the committed outcome, and the change happens once.
11. Events carry only fields that stay for the record's whole life.
12. Components reach records only through state operations.
