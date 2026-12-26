# Design 3d — Transports

This document specifies how a run starts and what it returns. Ingress declares each path
that may start an atomic workflow and how the path fills the workflow's inputs. Egress
declares what each outcome returns to the caller. Transports carry values, and only the state
operations store them.

## 1. Roles

| Artifact | Declares | Kind |
|---|---|---|
| Workflow intent | The input schema, once | `DBWF` |
| Ingress | Each activation path, and how it fills the intent's inputs | `DBTI` |
| Egress | Each outcome's result class, and what the caller receives | `DBTE` |

- Each atomic workflow has exactly one ingress and one egress, and its workflow names both.
- Ingress and egress are contracts. They refer only to declarations, and every binding stays
  outside them.

## 2. Ingress: activation paths

An ingress declares one or more paths. Each path has a name and one trigger: a `command`, an `event`, a
`service` request, a `reply` or a `deadline`. The ingress says how the workflow reads each trigger. The
workflow's grant set says whether the trigger may start it (section 2.6).

- **T1.** An ingress holds at most one command path. Each path fills every required input of the
  intent, and only inputs the intent declares.

### 2.1 Command path

A person or a role asks for the action.

| Field | Holds |
|---|---|
| `operation_identity` | The public name a caller uses |
| `normalization` | How the caller's entries become inputs |

### 2.2 Event path

An event path names the event and the input mappings. A join adds `when`. For a
workflow that advances a waiting record, the input the intent names in `key` supplies the
correlation (section 3.2).

| Field | Holds |
|---|---|
| `event` | The event that starts the run, by identity: one of the domain's own, or one another member publishes |
| `inputs` | For each input, `carried` names a record the event carries. The optional `field` names one carried field. Without `field`, the input takes the record's identity. An input may instead take a fixed text, `value` |
| `when` | The states the carried record must stand in for the path to start a run. Optional (section 3.3) |

Rules:

- **T2. An input comes only from the event's carried values, or from a fixed value the path
  declares.**
- Every mapping is written out. Construction maps an input only where the path names it.
- The listener uses the receiving workflow and the event's identity to apply each event once.

### 2.3 Example

```yaml
declaration:
  paths:
    - path: command
      command:
        operation_identity: coverage.enroll_dependent
        normalization:
          - {input: dependent, from: "the dependent's person id"}
          - {input: guardian, from: "the guardian's person id"}
    - path: event_guardianship_established
      event:
        event: nhc.identity::DBEV_GUARDIANSHIP_ESTABLISHED
        inputs:
          - {input: dependent, carried: child}
          - {input: guardian, carried: guardian}
```

### 2.4 Deadline path

Time starts the run: a record has stayed in one state for a declared time.

| Field | Holds |
|---|---|
| `record` | The record type that waits |
| `state` | The state it waits in, which it can leave |
| `after` | How long it may stay there, in whole seconds |
| `inputs` | For each input, `from: record`: the identity of the record that waited |

- **D1. A deadline path names a state its record type can leave, a positive time, and a workflow
  whose `key` takes that record type.**

### 2.5 Service and reply paths

Another member starts a workflow by a request, a reply or a published event, and never by a command.

- A **service path** takes a request made under one of the domain's own service contracts. It fills each
  input from a field the request carries, or from a fixed value the domain chooses.
- A **reply path** takes one outcome of a request the domain made. Its input is the record the request
  was about.
- The manifest permits each request. The receiver's grant still decides whether the run starts.

### 2.6 Grant set

Each workflow has one grant set, `DEGS_<WORKFLOW>`, in the domain binding lane. It holds one grant for
each path, under the path's name and with the owner's reason. The runtime starts a run only through a
grant, and names it as `<grant set>#<grant>` in the run's record.

A command grant names the people and roles it admits, and the facts the platform must have proved about
the caller. It may name the record type that finds the caller's account, and the records that must
belong to that account. The identification of each actor (`DEID`) proves those facts.

- **T3. Each path has the grant of its name, and both name the same trigger.**
- **U1. Each grant holds exactly one trigger under a name of its own, and a grant set holds at most one
  command grant.**
- **U2. A command grant names only people and roles its domain declares.**
- **U3. A grant's condition is one its own domain's constitution states over the event, for the
  workflow's operation.**
- **G5. A command grant needs the facts its constitution sets for the operation, and each actor it names
  has an identification that proves them.**

The runtime checks a command in this order: the facts proved about the caller, the role, the inputs, the
caller's account, the record's owner, the separations, the rules and the guard. So a caller who only
states a name never learns who holds a role.

```yaml
# web_shop::DEGS_SHIP_ORDER
declaration:
  workflow: web_shop::DBWF_SHIP_ORDER
  grants:
    - grant: command
      command: {actors: [web_shop::DBAC_WAREHOUSE], needs: [controls_the_address]}
      reason: "the warehouse ships by hand, when the shop has not already shipped the order"
    - grant: event_order_picked
      event: {event: web_shop::DBEV_ORDER_PICKED}
      reason: a picked order that is paid for needs nothing more to ship
  refuses_with: Not authorized.
```

## 3. Waiting for other events

Each run is short and ends with one outcome. **A domain that waits keeps the wait as the state of a
record.**

### 3.1 The waiting record

- A record type of the domain holds the wait. Its lifecycle names each waiting state, such as
  `awaiting_payment`.
- The atomic workflow that starts the process creates the record in its first waiting state.
- The record belongs to one subdomain, and one atomic workflow owns each of its transitions.

### 3.2 Correlation

