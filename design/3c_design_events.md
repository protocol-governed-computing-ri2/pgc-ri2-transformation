# Design 3c — Events

This document specifies the event: the one fact an atomic workflow reports when its run commits. It
defines the event's declaration, the envelope the platform adds, the guarantees of delivery, and how the
platform delivers events in parallel while it keeps the order receivers need.

## 1. Three records

| Record | What it is | Who writes it |
|---|---|---|
| Event declaration (`DBEV`) | The event's name, meaning and carried values | The machine, from the designer's answers, once per atomic workflow |
| Event occurrence | One immutable fact | The run, when it commits |
| Delivery record | One attempt to deliver an event to one receiver | The platform, for each receiver |

These three records stay separate. A delivery leaves its event as it was.

## 2. Principles

1. An event reports a fact. A command asks for an action.
2. Each receiver grants its own action, in its own grant set.
3. Each atomic workflow declares one event, and each successful run announces it.
4. A refused or failed run announces nothing, and its execution record keeps the evidence.
5. An event stays as it was announced. A correction is a new event linked to the old one.
6. Each event has a global, stable identity.
7. Order holds per record, and only per record.

## 3. The event declaration

The kind `event` (`DBEV`), in the domain behavior lane, holds only what is specific to the
event.

| Field | Holds |
|---|---|
| `event` | The event's name, as a word |
| `meaning` | One sentence: the fact it reports |
| `carries` | Each carried record, as a reference to its record type, with the fields it carries in `with` |
| `subject` | The carried record the fact concerns. Its identity is the partition key (section 7.1) |
| `published` | Whether other federation members may subscribe to it |

The platform declares the envelope once, for every event, and the declaration leaves it out. A declaration
carries no version: a change to it arrives in a new snapshot, and the envelope names the snapshot
that announced each event.

Four laws hold every event declaration:

- **V1. An event that carries a record names its subject.**
- **V2. An event carries only records its workflow changes,** each as a reference to a record
  type.
- **V3. An event carries only fields its record types declare.**
- **V4. An event carries only fields that stay for the record's whole life.** A field a change
  erases stays in its record (design 3b §11).

## 4. The envelope

The platform declares the envelope once, in its evidence store (`PBED`). The runtime adds these fields
to every event:

| Group | Fields | Filled from |
|---|---|---|
| Identity | `event_id`, `event` | The digest of the event and its run; the event declaration |
| Time | `occurred_at` | The run's commit time |
| Producer | `workflow`, `run`, `snapshot` | The run. The run's identity is the digest of its request, the domain's chain head before it and the snapshot, so a replay gives the same identity |
| Causality | `trigger`, `causation_id`, `initiating_actor_id`, `correlation_id` | What started the run. For a command, the request causes the event and the run correlates it. The actor is named by account, or by the digest of the name in a domain without accounts |
| Integrity | `content_digest` | The digest of what the event carries |

- Each carried record keeps the fields its event names, as they stand at commit. These are the only
  business values an event holds.
- An automated chain may have no initiating actor, and still records its authority basis.
- Timestamps from different machines give no total order. An order needs a declared scope and
  sequence.

## 5. Receiving an event

A receiver needs two separate permissions.

| Permission | Given by | When |
|---|---|---|
| Receive this event | The domain's snapshot, or the manifest for an event from another member | Admission |
| Act on it now | The grant in the receiver's grant set that names the event | Each run |

The receiving run records the event's identity, the grant and the decision. The grant set belongs to
the receiving domain.

## 6. Delivery guarantees

The platform gives five guarantees. Domain artifacts declare none of them, and rely on all of them.

| Guarantee | Rule |
|---|---|
| **Outbox** | The event commits in the same transaction as the run's records. A workflow announces its event exactly when its run commits |
| **At least once** | The platform delivers each event at least once. A receiver drops a repeated delivery by event identity, so each event takes effect once |
| **Order per record** | Events about one record arrive in commit order. Across records, subdomains and domains, events arrive in any order |
| **Bounded failure** | The platform retries a failing delivery a bounded number of times, then parks it for the operator. A parked event holds back only later events about its own record |
| **Retention** | The trail keeps an event until every cursor has passed it. The record type's retention class applies after that |

**The outbox keeps events and records in step.** A crash between commit and publication loses
nothing, and a refused run announces nothing.

**At least once makes the receiver idempotent.** A retry or a replay keeps the event's identity: a
new attempt at the same fact.

**Order per record keeps scaling open.** A global order would serialize every subdomain. Order per
record is what a receiver needs to apply changes in sequence.

