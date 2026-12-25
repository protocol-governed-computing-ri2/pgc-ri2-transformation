# List 4 — Canonical Runs

This document says what happens when a specification runs: how a trigger becomes a run, how a run ends,
what commits, and how events, joins and deadlines lead to the next run. It then says what the platform
does when something fails. It is layer 4 of the model. List 1 names what a specification can
declare, list 2 gives the rules, and list 3 says what a release holds.

**The central choice.** A run is short. It decides once, commits once and ends once. Anything that must
wait becomes the state of a record. Every failure then has one of two simple shapes: the run
committed, or it changed no record.

## Knowledge map

```mermaid
flowchart TB
    TR["Trigger<br/>command, event, service request,<br/>reply or deadline"]
    ID{"Seen before?"}
    GR{"Grant:<br/>is the start allowed?"}
    GU{"Guard: does it concern<br/>this record now?"}
    AT["Attempt<br/>reads, decides, stages"]
    OC["Outside change"]
    CM{"Commit: does everything<br/>it relied on still hold?"}

    FO["First committed outcome,<br/>returned again"]
    RS["Refused start"]
    NA["Does not apply"]
    DE["Declined"]
    FA["Failed"]
    CO["Committed<br/>changes, outcome and event"]
    NX["Next trigger<br/>an event, a request or a deadline"]

    TR --> ID
    ID -- "yes" --> FO
    ID -- "no" --> GR
    GR -- "no" --> RS
    GR -- "yes" --> GU
    GU -- "no" --> NA
    GU -- "yes" --> AT
    AT -- "note first, then act" --> OC
    OC -- "receipt" --> AT
    AT -- "the decision is no" --> DE
    AT --> CM
    CM -- "yes" --> CO
    CM -- "no: decide again" --> AT
    CM -- "no attempt left" --> FA
    CO -- "leads to" --> NX

    classDef ending fill:#E6E6E6,stroke:#6B6B6B,color:#2B2B2B
    classDef good fill:#D6EDE2,stroke:#216756,color:#123E34
    class RS,NA,DE,FA,FO ending
    class CO good
```

## 1. Terms

| Term | Meaning |
|---|---|
| **Trigger occurrence** | One arrival of a trigger: this request, this event, this deadline |
| **Request identity** | What makes two arrivals the same occurrence |
| **Run** | One execution of one atomic workflow for one trigger occurrence, from its start to its ending |
| **Attempt** | One try at a run. A run may need several, and at most one commits |
| **Commit** | The one moment when a run's changes, outcome and event become true together |
| **Delivery** | The platform's work of bringing one event to one start path |
| **Outside change** | A change a run causes beyond its own commit: in an outside system, or at another member |
| **Effect note** | The platform's durable note of an outside change. The platform writes it before the change |
| **Receipt** | The proof that an outside change happened, added to its effect note |
| **History** | Everything runs did, in order. One run's history is its part of it |

## 2. From trigger to answer

| Stage | The platform | It can end here as |
|---|---|---|
| **1. Arrive** | Establishes who asks, and works out the request identity | |
| **2. Recognize** | Looks for a commit under that identity | The first committed outcome, returned again |
| **3. Match** | Finds the start path, and fills the inputs from the trigger | Refused start |
| **4. Allow** | Tests the grant, then whether the caller may act on the record the request names | Refused start |
| **5. Apply** | Tests the guard | Does not apply |
| **6. Decide** | Runs the steps. Each step reads, computes, asks or stages | Declined |
| **7. Commit** | Checks again everything the run relied on, then commits | Failed, once no attempt is left |
| **8. Answer** | Returns the declared result, and hands the event to delivery | Committed |

**The platform settles authority before the guard.** A caller who may not start the workflow, or may not
act on the record, learns nothing about the record. When both would fail, the record shows a refused start.

**The guard and the grant only test.** The guard asks whether the trigger concerns this record now. The
grant asks whether this source may start this workflow. The workflow makes the business decision.

**The platform returns an earlier outcome only to the caller who made the request.** Another caller who
sends the same request identity gets a refusal.

## 3. How a run ends

Every trigger occurrence reaches exactly one of five endings.

| Ending | Meaning | Records changed | Event | A repeat of the request |
|---|---|---|---|---|
| **Refused start** | The caller lacks the authority, or no path fits | None | None | Is judged again |
| **Does not apply** | The guard is false | None | None | Is judged again |
| **Declined** | The workflow decided no | None | None | Is judged again |
| **Failed** | The run could not finish | None | None | Is tried again |
| **Committed** | The workflow decided, and the changes hold | All it staged, which may be none | One | Gets the same outcome |

