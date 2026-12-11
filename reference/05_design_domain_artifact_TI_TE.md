# TI_ and TE_ — Transport Ingress and Egress of a Domain Atom

TI_ declares how a run starts. TE_ declares what a run returns. Neither persists data.

## 1. Roles

| Artifact | Declares | RI-2 kind |
|---|---|---|
| WF_ intent | The input schema, once | `DBWF` |
| TI_ | Each activation path, and how it fills the intent's inputs | `DBTI` |
| TE_ | Each outcome's result class, and what the caller receives | `DBTE` |

- Each DA has exactly one TI_ and one TE_. Its workflow names both.
- TI_ and TE_ are contractual. They reference nothing operational (rule GO-5).

## 2. TI_ — activation paths

A TI_ declares one or more paths. Each path holds one `command`, one `event` or one `deadline`, and a
TI_ holds at most one command path (law T1). Each path fills every required input of the intent, and
names no input the intent lacks (T1).

### 2.1 Command path

An actor asks for the action. RI-2's ingress holds it as `paths[].command` (D73).

| Field | Holds |
|---|---|
| `operation_identity` | The public name a caller uses |
| `authorization` | The actor rule, its refusal message, and the caller's account and owned records |
| `normalization` | How each entry the caller sent becomes an input |

### 2.2 Event path

Another DA's event starts the run. RI-2 starts runs from `event`, `authorized_by` and `inputs` (D75,
D78). Slice 2c adds `correlate` and `when`.

| Field | Holds |
|---|---|
| `event` | The event that starts the run |
| `authorized_by` | The standing policy that authorizes the action: a constitution of the run's own domain, and the requirement of the row that authorizes this operation on this event (law T3) |
| `inputs` | For each input, `carried`, a record the event carries, and optionally `field`, one of the fields the event carries with it. Without `field`, the input takes the record's identity (law T2) |
| `correlate` | The waiting record the run advances, and the carried value that holds its identity. Optional (section 3.2) |
| `when` | A condition the path holds the event to before it starts a run. Optional (section 3.3) |

Rules:

- Every required input is mapped, and no input the intent lacks. Construction refuses a gap (T1).
- An input comes only from what the event carries (T2).
- No mapping is inferred from matching names.
- The event grants no authority. `authorized_by` does.
- The run processes each event once, by event identity.

### 2.3 Example

```yaml
declaration:
  paths:
    - command:
        operation_identity: coverage.enroll_dependent
        authorization: {when: 'actor.name == "clerk"', refuses_with: "Only a clerk may enroll."}
        normalization:
          - {input: dependent, from: "the dependent's person id"}
          - {input: guardian, from: "the guardian's person id"}
    - event:
        event: nhc.identity::DBEV_GUARDIANSHIP_ESTABLISHED
        authorized_by: {constitution: nhc.coverage::DPCN_COVERAGE, requirement: NC-4}
        inputs:
          - {input: dependent, carried: child}
          - {input: guardian, carried: guardian}
```

### 2.4 Deadline path

Time starts the run. A record has stayed in one state for a declared time.

| Field | Holds |
|---|---|
| `record` | The record type that waits |
| `state` | The state it waits in, which it can leave |
| `after` | How long it may stay there, in whole seconds |
| `authorized_by` | The standing policy that authorizes the action |
| `inputs` | For each input, `from: record`, the identity of the record that waited |

Law D1 holds a deadline path to a state of its record type's lifecycle that is not final, a time
above none, and a workflow whose `key` takes that record type.

## 3. Waiting for other events

An atom never blocks. Each run is short and ends with one outcome. A domain that waits keeps the
wait as the state of a record.

### 3.1 The waiting record

- A record type of the domain holds the wait. Its lifecycle names each waiting state, such as
  `awaiting_payment`.
- The atom that starts the process creates the record in its first waiting state.
- The record belongs to one subdomain (M2), and one atom owns each of its transitions.

### 3.2 Correlation

- A run that advances a waiting record names it in `intent.key`, as every run that changes an
  existing record does (K10).
- An event path into such a workflow fills the key from a record the event carries, of the key's
  type, never from a field. Law C1 states it. The key is the correlation, so the path needs no
  `correlate` field.
- Within one domain the trail's commit order means an event never arrives before its record. A
  missing record ends in the workflow's own `finds` outcome.

### 3.3 Joining several events

A process that waits for several events uses one atom per event. Each atom moves the waiting record
one step, and announces an event that carries it (E1).

- The atom that continues the process listens for each of those events. Each event path holds
  `when: {carried, in}`: the carried record, and the states that end the wait.
- The listener reads the record's state from the store at delivery. In a listed state, it starts the
  run. In any other, it settles the delivery as `not_taken`, with a delivery record and no run.
- Law W1 holds `when` to a record the event carries, a record type the workflow reads or changes,
  and states of that type's lifecycle. A list of states, not a condition, keeps the join checkable
  at construction.
- Each event a join waits on names the waiting record as its `subject`, so all of them share one
  partition and arrive in commit order.
- The lifecycle is the join. The platform keeps no hidden counter, and every step leaves a run
  record or a delivery record.

### 3.4 Deadlines

