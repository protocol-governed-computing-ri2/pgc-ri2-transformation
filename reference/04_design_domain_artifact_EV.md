# EV_ — Event Contract of a Domain Atom

EV_ declares the one fact that a DA reports. Each successful run emits one instance.

## 1. Three records

| Record | What it is | Who writes it |
|---|---|---|
| EV_ contract | The event's name, meaning, and carried values | The designer, once per DA |
| Event instance | One immutable occurrence | The run, on success |
| Delivery record | One delivery or processing attempt | The platform, for each receiver |

Keep these three records separate. A delivery never changes the instance.

## 2. Principles

1. An event reports a fact. It never commands.
2. An event grants no authority. The receiver authorizes its own action.
3. Each DA has one EV_. Each successful run emits exactly one instance (D-77). Reads included.
4. A refused or failed run emits nothing. Its run record keeps the evidence.
5. An instance is immutable. A correction is a new event linked to the old one.
6. Each instance has a global, stable identity.
7. No global order is assumed.

## 3. The EV_ contract

RI-2 calls this contract `DBEV` (D69). It holds only the details specific to the event.

| Field | Holds |
|---|---|
| `event` | The event's name, as a word |
| `meaning` | One sentence: the fact it reports |
| `carries` | Each carried record, as a reference to its object type, with its carried fields in `with` |
| `subject` | The carried record that the fact concerns. Its identity is the partition key (section 7.1) |

The platform declares the envelope once, for every event. EV_ never restates it. The event carries
no version: a change to it arrives in a new snapshot, and the envelope names the snapshot that wrote
each instance (D36).

- **V1: an event that carries a record names its subject.**
- **V2: an event carries only records its workflow changes,** each as a reference to an object type.
- **V3: an event carries only fields its record types declare.**
- **V4: an event never carries a field that an operation erases.**

## 4. The envelope

The platform declares the envelope once, in `PLATFORM_EVIDENCE`'s `event_envelope`. The runtime
adds these fields to every event a log entry announces:

| Group | Fields | Filled from |
|---|---|---|
| Identity | `event_id`, `event` | The digest of the event and its run; the event contract |
| Time | `occurred_at` | The run's commit time |
| Producer | `workflow`, `run`, `snapshot` | The run. Its identity is the digest of its request, the domain's chain head before it and the snapshot, so a replay gives the same identity |
| Causality | `trigger`, `causation_id`, `initiating_actor_id`, `correlation_id` | What started the run: `command`, `event` or `deadline`. For a command, the request causes the event, and the run correlates it. The caller starts it, named by account, or by the digest of the name in a domain with no accounts |
| Integrity | `content_digest` | The digest of what the event carries |

- Each carried record keeps the fields its event names, as they stand at commit. These are the only
  values a log entry holds, and a ledger law keeps personal data out of them.
- An automated chain may have no initiating actor. It must still record an authority basis.
- Timestamps from different machines do not provide a total order. Ordering needs a declared scope
  and sequence.
- `check_envelopes.py` holds every logged event to the declaration.

## 5. Receiving an event

A receiver requires two separate permissions:

| Permission | Given by | When |
|---|---|---|
| Receive this event | The snapshot or federation manifest | Admission |
| Act on it now | The standing policy its TI_ event path names | Each run |

The receiving run records the event's identity, the policy and the decision. RI-2's event path names
the policy in `authorized_by`, and the policy is a row of the receiving domain's constitution (D75).

## 6. Delivery guarantees

The platform gives these guarantees. Domain artifacts declare none of them.

| # | Guarantee | Rule |
|---|---|---|
| E1 | Outbox | The trail entry commits in the same transaction as the run's records. A workflow emits its event exactly when its run commits successfully |
| E2 | At least once | The platform delivers each event at least once. A receiver drops a repeated delivery by event identity, so each event takes effect once |
| E3 | Order per record | Events about one record arrive in commit order within its subdomain. No order exists across records, subdomains, or domains |
| E4 | Bounded failure | The platform retries a failing delivery a bounded number of times, then parks it for the operator. A parked event blocks only later events about its own record (section 7.4) |
| E5 | Retention | The trail keeps an event until every cursor has passed it. Then the record type's retention class applies |

**E1 keeps events and state in step.** A crash between commit and publish loses nothing, and a
refused run announces nothing.

**E2 makes the receiver idempotent.** A retry or replay keeps the event's identity. It is a new
attempt, not a new fact.

**E3 keeps scaling open.** A global order would serialize every subdomain. Order per record is what
a receiver needs to apply changes in sequence.

**E4 keeps one bad event local.** The platform's behavior lane declares the retry bound and where a
parked event goes. Each attempt leaves a delivery record.

**E5 lets a late listener catch up.** A new member of a federation replays from the trail, within
retention.