- **Each ending leaves an execution record.** It names the trigger, the grant, the release, the ending
  and the reason.
- **An event or a deadline counts as handled once it reaches an ending other than failed.** Section 8
  says what follows a failure.
- **An uncertain outcome is a committed outcome.** It moves the record to a state that says so, and
  the next workflow starts from that state.
- **A run that caused an outside change ends committed, or leaves an open item.** Section 7 gives the
  rule.

## 4. Commit

**A run commits everything or nothing.** Its changes, its outcome, its event and its request identity
become true at one moment, inside one subdomain.

**A run decides on facts, and those facts must still hold when it commits.** The platform remembers
everything an attempt relied on:

- each record it read;
- each list, count or search it read, including one that found nothing;
- the guard, and the role or permission behind the grant;
- each local copy, with its freshness limit.

When any of them changed, the platform refuses that commit. A new attempt then decides again from the
current records.

**Committed runs behave as if they took turns.** Write $S$ for the records of one subdomain, $R_r$ for
the facts run $r$ relied on, and $W_r$ for its changes. Run $r$ commits only when each fact in $R_r$
has the same value in the current $S$ as it had when $r$ read it. Then:

$$
S_{n+1} = S_n \oplus W_r
$$

The run would have read the same facts and made the same decision at that very moment. So the commit
order is an order in which the runs could have taken turns. This argument is the outline of the proof
that list 2 asks of `one_transaction` and `guard_rechecked`. It rests on three premises:

1. The platform checks the facts and applies the changes as one indivisible act.
2. The remembered facts include every absence and every list.
3. A run decides from its remembered facts and its captured inputs alone.

**A run may read another subdomain's records of its own domain.** The workflow declares how current they
must be. "Current at commit" gives them the same check as its own records.

**A new run sees every commit answered before it started.** A caller who changes an email address and
then reads it sees the new one.

**Independent steps of one run may run at once.** The result must equal the declared order.

**The number of attempts has a limit.** The platform's storage declaration sets it. A run that spends its
last attempt fails, and its record says why. A run that exhausts its budget takes the declared
exhausted outcome and gets no second attempt, because the same inputs would exhaust it again.

## 5. Time and other changing values

**A run reads no clock.** The platform records the time once, when the attempt starts, and the run takes
it as an input. The same holds for a random value and for anything read from an outside system.

**A new attempt captures observations afresh and keeps receipts and replies.** An observation, such as
the time, describes the world now. A receipt or a reply says what this request already caused.

**The platform schedules by its clock and orders by its commits.** Two machines' clocks never decide
which run came first.

## 6. Events, joins and deadlines

### 6.1 Delivery

| Guarantee | What it means |
|---|---|
| **Nothing is lost** | An event exists exactly when its run committed. The platform delivers it to every start path that takes it |
| **Each delivery takes effect once** | The platform may deliver an event twice. The receiving path and the event form the request identity, so the second arrival changes nothing |
| **Order holds per record** | Events about one record reach each receiver in commit order. Events about different records may arrive in any order |
| **One receiver never delays another** | Each start path has its own delivery |

The same guarantees hold between members. The manifest permits each crossing, and the platform checks
that permission at delivery. After a member leaves, the platform refuses a late delivery and records
the refusal.

### 6.2 A trigger that finds another state

A guard can be false because the moment has passed, or because it has yet to come. Either way, the fact
the trigger carries may still matter.

**Construction works out each state in which a trigger can find its record.** That is the state the
record held when the trigger arose, and each state another run can move it to meanwhile.

**The design answers for each of those states.** The guard accepts some. For every other state, the
design gives one of three answers:

- **Another path starts the workflow later.** The payment comes before the pick. Shipping ignores the
  payment, and the later pick starts it.
- **A workflow keeps the fact.** It stores the early fact as a record, and the join reads it there.
- **The fact no longer matters,** for a stated reason. A reminder to pay finds the order paid.

**A final state needs an answer too.** A payment may arrive for an order that is already cancelled, and
someone has to return the money. Only a deadline needs none: each time the record enters the state, a
new wait begins.

**A reply counts only for the latest request.** Once the workflow has asked again, the platform records a
late reply to the earlier request and starts nothing.

### 6.3 Joins

**A join is the state of a record.** One workflow handles each awaited fact, and the platform keeps no
hidden counter.

**Two facts may arrive in either order.** The waiting record's lifecycle names both ways round:

| Arrives | From | To |
|---|---|---|
| Payment first | Waiting | Paid |
| Pick first | Waiting | Picked |
| Payment second | Picked | Ready |
| Pick second | Paid | Ready |