- The platform scheduler is the only part that reads the clock. After each request, it looks at
  each deadline path. For each record that has stood in the path's state for its seconds, it raises
  a time event into the trail, in an entry of its own.
- The time that matters is when the record entered the state: the time of the trail entry that last
  changed it.
- A time event's identity is the digest of the record type, the record, the state, that time and
  the seconds. Raising it again finds that identity on the trail and adds nothing.
- The listener delivers a time event to its deadline path like any event, so cursors, parking,
  release and repeats apply unchanged. When the record has moved on, or left the state and come
  back, the delivery settles as `not_taken`.
- A run a deadline starts records `trigger: deadline`, and names the time event as its `cause`.
  Its own events name the time event as their cause and correlation, and `scheduler` as their actor.
- `deliver --now <time>` gives the scheduler a time, so a test needs no waiting.

### 3.5 Example

`web_shop` sells units. A unit carries its order's stage: on shelf, ordered, paid, picked, shipped.
Shipping waits for the pick, and an order left unpaid for an hour cancels itself.

```yaml
# web_shop::DBTI_SHIP_ORDER
declaration:
  paths:
    - command: ...
    - event:
        event: web_shop::DBEV_ORDER_PAID
        authorized_by: {constitution: web_shop::DPCN_WEB_SHOP, requirement: WS-4}
        inputs:
          - {input: unit, carried: unit}
        when: {carried: unit, in: [picked]}
    - event:
        event: web_shop::DBEV_ORDER_PICKED
        authorized_by: {constitution: web_shop::DPCN_WEB_SHOP, requirement: WS-5}
        inputs:
          - {input: unit, carried: unit}
        when: {carried: unit, in: [picked]}

# web_shop::DBTI_CANCEL_ORDER
declaration:
  paths:
    - command: ...
    - deadline:
        record: web_shop::DPOT_UNIT
        state: ordered
        after: 3600
        authorized_by: {constitution: web_shop::DPCN_WEB_SHOP, requirement: WS-6}
        inputs:
          - {input: unit, from: record}
```

The constitution's row `WS-6` authorizes `cancel_order` `on_deadline: {record: unit, state:
ordered}`. A payment reaches shipping while the unit stands paid, so its delivery is `not_taken`. A
pick reaches it while the unit stands picked, so the unit ships at once.

## 4. TE_ — outcomes and outputs

| Field | Holds |
|---|---|
| `result_classes` | Each outcome's result class, and the sentence a person sees |
| `normalization` | How each output becomes what the caller receives |

- Every outcome maps to a class: accepted, refused, invalid or unavailable.
- Missing data never implies an outcome.
- An output may reference a State Atom the run created or changed.

## 5. Values

- Each input and output is a typed value in the field language.
- A value may be a reference to a State Atom: `{type: reference, of: <record type>}`.
- A reference grants no access. The reader resolves it under its own declared reads.

## 6. The run's path

```
command, event or deadline
      │
     TI_   picks the path, authorizes, fills the intent's inputs
      │
     WF_   runs its steps; each step calls a CC_, realized by a CT_ or CS_
      │    CS_ steps make the transitions the intent declares
      │
     TE_   maps the outcome and outputs
      │
     EV_   one instance on success (D-77)
```

## 7. Run record

Each run records:

- its run identity, its DA and its snapshot;
- the path taken;
- the initiating actor, the triggering event's identity, or the time event's identity;
- the waiting record it correlated, when it correlated one;
- the authority basis and its decision;
- the input digest, the outcome and the transitions made.

RI-2's run record holds these for a command and for an event: its `trigger` names the path, a run an
event started names that event as its `cause`, and the standing policy's decision is among its rules.
The log's event envelope names the run, the snapshot, the actor and the cause (D72, D73, D80). Slice
2c adds the correlated record and the time event.

## 8. What RI-2 holds, and what comes next

| Part | RI-2 holds | Next |
|---|---|---|
| Input schema | WF_ intent (D60), with record inputs typed as references and `intent.key` (D70) | Nothing |
| Command path | `paths[].command`: the public name, authorization and normalization (D73) | Nothing |
| Event path | `event`, `authorized_by` and `inputs`, under laws T1 to T3. The runtime's listener starts a run on each delivery (D75, D78) | Nothing |
| Correlation | The key, under law C1 (D82) | Nothing |
| Join | `when: {carried, in}` on the event path, under law W1 (D83) | A move from one of several states, for a join over either order of two steps |
| Deadline path | `deadline`, under laws D1 and T3, raised by the platform scheduler (D84, D85) | Nothing |
| Run record | `trigger`, `command`, `event` or `deadline`, and for the last two its `cause` (D80, D85) | Nothing |
| TE_ | Result classes and normalization | Nothing |
| Deferred outcome | None | Waits for asynchronous runs |

## 9. Invariants

1. The WF_ intent holds the input schema. TI_ only maps paths onto it.
2. Every path fills every required input. No mapping is inferred.
3. Each path names who authorizes the action.
4. TI_ and TE_ never persist data.
5. A reference grants no access.
6. Each run records its path and its trigger.
7. An atom never blocks. A wait is the state of a record.
8. Time enters a run only through a time event.