**Bounded failure keeps one bad event local.** The platform's delivery declaration (`PBDY`) states the retry bound
and where a parked event goes. Each attempt leaves a delivery record.

**Retention lets a late listener catch up.** A new federation member replays from the trail, within
retention.

How events travel:

- Each subdomain's store keeps its own trail, so the outbox stays one local commit.
- The domain keeps one more trail of its own, for what the platform writes beside the runs: time
  events and relayed entries.
- The domain's request log is its trails taken together. Each trail keeps its commit order, and no
  order holds between two trails.
- Inside a domain, each listener reads every trail, with a cursor of its own into each.
- Between members, the relay reads each trail of the publisher, and copies each subscribed event into
  the subscriber's own trail, under the manifest, with the same five guarantees.

## 7. Parallel listening

The platform delivers a domain's events in parallel, and keeps the order per record. Partitions do
both.

### 7.1 The partition key

- Each event that carries records names its `subject`: the carried record the fact
  concerns.
- The platform takes the subject's identity as the event's partition key.
- An event that carries no record takes its own `event_id` as its key, since no order applies.
- The platform hashes the key into one of a fixed number of partitions. Its delivery declaration states
  the number, and a snapshot fixes it.

### 7.2 One cursor per atomic workflow, partition and trail

- The listener keeps one cursor for each listening atomic workflow, each partition and each trail it
  reads. An event one subdomain announces can start a workflow in another, so the listening
  workflow's subdomain keeps the cursor into the announcing subdomain's trail.
- Within one partition, the listener delivers in commit order. Across partitions, it delivers in
  parallel.
- An atomic workflow with several start paths still has one cursor. The listener reads the trail in order,
  and takes each event for whichever path it reaches. So no path moves the cursor past another path's event.
- Two atomic workflows that listen to the same event keep separate cursors, so a slow one delays
  only itself.

### 7.3 One commit per delivery

A run an event starts commits four things in one transaction:

1. its records;
2. its own event (the outbox);
3. its delivery record;
4. the advance of its cursor.

A crash before the commit leaves the cursor where it was, so the platform delivers again. The
delivery record's key, the atomic workflow and the `event_id`, drops the repeat. Each event takes
effect once, with the delivery records as the only store of handled events.

### 7.4 A parked event holds its own record

When the platform parks an event, it also holds every later event with the same key on that cursor.
Events with other keys flow on. The operator's release of the parked event releases the ones behind
it, in order.

### 7.5 A join or a deadline may settle without a run

A join takes its event only while the carried record stands in a state its `when` lists. For each other
state the event can find, the domain says which path acts later, or why the event no longer matters (law
W2). A deadline
takes its time event only while the record still stands where it waited. Otherwise the listener
settles the delivery as `not_taken`: it writes a delivery record, moves the cursor on, and starts no
run. A time event is the scheduler's own entry on the trail, keyed by its record, so it shares the
partition of every event about that record (design 3d §3).

### 7.6 One partition is a valid platform

A platform with one partition delivers every event in commit order, on one worker. Raising the number
changes no domain artifact and no event's identity. A domain built on one node therefore runs on many
nodes unchanged: the platform raises the number and places the partitions.

## 8. Where each concern lives

| Concern | Lives in |
|---|---|
| Event name, meaning and carried values | The event declaration |
| Envelope fields | The platform's evidence store, once |
| The occurrence | The trail |
| Who may receive it | The domain's snapshot, or the manifest |
| Delivery attempts | Delivery records |
| Partition key | The event declaration's `subject` |
| Partition count, retry bound and parking | The platform's delivery declaration |
| Cursors | The runtime's listener |
| Authority to act | The grant in the receiver's grant set |
| Queues, brokers and threads | The runtime |

## 9. Invariants

1. Each atomic workflow declares one event, and each successful run announces it.
2. An event stays as it was announced, and its identity is global.
3. Causality is recorded when present, and only as it happened.
4. Each receiver's own grant set grants its action.
5. A delivery leaves its event as it was.
6. Retries and replays keep the event's identity.
7. Events about one record arrive in commit order.
8. A workflow announces its event exactly when its run commits.
9. A parked event holds back only the later events about its own record.
10. A run an event starts commits its records, its event, its delivery record and its cursor
    together.
11. A delivery that a join or a deadline does not take still leaves a delivery record.
12. An event carries only fields that stay for the record's whole life.
13. No workflow starts itself again through events, requests and replies alone. Every circle passes
    through a deadline or a person (law W3).