`RECORD_PAYMENT` owns the two payment transitions, and `RECORD_PICK` owns the two pick transitions.

**A join over many facts keeps each fact on its own.** Naming every order would take too many states. Each
workflow stores its fact, then checks whether all are present. The one that finds them all moves the
waiting record to ready. Two last facts may arrive at once, and each run may see the other as missing.
The commit check catches this: the first commits, and the second decides again and finds them all.

**A join that may never complete has a deadline.** The workflow that the deadline starts decides what an
unfinished wait means.

### 6.4 Deadlines

- **The platform's scheduler alone watches the clock.** When a record has stood in a state for its
  declared time, the scheduler raises one deadline for that stay.
- **A deadline comes at its time or later, never earlier.** A rule that allows no delay needs a margin.
- **A deadline and an event may race.** Payment and expiry both try to move one order. The first commit
  wins, and the other run finds that its trigger no longer applies.

### 6.5 Asking another member during a run

A step may ask another member and wait for the reply.

- **The provider's run commits by itself.** The caller's later failure cannot undo it.
- **Each ask carries a time limit.** When the limit passes, the reply is unknown and the workflow takes a
  declared outcome.
- **A waiting run blocks nobody.** It holds no record while it waits.
- **The platform refuses a request to a member that the manifest leaves out,** and the workflow takes a
  declared outcome.
- **A second attempt asks under the same request identity,** so the provider returns its first
  committed outcome.
- **A reply was true when the provider gave it.** The commit check covers the caller's own domain, and it
  cannot cover the provider's records.

### 6.6 Circles

**A circle of automatic starts pauses on every turn.** One workflow's event may start another, whose event
starts the first. Some circles are wanted, such as a monthly bill. Each turn must pass through a
deadline or a person, so no circle spins on its own. Construction follows every event, request, reply
and deadline from workflow to workflow, and it refuses a circle that has no pause.

## 7. Changing the outside world

No commit can include an outside system, and no rollback can recall a sent mail. The platform therefore
keeps account of each outside change.

**Commit the decision first, and act afterwards.** This is the preferred design. One run commits the
decision and moves the record to pending. Its event starts a second run, which acts and records the
result. While the record is pending, no other workflow takes it unless the design says so.

**The platform handles every outside change in four steps.**

| Step | What the platform does |
|---|---|
| **1. Note** | Writes an effect note durably: the request, the step, the target and the content's digest |
| **2. Act** | Makes the change, under a key taken from the request and the step |
| **3. Receipt** | Adds the outside system's answer to the note |
| **4. Settle** | Commits the outcome that accounts for the change |

**The effect note belongs to the request, and every attempt shares it.** This settles what a run does
when it changed the outside world and its commit is then refused.

| The new attempt | Then |
|---|---|
| Reaches the same step with the same content | It takes the receipt from the note, and the platform makes no second change |
| Reaches the step with different content | The first change still stands. The platform gives the workflow's declared outcome for a change that no longer fits |
| Decides no, or never reaches the step | The same. The outcome commits, so the change is on record |

**A workflow declares that outcome when its decision can change between attempts.** A decision can change
when it rests on a record, or on something captured afresh, such as the time. The platform gives the
outcome, and no step leads to it. It may start a compensation, such as a refund, or hand the case to a
person. A compensation is a workflow of its own, with its own authority and evidence.

**A run may make more than one outside change.** The second may fail after the first succeeds. Each
outcome therefore names the changes that stand, and the effect notes hold that list. One change per run
stays the preferred design.

**A missing receipt means unknown.** The platform then takes the first course that applies:

1. **Reconcile.** Ask the outside system whether the change happened.
2. **Repeat under the same key,** when the outside system drops repeats.
3. **End uncertain.** Commit the declared uncertain outcome.

**An outside change without a committed outcome is an open item.** The owner's office of the domain
answers for it, because only the business can say what an unsettled mail or payment means.

## 8. Failure and recovery

| What fails | What the platform does |
|---|---|
| **An attempt, before its commit** | Drops what it staged. A new attempt starts |
| **The platform, after a commit and before the answer** | Keeps the commit. The caller repeats the request and gets the outcome |
| **The platform, before an event is delivered** | Delivers it after the restart. The commit already holds the event |
| **The platform, before the execution record is written** | Writes it after the restart. The commit keeps enough to do so |
| **The platform, during an outside change** | Reads the effect note and follows Section 7 |
| **A delivery, again and again** | Parks it after the declared number of attempts |
| **A workflow the operator has stopped** | Starts no run. A request fails and may be tried again, and deliveries wait |

