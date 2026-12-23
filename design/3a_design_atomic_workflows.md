# Design 3a — Atomic Workflows

This document defines the atomic workflow: the one workflow that carries one business capability.
It states what the workflow declares, how it starts, what authorizes it, how it reaches records, and
how it keeps one identity from definition to retirement.

## 1. Definition

An **atomic workflow** is the one workflow that carries one business capability of a domain. Its
artifact has the kind `workflow`, code `DBWF`, in the domain behavior lane. The workflow's identity
is the capability's identity.

**An atomic workflow is atomic for business and governance.** Splitting it would split one business
intent into parts that no one could govern separately. Its implementation may still use several
components, parallel steps or asynchronous processing. Those choices add no business capability and
no new atomic workflow.

An atomic workflow resembles a function in encapsulation and composition. It may also read and
change records, announce an event, write evidence and cause governed side effects.

**The atomic workflow is the designer's statement of one business capability.** A business analyst
uses it to tell a software analyst what the business needs, and construction builds from it. It
keeps its identity through design, construction, execution, evidence, change and retirement.

## 2. Members

The workflow names every member, and each member serves this atomic workflow alone.

| Member | Kind | How many |
|---|---|---|
| Ingress (`TI_`) | `DBTI` | Exactly 1 |
| Egress (`TE_`) | `DBTE` | Exactly 1 |
| Event contract (`EV_`) | `DBEV` | Exactly 1. Each successful run announces one event |
| Component contract (`CC_`) | `DBCC` | 1 or more |
| Component transform (`CT_`) | `DBCT` | 0 or more |
| Component side effect (`CS_`) | `DBCS` | 0 or more |

Three parts stand outside the atomic workflow:

- **Actors** (`AC`) may start it when its command grant admits them. Any number of actors may.
- **The state workflows** belong to the platform. Every atomic workflow calls them, and none owns
  them.
- **Bindings** say which component realizes each step and where runs execute. A runtime binding
  changes where and how a step runs, and keeps the workflow's meaning and authority.
- **The security binding** (`DESB`) holds one grant for each way the workflow may start. A change to
  a grant changes who and what may start the workflow, and keeps its meaning.

## 3. The workflow artifact

The workflow artifact holds the capability's intent and its behavior. Its `intent` section states
what the capability takes, reads and changes.

| Field | Required | Holds |
|---|---|---|
| `operation` | Yes | The name a caller invokes, as a word |
| `inputs` | Yes | Each input the caller supplies, in the field language. An optional input states `when_empty`, the value a run takes when the entry is empty |
| `key` | For a change to an existing record | The input that identifies the record to change |
| `reads` | For further reads | Record types the workflow reads beyond those in `affects` |
| `affects` | For a change | Each object type or link type the workflow changes. An object type names its new state with `to`. A link type says whether the workflow `adds` or `ends` it. Each named field the change erases is listed in `erases` |
| `works_out` | For a computation | The computation the workflow runs before it changes anything: `from`, the inputs it reads, and `gives`, the values it works out |

The rest of the artifact states the behavior.

| Field | Holds |
|---|---|
| `subdomain` | The one subdomain the workflow belongs to |
| `ingress`, `egress` | Its ingress and its egress, by identity |
| `outcomes` | Every outcome a run may end in |
| `steps` | The ordered steps, each with its inputs and the next step for each of its outcomes |
| `announces` | Its event contract |
| `provenance` | Every ledger answer behind the intent and the behavior |

**A step is a component contract or a state workflow call.** A component contract computes or acts
outside the run, through the component its binding names. A state workflow call reads a record or
requests a change to one. Each step names where each input comes from: the request, or an earlier
step's result.

**A guard decides between a step's outcomes, and guards stay small.** A guard is a condition, written
in the condition language, that ends the run with a declared outcome or lets it go on. A guard may
test only four things:

- a record's lifecycle state;
- a comparison of a field with an input, a constant or another field;
- whether a record exists;
- whether a value is already taken under a uniqueness rule.

A decision that needs more becomes a component transform: a pure component that takes values and
returns an outcome. So declarations stay readable, and every computation stays in a component that
the component check measures.

WebWallet's `CREATE_WALLET`, in the wallet subdomain, shows the shape. Its intent:

```yaml
intent:
  operation: create_wallet
  inputs:
    public_key: {holds: text, required: true}
    user: {holds: reference, of: web_wallet::DPOT_USER, required: true}
  reads: [web_wallet::DPOT_USER]
  affects:
    - {target: web_wallet::DPOT_ETH_ACCOUNT, change: created, to: active}
  works_out: {from: [public_key], gives: [address, key]}
```

Its steps:

| # | Step | Uses | Outcomes |
|---|---|---|---|
| 1 | Derive the address | Component transform `DBCT_DERIVE_THE_ADDRESS`, from the request's `public_key` | `derived` goes on. `not_a_public_key` ends the run `refused_not_a_public_key` |
| 2 | Read the user | `READ_RECORD` on the request's `user` | A user that is missing or not accepted ends the run refused |
| 3 | Create the account | `CREATE_RECORD` on `DPOT_ETH_ACCOUNT`, with the address and key from step 1 | Success ends the run `wallet_created`. A taken address or a second account for the user ends it refused |

The run commits the account and announces `WALLET_CREATED` together.

**Four rules shape every workflow artifact:**

- **A workflow that changes something takes only what it changes.** Its inputs serve its declared
  changes and computations.
- **Every change of state is a declared transition** of the record type.
- **An optional input states its value when empty.**
- **One name ties the transports to their workflow.** `DBWF_<NAME>` names `DBTI_<NAME>` and
  `DBTE_<NAME>`. The event contract takes the name of the fact it reports, such as
  `DBEV_USER_FORGOTTEN` for `DBWF_FORGET_USER`. The workflow references its contracts, and a reader
  finds the whole capability from its workflow.

## 4. Identity and composition

1. Every atomic workflow carries one business capability.
2. A workflow that would carry several separately governable capabilities splits into several atomic
   workflows.
3. Every atomic workflow belongs to exactly one subdomain, and every subdomain to exactly one domain.
4. The subdomain is a field of the workflow, so moving a workflow between subdomains keeps its
   identity.
5. Reuse copies an atomic workflow into another subdomain. The copy passes that domain's admission,
   under that domain's policy.
6. Authority stays with each composition. A copy gains only the authority its new domain grants.

Internal decomposition for implementation or execution keeps the workflow's identity and its
observable contract.

## 5. Triggers

The ingress declares each path that may start a run: a command, an event or a deadline.

- **Command.** An actor asks for the operation. The ingress names the actor rule that decides
  whether this actor may ask. Authentication establishes who the actor is, and the actor rule decides
  whether that actor may request this action under the applicable policy.
- **Event.** Another atomic workflow announced a fact, in the same domain or, along a subscription
  the manifest lists, in another member. The ingress names the standing policy that authorizes the
  run.
- **Deadline.** The platform's scheduler reports that a record has waited in a declared state for a
  declared time. The listener checks that the wait still applies, and the standing policy authorizes
  the run. The run records the deadline as its cause.

Design 3d specifies each path.

## 6. Authorization and evidence

**Authority is explicit.** An atomic workflow acts because an actor rule or a standing policy
allows it, and for that reason alone. Receiving an event, reaching a component, sharing a runtime and
appearing in a composition each leave its authority as it was.

Three questions stay apart:

1. **Who started the action?** The initiating actor, when there is one.
2. **Who may receive the trigger?** The admitted subscription, when an event starts the run.
3. **What authorizes the business action?** The actor rule, the standing policy or an explicit
   delegation, evaluated for this action.

Admission decides which atomic workflows may receive each event. The standing policy decides, at
execution, whether the workflow may act on it now. An automated action runs under an explicitly
bound standing policy when no person starts it. A delegation is explicit, scoped and verifiable.

**Each consequential decision leaves evidence** that names:

- the atomic workflow and the run;
- the initiating actor and command, when there is one;
- the triggering event and its source, when an event started the run;
- the authority basis, with its policy or delegation identifier and version;
- the snapshot the run executed under;
- the subject and the business action;
- the decision;
- the causal references that connect the run to its trigger.

The evidence keeps the initiating actor, the executing workflow and the authorizing policy as three
separate identities.

## 7. Commands and events

| Aspect | Command | Event |
|---|---|---|
| Meaning | Asks for an action | Reports that something happened |
| Origin | An actor | An atomic workflow whose run committed |
| Target | One operation | Every admitted subscriber |
| Effect | Starts the operation when the actor rule allows it | Starts each subscribed workflow that its standing policy allows |
| Decision | Accepted or refused under the actor rule | Delivered, settled without a run, or parked |

The platform owns the envelope, so every event has the same technical shape. Each event contract
declares the event's name, meaning and carried values, which belong to its domain.

**A subscription allows delivery.** It lets a workflow receive one class of events. The
workflow's standing policy still decides each action that follows.

**Every successful run announces one event, a read included.** A list or a view announces that
it happened, and carries no field the read showed.

## 8. Records

An atomic workflow owns behavior. Its subdomain owns the record types, and the state workflows apply
every change.

- One subdomain owns each record type.
- One atomic workflow owns each transition, and it belongs to the record type's subdomain.
- An atomic workflow requests changes only to its own subdomain's record types, through
  `CREATE_RECORD`, `UPDATE_RECORD` and `DELETE_RECORD`.