**How events travel:**
- Inside one domain, the activity trail carries events. Each listener reads it with its own cursor.
- Across domains, events travel under the federation manifest, with the same five guarantees.
- At scale, each subdomain store keeps its own trail, so E1 stays one local commit (slice 4).

## 7. Parallel listening

The platform runs a domain's events in parallel and keeps the order E3 promises. Partitions do
both.

### 7.1 The partition key

- Each EV_ contract that carries records names its `subject`: the carried record the fact is about.
- The platform takes the subject's identity as the instance's partition key.
- An event that carries no record takes its own `event_id` as its key, since no order applies.
- The platform hashes the key into one of a fixed number of partitions. Its behavior lane declares
  the number, and a snapshot fixes it.

### 7.2 One cursor per atom and partition

- The listener keeps one cursor for each listening atom and each partition.
- Within one partition, the listener delivers in commit order. Across partitions, it delivers in
  parallel.
- Two atoms that listen to the same event keep separate cursors. One slow atom delays only itself.

### 7.3 One commit per delivery

A run started by an event commits four things in one transaction:

1. its records;
2. its own trail entry (E1);
3. its delivery record;
4. the advance of its cursor.

A crash before the commit leaves the cursor where it was, so the platform delivers again. The
delivery record's key, the atom and the `event_id`, drops the repeat (E2). Each event takes effect
once, with no separate store of handled events.

### 7.4 A parked event holds its own record

E3 and E4 meet here. When the platform parks an event, it also holds every later event with the
same key on that cursor. Events with other keys flow on. The operator's release of the parked event
releases the ones behind it, in order.

### 7.5 A join or a deadline may settle with no run

A join takes its event only while the carried record stands in a state its `when` lists. A deadline
takes its time event only while the record still stands where it waited. Otherwise the listener
settles the delivery as `not_taken`: a delivery record, the cursor moved on, and no run. A time event
is the scheduler's own entry on the trail, keyed by its record, so it shares the partition of every
event about that record (paper 05, sections 3.3 and 3.4).

### 7.6 One partition is a valid platform

A platform with one partition runs every event in commit order, on one worker. Raising the number
changes no domain artifact and no event's identity. So a domain built on a single node runs on many
nodes unchanged, and slice 4 only raises the number and places the partitions.

## 8. Where each concern lives

| Concern | Lives in |
|---|---|
| Event name, meaning, carried values | EV_ contract |
| Envelope fields | Platform, once |
| The occurrence | Event instance |
| Who may receive | Snapshot or federation manifest |
| Delivery attempts | Delivery records |
| Partition key | EV_ `subject` |
| Partition count, cursors | Platform behavior lane, listener |
| Retry bound, parking, retention | Platform behavior lane |
| Authority to act | Receiver's standing policy |
| Queues, brokers, threads | Runtime |

## 9. What RI-2 holds, and what comes next

| Part | RI-2 holds | Next |
|---|---|---|
| Contract | `DBEV` holds `event`, `meaning`, `subject` and typed `carries`, under laws V1 to V4 (D69) | Nothing |
| One event per DA | Law E1: each workflow announces exactly one event | Nothing |
| Envelope | `PLATFORM_EVIDENCE` declares it. The runtime fills it on every logged event, with carried fields copied at commit. An event a run started by another event names that event as its cause, and keeps its actor and correlation. `check_envelopes.py` checks it (D72, D80) | Nothing |
| Receiving | An event path names its standing policy, a row of its own domain's constitution, under law T3. The runtime records the decision for each run (D75, D80). The federation manifest governs cross-domain subscriptions | Nothing |
| Delivery records | The listener commits one per attempt, with the run's records and its cursor. A repeat drops by its key, a stop at the bound parks the event, and the operator releases it. A join or a deadline that finds its record elsewhere settles as `not_taken` (D78, D79, D83, D85) | Retention, E5 (slice 4) |
| Time events | The platform scheduler raises them into the trail, each in an entry of its own and keyed by its record, and the listener delivers them like events (D85) | Nothing |
| Parallel listening | `subject` names the partition key. The listener keeps one cursor per atom and partition, and `PBLS` declares one partition (D77) | Slice 4 raises the number and places the partitions |

## 10. Invariants

1. One EV_ per DA. One instance per successful run.
2. Instances are immutable and globally identified.
3. Causality is recorded when present and never invented.
4. An event grants no authority.
5. Delivery never changes the instance.
6. Retries and replays keep the event's identity.
7. No global order is assumed. Events about one record arrive in commit order.
8. A workflow emits its event exactly when its run commits successfully.
9. A parked event holds only the later events about its own record. Events about other records
   flow on.
10. A run started by an event commits its records, its trail entry, its delivery record and its
    cursor together.
11. A delivery a join or a deadline does not take still leaves a delivery record.
