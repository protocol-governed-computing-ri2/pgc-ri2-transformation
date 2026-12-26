# Design 1c — The Model in Five Layers

A business states what a system is for, and what the system must do. The model calls these *business
intent* and *requirements*. Protocol-Governed Computing turns both into a specification that
machines can check and run, and that a stranger can verify. The model behind it has five layers, and
each layer answers one question.

This document explains the layers through one example. It keeps to the ideas that last. The exact
lists of kinds, relations and rules belong with the machines that enforce them, so those lists can
change while this document stays true.

## The example

A small online shop sells single units. Gomer orders one, and the order waits an hour for payment.
The warehouse picks a paid order, and the shop ships it. An unpaid order expires, and its unit goes
back on the shelf. A separate mail domain sends Gomer each notice.

| Layer | Question | In the shop |
|---|---|---|
| **1. Language** | What can be expressed? | An order is a record. Placing one is a decision |
| **2. Rules** | What must hold? | A unit has at most one live order |
| **3. Specification** | What does this system declare? | The shop's sealed release |
| **4. Execution** | What may happen? | Gomer orders a unit, and an hour later the order expires |
| **5. Binding** | Who and what makes it real, and how is it verified? | Gomer opened a link sent to their address. A tested component sends the mail |

## Layer 1. Language: what can be expressed?

**The language fixes the words, how they connect, how to write them down and what they mean.** Every
business uses the same language to describe itself.

**Three building blocks describe any business.**

| Building block | Says | In the shop | Owned by |
|---|---|---|---|
| **Record type** | What we remember, and which states it passes through | The order: ordered, paid, picked, shipped or cancelled | Its subdomain |
| **Atomic workflow** | One decision, and the changes that follow from it | `PLACE_ORDER` | Its subdomain |
| **Interaction** | What starts a decision | The event "order picked" starts `SHIP_ORDER` | The workflow it starts |

**One decision has one owner.** Gomer can cancel the order, and the clock can expire it. Both end in
"cancelled". They are two decisions, so two workflows own them.

**A subdomain holds what must change together.** A run changes records inside one subdomain and nowhere
else.

**Five things can start a workflow:** a person's command, an event, a request from another domain, the
reply to such a request, and a deadline.

**A source owns the fact it announces, and each receiver decides what to do about it.** "Order picked" stays
the same event whether nobody listens or three workflows do. The shop never lists who listens.

**A workflow works in steps.** Each step does one thing. It reads or changes a record through the
platform, calls a component, or asks another domain. Steps only run forward, so a machine can list
every path a workflow can take.

**Three owners share the work.** The platform supplies the road: storage, delivery, the clock and the doors
to the outside. A domain owns its business. A federation joins domains that agree to work together.

**Statements come in three kinds.** Policy says what must hold. Behavior says what to do. Binding says who
and what makes it real. A federation writes policy alone.

## Layer 2. Rules: what must hold?

**Each rule has one source, and later sources only narrow.** The standard speaks first, then the platform,
then the domain. A domain can forbid what its platform allows. It can never allow what its platform
forbids.

**Four questions decide when anyone can check a rule.**

| Question | Example | Settled |
|---|---|---|
| Is the specification well made? | An order can leave every state that is not final | Before anything runs |
| Is this step allowed? | Only Gomer cancels Gomer's order | At that step |
| Did it happen in time? | An order that stays unpaid for an hour expires | Once the hour has passed |
| Does it look the same either way? | The shop's answer never shows who else ordered | By comparing runs. No single run shows it |

**A machine checks each rule as early as it can, and again when something may have changed.** Two people may
order the last unit at once. Each run finds the unit free, so the platform checks again before either
one commits.

**Some rules need a proof.** Runs can finish in more orders than anyone can test. A proof covers them all.
It is made once, and it serves every domain that meets its conditions. For "at most one live order for
a unit", construction checks three things about the order: it starts by holding its unit, it holds the
unit in every live state, and it never takes the unit back after giving it up.

**A check has four answers: holds, violated, does not apply, and unknown.** Unknown never counts as a yes.

**A person fills every gap.** Silence permits nothing. When nobody has decided something, the checker says so
and supplies no default. When two rules conflict, it names both and picks no winner.

**The machines follow rules too.** Construction judges and never repairs. The runtime runs only what was
sealed. No proposal brings the rule that judges it. Evidence informs people and never decides.

## Layer 3. Specification: what does this system declare?

**A release is one complete, sealed set of decisions.** It holds everything it needs, and nobody edits it. A
change makes a new release that names the one before it.

**A decision becomes a release in five moves.** The owner states the problem. The designer answers each
question. A machine writes the declarations that follow, and a developer writes each component they ask
for. Construction judges the whole, and the owner accepts. A problem found late goes back to the
designer, and nobody patches what a machine wrote.

**Policy seals first, then behavior, then binding.** So a rule is always in place before the thing it
judges.

**Closed and right are different.** A machine can show that nothing is missing or in conflict. Only a person
can say that the decisions are the right ones.