- An atomic workflow reads through `READ_RECORD`, and only the record types it declares in `affects`
  and `reads`.
- Across domains, an atomic workflow reads only its own subdomain's projections.
- A run's changes commit together, inside one subdomain, with its outcome and its event.

The evidence of each transition names the owning atomic workflow and the run. Ingress and egress
carry values. The record types define the stored structure, and the platform's bindings choose the
storage.

## 9. Concurrency

An atomic workflow is a unit of business and governance. Many runs of it may execute at once, and
its implementation may use parallel steps, queues, workers or accelerators where its declared
behavior allows.

**Concurrency keeps the business invariants.** The state workflows protect each fact a run's
decision depends on until its transaction commits. Each lock covers only the records and invariant
that need it, and the platform prevents and recovers from deadlock.

**Operational controls stay outside the workflow.** Enabling, disabling, a restricted rollout or
test-only execution are deployment controls. They keep the workflow's identity and its authority as
they are.

## 10. Coordination across atomic workflows

Each atomic workflow is responsible for the business behavior it declares. A process larger than
one capability is a chain of runs, joined by events.

The chain declares, where they apply:

- its event delivery guarantees;
- duplicate detection;
- ordering;
- retries and their limits;
- timeouts;
- what happens on a refusal or a deferral;
- compensation;
- the condition that closes the process.

**A chain commits run by run.** Each run commits its own transaction, and the chain becomes
consistent over time where the business allows it. Compensation is a new governed action with its
own authority and evidence. It leaves the compensated run's event and evidence in place.

## 11. Snapshot and admission

The domain's snapshot seals what its runs need:

- every atomic workflow and its identity;
- each workflow's members and contracts;
- record ownership and declared reads;
- events published and subscriptions held;
- actor rules, standing policies and delegations;
- coordination and consistency rules;
- bindings.

Admission establishes that this whole is complete and consistent. **Execution carries out the
authority the snapshot seals.** A change to a workflow, policy, subscription, delegation or binding
goes through a governed change and a new admission. An address locates a workflow, and authority
comes only from the snapshot.

## 12. Lifecycle

An atomic workflow keeps one identity through eight stages:

1. **Define:** state the business capability and its workflow.
2. **Design:** specify behavior, reads and changes, events, contracts and constraints.
3. **Construct:** build the implementation from the admitted specification.
4. **Admit:** verify that the workflow and its domain meet the governing requirements.
5. **Execute:** carry out the declared behavior under the authority the snapshot seals.
6. **Inspect:** examine the evidence of execution, authorization, transitions and outcomes.
7. **Change:** evolve the workflow through a governed change, keeping traceability.
8. **Retire:** close the workflow through an explicit transition, keeping the evidence the
   retention rules require.

**An identity stays with its capability.** A change that alters the business intent takes a new
identity, and declares what it replaces.

## 13. Open questions

1. Does the intent need a plain-language statement of the capability's purpose? A `statement` field
   needs a ledger question to answer it.

## 14. Invariants

| ID | Invariant | Rule |
|---|---|---|
| AW-01 | One capability | Each atomic workflow carries one business capability, and one workflow artifact defines it |
| AW-02 | Stable identity | An atomic workflow keeps its identity through its lifecycle until a governed replacement takes over |
| AW-03 | One parent | Each atomic workflow belongs to one subdomain, and each subdomain to one domain |
| AW-04 | Own members | The workflow names its ingress, egress, event contract and component contracts, which serve it alone |
| AW-05 | Actors outside | Actors start an atomic workflow only under an actor rule |
| AW-06 | Bindings outside | Bindings come from the domain's sealed composition and placement |
| AW-07 | Declared triggers | The ingress declares each command, event and deadline path |
| AW-08 | Events report | An event reports a fact. A standing policy authorizes each run it starts |
| AW-09 | Explicit authority | Every consequential action has an explicit basis that a reader can inspect |
| AW-10 | Traceable causality | Evidence names the initiating actor, the triggering event, the executing workflow and the authorizing policy separately |
| AW-11 | Record ownership | One subdomain owns each record type. One atomic workflow owns each transition |
| AW-12 | Changes through state workflows | An atomic workflow reads and changes records only through the state workflows |
| AW-13 | Declared access | Every read and every change is declared in the intent |
| AW-14 | Concurrency keeps invariants | Parallel and asynchronous runs keep every declared business and record invariant |
| AW-15 | Declared coordination | A chain of runs declares its delivery, retries, ordering, deferral, compensation and closure |
| AW-16 | Sealed authority | Execution carries out exactly the authority and composition the snapshot seals |