**A parked delivery holds back only its own record.** Later deliveries about that record to the same path
wait behind it. All others go on. The platform's operator answers for it: the operator releases it, or
closes it with a recorded reason.

**Every recovery checks authority again.** A grant or a role may have ended while the work waited.

### 8.1 A queued request

The platform may accept a request now and run it later. The caller then gets an **acknowledgement**. It
is no outcome, and it promises exactly one thing: the platform has recorded the request durably.

| The acknowledgement holds | Why |
|---|---|
| The request identity | The caller asks again under it |
| That the outcome is pending | The caller treats nothing as decided |
| How long the platform keeps the answer | The caller knows when to stop asking |

**The caller learns the outcome by sending the same request again.** The platform answers "pending" or
returns the ending, whichever of the five it is. The grant and the guard are tested when the run
starts, so an acknowledged request can still be refused.

### 8.2 How long a repeat is safe

**Each request names a time after which it is void.** The platform keeps the request identity at least
that long, and refuses the request afterwards. So a very late repeat never runs as a new request.
The platform's profile sets the longest time a request may name.

### 8.3 A new release

**Each attempt runs under one release.** When a new release takes over, the platform lets open attempts
finish or stops them. Then it brings the stored records to their new form. A stopped attempt changed no
record, so its run starts a new attempt under the new release and finds its effect notes there.

**The new release judges everything that waited:** queued requests, undelivered events and deadlines.

## 9. What a run leaves behind

| Record | Written when | Names |
|---|---|---|
| **Execution record** | At every ending | The trigger and its cause, the caller or the scheduler, the path, the grant, the release, each step with its component and cost, each outside change, the attempts, the ending and its reason |
| **Event occurrence** | At commit | The run, the release, the subject, its cause and the values it carries |
| **Record revision** | At commit | The run and the workflow that wrote it |

**Causes form a chain.** Each run names the occurrence that started it, and each event names its run. A
reader can walk from a sent notice back to the person who asked for it.

**The records name what was relied on, within the evidence content rule.** A record holds a digest or an
identity in place of a protected value.

**No run reads the execution records.** They serve verifiers. A business fact that a workflow needs is
a record of its own.

## 10. Who decides what

| Question | Decided by |
|---|---|
| What starts a workflow, and in which states | The ingress |
| Who may start it | The grant set |
| How long a wait lasts, and what an unfinished wait means | The domain, in the ingress path and its workflow |
| Whether a repeat of an outside change is safe | The side effect |
| What an unsettled outside change means | The workflow's declared outcomes |
| How many attempts a commit gets | The platform's storage declaration |
| How many attempts a delivery gets, and who releases a parked one | The platform's delivery declaration |
| What happens to open work after a restart | The platform's recovery declaration |
| Whether a request is queued | The platform's scheduling declaration |
| How long a request stays valid at most | The platform's profile |

An implementation chooses its own locks, queues, partitions and workers. It must give the same
guarantees.

## 11. Cases the runs must decide

| Case | Expected result |
|---|---|
| Two reviewers accept and reject one user at once | One commits. The other attempt decides again, finds the user decided, and ends declined |
| Two people register the same email address at once | One commits. The other relied on the address being absent, so its commit is refused |
| A payment and a pick arrive at once, in a join of two | One commits. The other attempt starts from the new state and moves the record to ready |
| Payment and expiry race for one order | The first commit wins. For the other, the trigger does not apply |
| A payment event comes before the order can take it | Construction asked for an answer to the early trigger. A later path starts the workflow, or a record holds the fact |
| The mail server accepts a notice, and the commit is then refused | The new attempt finds the receipt and sends nothing. It commits "sent" |
| The same, and the recipient's address changed meanwhile | The workflow commits its declared outcome for a change that no longer fits |
| A run sends two notices, and the mail server refuses the second | The outcome says that the first notice stands |
| The mail server never answers | The platform reconciles, repeats under the same key, or commits "uncertain" |
| A reply comes after a deadline has moved the record on | The design has an answer for that state: a workflow takes the late reply, or the design says why it no longer matters |
| Two workflows start each other by event | Construction refuses the release, unless each turn passes through a deadline or a person |
| A reviewer loses the role while deciding | The commit check finds the role gone. The new attempt ends as a refused start |
| A caller repeats a request a year later | The request is void, and the platform refuses it |
| A new release arrives while a run is open | The attempt finishes first, or starts again under the new release |
| A caller without a grant asks about an order already shipped | Refused start. The answer says nothing about the order |
