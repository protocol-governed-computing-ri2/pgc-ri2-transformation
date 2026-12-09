# EV_ — Event Contract of a Domain Atom

EV_ declares the one fact a DA reports. Each successful run emits one instance of it.

## 1. Three records

| Record | What it is | Who writes it |
|---|---|---|
| EV_ contract | The event's name, meaning and carried values | The designer, once per DA |
| Event instance | One occurrence, immutable | The run, on success |
| Delivery record | One delivery or processing attempt | The platform, per receiver |

Keep the three apart. A delivery never changes the instance.

## 2. Principles

1. An event reports a fact. It never commands.
2. An event grants no authority. The receiver authorizes its own action.
3. Each DA has one EV_. Each successful run emits exactly one instance (D-77). Reads included.
4. A refused or failed run emits nothing. Its run record keeps the evidence.
5. An instance is immutable. A correction is a new event linked to the old one.
6. Each instance has a global, stable identity.
7. No global order is assumed.

## 3. The EV_ contract

RI-2's `DBEV` today. The contract holds only what is specific to the event.

| Field | Holds |
|---|---|
| `event` | The event's name, as a word |
| `meaning` | One sentence: the fact it reports. New |
| `carries` | Each carried value, typed in the field language. A value may reference a State Atom |
| `version` | The contract version. New |

The platform declares the envelope once, for every event. EV_ never restates it.

## 4. The envelope

The platform adds these to every instance:

| Group | Fields |
|---|---|
| Identity | `event_id`, `event` (the contract), `version` |
| Time | `occurred_at`, `recorded_at` |
| Producer | the DA, its run, its snapshot |
| Causality | `correlation_id`, `causation_event_id`, `initiating_command_id`, `initiating_actor_id` |
| Integrity | `content_digest` |
| Evidence | references to the run record and the authorization decision |

- Causality fields are set only when they apply. They are never invented.
- An automated chain may have no initiating actor. Its authority basis is still recorded.
- Timestamps from different machines give no total order. Order needs a declared scope and sequence.

## 5. Receiving an event

A receiver needs two separate permissions:

| Permission | Given by | When |
|---|---|---|
| Receive this event | The snapshot or federation manifest | Admission |
| Act on it now | The standing policy its TI_ event path names | Each run |

The receiving run records the event's identity, the policy and the decision.

## 6. Delivery guarantees

The platform gives these guarantees. Domain artifacts declare none of them.

| # | Guarantee | Rule |
|---|---|---|
| E1 | Outbox | The trail entry commits in the same transaction as the run's records. An event exists exactly when its run committed |
| E2 | At least once | The platform delivers each event at least once. A receiver drops a repeat by event identity, so each event takes effect once |
| E3 | Order per record | Events about one record arrive in commit order within its subdomain. No order holds across records, subdomains or domains |
| E4 | Bounded failure | The platform retries a failing delivery a bounded number of times, then parks it for the operator. A parked event never blocks the events behind it |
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

## 7. Where each concern lives

| Concern | Lives in |
|---|---|
| Event name, meaning, carried values | EV_ contract |
| Envelope fields | Platform, once |
| The occurrence | Event instance |
| Who may receive | Snapshot or federation manifest |
| Delivery attempts | Delivery records |
| Retry bound, parking, retention | Platform behavior lane |
| Authority to act | Receiver's standing policy |
| Queues, brokers, threads | Runtime |

## 8. RI-2 today and the change

| Part | Today | Change |
|---|---|---|
| Contract | `DBEV`: `event`, `carries` | Add `meaning` and `version` |
| Carried values | `carries` holds a record as plain text, such as `eth_account: {holds: text}` | Each carried record names its type, as a reference field does (S8): `{holds: reference, of: <DPOT>}` |
| One event per DA | D-77 decides it. `address_book` has none; one `book_library` DA has three | A law enforces it; redesign the two domains |
| Envelope | Partly in the run record and activity trail | Platform declares it; trail entries carry it |
| Receiving | None | TI_ event paths (paper 05) |
| Delivery records | None | Listener cursor and delivery records |

## 9. Invariants

1. One EV_ per DA. One instance per successful run.
2. Instances are immutable and globally identified.
3. Causality is recorded when present and never invented.
4. An event grants no authority.
5. Delivery never changes the instance.
6. Retries and replays keep the event's identity.
7. No global order is assumed. Events about one record arrive in commit order.
8. An event exists exactly when its run committed.
9. A parked event never blocks the events behind it.