- A run that advances a waiting record names it in `intent.key`, as every run that changes an
  existing record does.
- **C1. An event path into such a workflow fills the key from a record the event carries, of the
  key's type.** The key is the correlation, so the path needs no separate correlation field.
- Within one domain, commit order brings the record before any event about it. When `READ_RECORD`
  finds no record, the step routes `not_found` to the workflow's declared outcome.

### 3.3 Joining several events

A process that waits for several events uses one atomic workflow per event. Each moves the waiting
record one step, and announces an event that carries it.

- The atomic workflow that continues the process listens for each event. Each event path holds
  `when: {carried, in}`: the carried record, and the states that end the wait.
- The listener reads the record's state at delivery. In a listed state, it starts the run. In any
  other, it settles the delivery as `not_taken`, with a delivery record and no run.
- **W2. Every arrival has an answer.** For each state in which the event can find the record, one path
  takes it, or the domain says that a later path starts the workflow, or why the event no longer matters.
  A reply counts only for the latest request. Construction works out the states from the lifecycle.
- **W1. `when` names a record the event carries, a record type the workflow reads or changes, and
  states of that type's lifecycle.** A list of states keeps the join checkable at construction.
- Each event a join waits on names the waiting record as its `subject`, so all of them share one
  partition and arrive in commit order.
- **The lifecycle is the join.** The platform keeps no hidden counter, and every step leaves a run
  record or a delivery record.

### 3.4 Deadlines

- The platform's scheduler alone reads the clock. After each request, it checks each deadline path.
  For each record that has stood in the path's state for its seconds, it raises a time event into
  the trail, in an entry of its own.
- The time that counts is when the record entered the state: the time of the trail entry that last
  changed it.
- A time event's identity is the digest of the record type, the record, the state, that time and the
  seconds. Raising it again finds that identity on the trail and adds nothing.
- The listener delivers a time event to its deadline path like any event, so cursors, parking,
  release and repeats apply unchanged. When the record has moved on, or has left the state and come
  back, the delivery settles as `not_taken`.
- A run a deadline starts records `trigger: deadline`, and names the time event as its `cause`. Its
  own event names the time event as its cause and correlation, and the scheduler as its actor.
- The scheduler accepts a given time in place of the clock, so a test runs without waiting.

### 3.5 Example

An order in `web_shop` passes through `ordered`, `paid`, `picked` and `shipped`. Shipping waits for the
pick, and an order left unpaid for an hour expires.

```yaml
# web_shop::DBTI_SHIP_ORDER
declaration:
  paths:
    - path: event_order_paid
      event:
        event: web_shop::DBEV_ORDER_PAID
        inputs:
          - {input: order, carried: order}
        when:
          carried: order
          in: [picked]
          otherwise:
            - {in: [paid], answer: later_path, reason: "the warehouse has yet to pick the order, and its pick ships it"}
            - {in: [shipped], answer: no_longer_matters, reason: the order has already shipped}

# web_shop::DBTI_EXPIRE_ORDER
declaration:
  paths:
    - path: deadline_order_ordered
      deadline:
        record: web_shop::DPRT_ORDER
        state: ordered
        after: 3600
        inputs:
          - {input: order, from: record}
```

A payment reaches shipping while the order stands paid, so its delivery settles as `not_taken`. A pick
reaches it while the order stands picked, so the order ships at once.

Each question of the domain ledger numbers its own constitution rows: rules from 1,
grants for events and requests from 101, grants for deadlines from 201, delivery terms from 301,
separations from 401, and disclosures from 501. A change that adds a row
leaves every other row's number as it was.

## 4. Egress: outcomes and outputs

| Field | Holds |
|---|---|
| `result_classes` | Each outcome's result class, and the sentence a person sees |
| `normalization` | How each output becomes what the caller receives |

- Every outcome maps to one class: accepted, refused, invalid or unavailable.
- Every outcome is declared. The caller receives a declared outcome or `unavailable`.
- An output may name a record the run created, changed or read.

## 5. Values

- Each input and output is a typed value in the field language.
- A value may reference a record: `{type: reference, of: <record type>}`.
- A reference locates a record. The reader resolves it under its own declared reads.

## 6. The run's path

```text
trigger
      │
  ingress     picks the path, checks its grant in the grant set, fills the intent's inputs
      │
  workflow    runs its steps: component contracts, state operation calls and service requests
      │       state operation calls stage the transitions the intent declares
      │
  commit      records, outcome and event together, in one subdomain
      │
  egress      maps the outcome and outputs for the caller
```

## 7. The execution record

Each run records:

- its run identity, its atomic workflow and its snapshot;
- the path taken, and its `trigger`;
- the initiating actor, the triggering event's identity, or the time event's identity as its
  `cause`;
- the waiting record it correlated, when it correlated one;
- the grant and the decision;
- each step, with each state operation call, the fuel each step used and the fuel the run earned;
- the input digest, the outcome and the transitions committed.

The event's envelope names the run, the snapshot, the actor and the cause.

## 8. Open questions

1. What does a caller receive for a run that the platform queued and has not yet finished?

## 9. Invariants

1. The workflow's intent holds the input schema, and the ingress maps each path onto it.
2. Every path fills every required input, through mappings it writes out.
3. Each path has one grant in its workflow's grant set, and nothing else starts a run.
4. Transports carry values, and only state operations store them.
5. A reference locates a record, and declared reads decide access.
6. Each run records its path and its trigger.
7. Each run ends with one outcome. A wait is the state of a record.
8. Time enters a run only through a time event.
