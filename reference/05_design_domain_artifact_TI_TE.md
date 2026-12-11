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
| `deadline` | The record type, the state and how long the record has stayed in it |
| `authorized_by` | The standing policy that authorizes the action |
| `inputs` | For each input, `record` for the record's identity |

## 3. Waiting for other events

An atom never blocks. Each run is short and ends with one outcome. A domain that waits keeps the
wait as the state of a record.

### 3.1 The waiting record

- A record type of the domain holds the wait. Its lifecycle names each waiting state, such as
  `awaiting_payment`.
- The atom that starts the process creates the record in its first waiting state.
- The record belongs to one subdomain (M2), and one atom owns each of its transitions.

### 3.2 Correlation

- An event path's `correlate` names the waiting record type and the carried value that holds the
  record's identity.
- The run reads that record and changes it along a transition its lifecycle declares.
- Construction refuses a `correlate` whose carried value is not a reference to that record type.
- An event may arrive before its record exists, since E3 orders events only per record. The run
  then ends `unavailable`, and the platform retries it within the E4 bound.

### 3.3 Joining several events

A process that waits for several events uses one atom per event. Each atom moves the waiting record
one step.

- Each such atom announces its own event, which carries the waiting record (E1).
- The atom that continues the process takes that event only `when` the carried record has reached
  the state that ends the wait. The path reads the record under the atom's declared reads.
- The lifecycle is the join. The platform keeps no hidden counter, and every step leaves a run
  record.

### 3.4 Deadlines

- The platform scheduler raises a time event when a record has stayed in a state for the time a
  deadline path declares.
- The time event's identity is the record, the state and the moment the record entered it. A replay
  keeps that identity, so the deadline takes effect once.
- The run reads the record. When the record has already moved on, the run ends with an outcome that
  changes nothing.
- Components never read a clock. Time enters a run only through a time event.

### 3.5 Example

An order waits for its payment and its stock, and cancels itself after seven days unpaid.

```yaml
# shop::DBTI_RECORD_PAYMENT
declaration:
  paths:
    - event:
        event: payments::DBEV_PAYMENT_SETTLED
        authorized_by: {constitution: shop::DPCN_SHOP, requirement: SH-1}
        correlate: {record: shop::DPOT_ORDER, by: order}
        inputs:
          - {input: order, carried: order}
          - {input: amount, carried: payment, field: amount}

# shop::DBTI_SHIP_ORDER
declaration:
  paths:
    - event:
        event: shop::DBEV_ORDER_UPDATED
        authorized_by: {constitution: shop::DPCN_SHOP, requirement: SH-2}
        when: 'order.state == "paid_and_in_stock"'
        inputs:
          - {input: order, carried: order}

# shop::DBTI_CANCEL_UNPAID
declaration:
  paths:
    - deadline:
        record: shop::DPOT_ORDER
        state: awaiting_payment
        after: P7D
        authorized_by: {constitution: shop::DPCN_SHOP, requirement: SH-3}
        inputs:
          - {input: order, from: record}
```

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
| Correlation and `when` | None | Slice 2c, on the event path |
| Deadline path | None | Slice 2c, raised by the platform scheduler |
| Run record | `trigger`, `command` or `event`, and for an event its `cause` (D80) | Slice 2c: `deadline` |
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
