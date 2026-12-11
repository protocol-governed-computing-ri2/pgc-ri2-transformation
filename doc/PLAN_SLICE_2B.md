# Plan — Slice 2b: the listener

Working plan. Delete it when slice 2b closes.

Slice 2b makes one atom's event start another atom in the same domain. Slice 2a fixed the event's
shape, the envelope and the grammar of an event path. Slice 2b adds the authority, the listener,
delivery records and parking. Paper 04 §5 to §7 and paper 05 §2.2 and §7 give the design.

## 1. What holds today

| Part | Today |
|---|---|
| Outbox (E1) | The runtime commits a run's records and its log entry, with the enveloped events, in one write of `records.json` |
| Event path | `paths[].event` with `event` and `inputs`, under laws T1 and T2. Construction admits it, and nothing runs it |
| Envelope | `causation_id`, `initiating_actor_id` and `correlation_id` exist, and a command run fills them |
| Run record | `trigger: command` on every execution record |
| Standing policy | None. A domain constitution holds one enforcement row per rule, `<DPCN>#<requirement>` |
| Platform answers | The platform ledger asks nothing about delivery, retries, parking or partitions |

## 2. Decisions

| # | Decision |
|---|---|
| 2b-1 | **A standing policy is a row of the receiving domain's constitution.** The row names the workflow it authorizes and the event it authorizes it on. It may hold a condition over the event's carried values. The event path's `authorized_by` names the row as `<DPCN>#<requirement>`. Law T3: the row exists, and it authorizes this workflow on this event |
| 2b-2 | **The domain ledger asks a new question, O-6 `listens`.** Its fields: `operation`, `event`, `inputs` (each input's `carried` and optional `field`), and the policy's `holds` and `reason`. The generators write the event path and the constitution row from it. Nobody infers a mapping from names |
| 2b-3 | **The platform ledger asks three new questions, C15 Event delivery.** C15-1 asks for the partition count, with one option for now: one. C15-2 asks how many attempts a delivery gets before it parks. C15-3 asks who releases a parked event: the operator. They seed a new platform behavior kind, `PBLS`, the listener |
| 2b-4 | **The listener runs inside the runtime, after each commit.** The platform scheduler drains the domain's trail once a run commits. It keeps one cursor per listening atom and partition, in the store. A `deliver` binary drains the same way on demand, for replay and for the operator |
| 2b-5 | **One commit per delivery.** A run started by an event commits its records, its trail entry, its delivery record and its cursor in one store write. The delivery key, the atom and the `event_id`, drops a repeat (E2) |
| 2b-6 | **A declared outcome completes a delivery, a refusal included.** Only a stop, such as a closure failure or a spent budget, counts as a failed attempt. The run record holds the policy's decision either way |
| 2b-7 | **Parking holds only its own record's later events (E4, paper 04 §7.4).** After the last attempt, the listener parks the event. Later events with the same partition key wait behind it on that cursor, and other keys flow on. `deliver --release <event_id>` lets the operator release it, and the events behind it follow in order |
| 2b-8 | **The run record names each authority.** An event run's execution record holds `trigger: event`, the causing `event_id`, the policy row and its decision. Its envelope copies `initiating_actor_id` and `correlation_id` from the causing event, and sets `causation_id` to its `event_id` |

## 3. The proving case

web_wallet carries the proving case. When the identity subdomain accepts a user, the wallet subdomain
creates that user's wallet. `register_new_user` keeps the user's public key on the user record,
`user accepted` carries it, and `create_wallet` listens for that event. One change request, web_wallet's
CR_2, makes these changes and also answers web_wallet's event meanings.

The run cases and the regression prove:

- the chain runs end to end, from one command;
- a replay from an empty data folder gives the same records, the same events and the same identities;
- a duplicate delivery changes nothing, and its delivery record says so;
- a delivery that stops retries, parks after the last attempt, holds only its own record's later
  events, and the operator's release delivers them in order;
- each run record names its trigger, the causing event and the policy that authorized it.

## 4. Steps

| Step | Work | Repositories |
|---|---|---|
| 1 | Contracts. `PPKC_TRANSPORT_INGRESS` gains `authorized_by` on an event path. The domain constitution row gains `authorizes`. Law T3 lands in both readers, with planted defects | platforms, transformation, construction |
| 2 | Domain ledger. Question O-6 `listens`, its model view and its ledger laws. `ledger_to_policy.py` writes the row, and `ledger_to_behavior.py` writes the event path | transformation |
| 3 | Platform ledger. Section C15, the lane map, the capability map and the `PBLS` kind. Both platform ledgers answer it, and the genesis reseals | transformation, platforms |
| 4 | Runtime. The runtime reads each event path from the sealed ingress, as it reads the command path, so the execution plan keeps its shape. It gains the listener, cursors, delivery records, one commit per delivery, and the `deliver` binary. Each execution record names its `cause` | platforms, execution, transformation |
| 5 | Parking and release, with the retry bound from `PBLS`. It lands with step 4, and a unit test proves the holds | execution |
| 6 | The proving case: its change request, run cases, scenario steps and planted defects. The regression gains a listener section | domains, .github |
| 7 | Close. DESIGN decisions, papers 04 and 05 state what holds now, the SOTU | transformation |

Each step ends with `regression.sh --clean` passing.

## 5. Done when

- The proving case runs end to end, survives a replay and a duplicate delivery, and names each
  authority in its run records (roadmap §5, 2b).
- Law T3 has a planted defect that construction refuses.
- Every earlier run case passes unchanged.