**A change keeps faith with everything that depends on it.** The dependents move in the same release, or the
new form stands beside the old one until they do. Stored records come along through a declared
migration.

### When domains work together

**A federation pins one release of each member, and lists what may pass between them.** Each member keeps its
own rules and its own records. It uses only what another member publishes.

**Several members can do the same job.** The shop may ship with any of three carriers. The order names the
carrier, and the federation lists which carriers may answer. A fourth can join without a new release
of the shop.

**A member has power over another only through a duty the other accepted.** A duty says what to do, about
what, by when, and who learns of it. Its action comes from a short list of opposites: keep or
erase, disclose or withhold, perform or refrain. So a machine can find two duties that cannot both be
met. A member of two federations checks the duties of both.

**A member leaves only when five things have an answer:** its authority, its records, its open duties, the
proof of what it did, and the identifiers others still hold.

**Nobody replaces a domain's owner alone.** The new owner signs, and so does the federation's steward. For a
domain in no federation, the authority that set it up signs in the steward's place.

## Layer 4. Execution: what may happen?

**A run is short. It decides once, commits once and ends once.** Whatever must wait becomes the state of a
record. The unpaid order waits as an order, and no program waits with it.

```mermaid
flowchart LR
    T["Trigger"] --> G{"May it<br/>start?"}
    G -- "yes" --> A{"Does it concern<br/>this record now?"}
    A -- "yes" --> D["Decide"]
    D -- "yes" --> C{"Does everything it<br/>relied on still hold?"}
    C -- "yes" --> K["Committed<br/>changes, answer and event"]
    C -- "no: decide again" --> D
    G -- "no" --> R["Refused"]
    A -- "no" --> N["Does not apply"]
    D -- "no" --> X["Declined"]
    C -- "no attempt left" --> F["Failed"]
    K -- "may start" --> T
```

**Authority comes first.** The platform settles who may ask before it says anything about the order. A
stranger gets the same answer for Gomer's order as for an order that does not exist.

**A run commits everything or nothing.** Before it commits, the platform checks again every fact the run
relied on, even "I found no other order". When one has changed, the run decides again.

**A repeat is safe.** Gomer may press the button twice and get one order. Each request also names a time
after which it is void.

**An event exists only when its run committed.** The platform delivers it to every receiver, it takes effect
there once, and events about one record arrive in order.

**A trigger can find its record changed.** A payment may arrive just after the order expired. For every state
the record can be in, the design says who acts on the late fact, or why it no longer matters.

**Automatic starts never spin.** When one workflow starts another and that one starts the first, each turn
passes through a deadline or a person.

**Nobody can take back what happened outside.** A sent mail stays sent. So the platform writes a note first,
acts under one key, keeps the receipt, and then commits an outcome that says what stands. When the
answer gets lost, the platform asks, repeats safely, or says "uncertain". The domain owner's office
answers for whatever stays open.

**The operator can stop a workflow at once.** A stop starts nothing and widens nothing, and it leaves a
record.

**Every run leaves a record:** what started it, who allowed it, what it did and how it ended.

## Layer 5. Binding: who and what makes it real, and how is it verified?

**A binding ties one name to one real thing, and says why anyone should believe it.**

| Question | Binding | In the shop | Believed because |
|---|---|---|---|
| Who asks? | Identification | Gomer | They opened a link sent to their address |
| May they? | Grant | A customer may cancel their own order | The owner decided so |
| What does the work? | Realization | The component that sends mail, by its digest | It passed its checks |
| What proves it? | Evidence obligation | The mail server's receipt | Every path to that answer is known |

**None of the four answers for another.** Knowing who Gomer is says nothing about what Gomer may do. A
tested component has no right to be called.

**Only a grant starts a run.** It names who may start the workflow, and which facts about them must be proved.
A mailed link proves an address. An identity card proves one person. Neither replaces the other.

**Policy keeps hands apart.** It says which roles one person may never hold together. It also says whether
people may act on records about themselves, or about someone they represent.

**Acting for someone rests on a record, and so does consent.** A guardian acts for a child because a record
says so. Consent is a record that the person can withdraw. A medical emergency has a path of its own,
and someone reviews each use.

**An AI model gives advice, and a rule decides.** The platform records the model's answer before anything
uses it. A check then picks the route.

**A claim says only what its records can settle.** The receipt shows that the mail server took the message. It
cannot show that Gomer read it, so nobody claims that. Each reader checks a claim through the records
they are allowed to see.

**A protected value stays protected wherever it goes.** That covers whatever was worked out from it: a yes or
no, a count, even the fact that a record exists. Only a stated disclosure lets someone learn it. When
Gomer asks to be forgotten, every member answers "settled", so nobody learns which of them knew Gomer.

**Trust is written down.** Every chain of reasons ends in something nobody can prove: the mail server's word,
the clock, or that nobody else reads Gomer's mail. The release names each one, and who decided to trust it.
