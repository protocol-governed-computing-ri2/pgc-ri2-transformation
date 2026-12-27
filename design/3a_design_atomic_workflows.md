# Design 3a — Atomic Workflows

This document defines the atomic workflow: the one workflow that carries one business capability.
It states what the workflow declares, how it starts, what authorizes it, how it reaches records, and
how it keeps one identity from definition to retirement.

## 1. Definition

An **atomic workflow** is the one workflow that carries one business capability of a domain. Its
artifact has the kind `atomic_workflow`, code `DBWF`, in the domain behavior lane. The workflow's identity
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
| Ingress | `DBTI` | Exactly 1 |
| Egress | `DBTE` | Exactly 1 |
| Event | `DBEV` | Exactly 1. Each successful run announces it |
| Component contract | `DBCC` | 0 or more. Each one is a check, a transform or a side effect |
| Transform | `DBCT` | One for each contract of that form |
| Side effect | `DBCS` | One for each contract of that form |

Four parts stand outside the atomic workflow:

- **Actors** (`DBAC`) may start it when its command grant admits them. Any number of actors may.
- **The state operations** belong to the platform. Every atomic workflow calls them, and none owns
  them.
- **Realization bindings** (`DERB`) say which component realizes each transform and side effect. A new
  one changes how a step runs, and keeps the workflow's meaning and authority.
- **The grant set** (`DEGS`) holds one grant for each way the workflow may start. A change to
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
| `affects` | For a change | Each record type or relation type the workflow changes. A record type names its new state with `to`. A relation type says whether the workflow `adds` or `ends` it. Each named field the change erases is listed in `erases` |
| `works_out` | For a computation | The computation the workflow runs before it changes anything: `from`, the inputs it reads, and `gives`, the values it works out |

The rest of the artifact states the behavior.

| Field | Holds |
|---|---|
| `subdomain` | The one subdomain the workflow belongs to |
| `ingress`, `egress` | Its ingress and its egress, by identity |
| `outcomes` | Every outcome a run may end in |
| `steps` | The ordered steps, each with its inputs and the next step for each of its outcomes |
| `announces` | Its event |
| `requests` | Each service request its run makes of another member, and the outcome that makes it |
| `provenance` | Every ledger answer behind the intent and the behavior |

**A step takes one of three forms.** A component contract checks, computes or acts outside the run. A
state operation reads a record or requests a change to one. A service request asks another member and
waits for the reply. Each step names where each input comes from: the request, or an earlier step's
result. Steps run forward only, so a machine can list every path a workflow can take.

**A guard decides between a step's outcomes, and guards stay small.** A guard lets the
run go on, or routes it to a declared outcome. A guard may test only three things:

- who calls;
- a field that names a person, compared with the caller;
- a record's lifecycle state.

The state operation itself answers whether the record exists, and whether a value is in use.

A decision that needs more becomes a transform: a pure component that takes values and
returns an outcome. So declarations stay readable, and every computation stays in a component that
the component check measures.

web_contacts' `CHANGE_CONTACT_EMAIL` shows the shape. Its intent:

```yaml
intent:
  operation: change_contact_email
  inputs:
    contact: {by: current_email, holds: reference, of: web_contacts::DPRT_CONTACT, required: true}
    current_email: {holds: text, required: true}
  key: contact
  affects:
    - {target: web_contacts::DPRT_CONTACT, change: current email, from: registered, to: registered}
```

Its steps:

| # | Step | Uses | Outcomes |
|---|---|---|---|
| 1 | Check the entries | The contract `DBCC_CHECK_CHANGE_CONTACT_EMAIL`, a check the platform's condition evaluator runs over the constitution's rules | `passed` goes on. `refused` ends the run |
| 2 | Update the contact | `UPDATE_RECORD` on `DPRT_CONTACT`, guarded: the contact's current email is the caller's own | `updated` ends the run `contact_email_changed`. `duplicate` ends it `refused_email_already_registered`. Every other outcome ends it `refused` |

The run commits the contact and announces `CONTACT_EMAIL_CHANGED` together.

**Four rules shape every workflow artifact:**

- **A workflow that changes something takes only what it changes.** Its inputs serve its declared
  changes and computations.
- **Every change of state is a declared transition** of the record type.
- **An optional input states its value when empty.**
- **One name ties the transports to their workflow.** `DBWF_<NAME>` names `DBTI_<NAME>` and
  `DBTE_<NAME>`. The event takes the name of the fact it reports, such as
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

The ingress declares each path that may start a run. The workflow's grant set holds one grant for each
path, under the path's name, and a run starts only through its grant.

- **Command.** A person or a role asks for the operation. An identification says how the platform
  knows them. The grant says which of them may ask, and which facts the platform must have proved.
- **Event.** Another atomic workflow announced a fact, in the same domain or, along a subscription
  the manifest lists, in another member.
- **Service request.** Another member asks for the operation under a service contract, along a
  request the manifest permits.
- **Reply.** Another member answers a request this domain made.
- **Deadline.** The platform's scheduler reports that a record has waited in a declared state for a
  declared time. The listener checks that the wait still applies. The run records the deadline as its
  cause.

Design 3d specifies each path.

## 6. Authorization and evidence

**Authority is explicit.** An atomic workflow acts because a grant allows it, and for that reason
alone. The domain's constitution bounds every grant. Receiving an event, reaching a component, sharing a runtime and
appearing in a composition each leave its authority as it was.

Three questions stay apart:

1. **Who started the action?** The initiating actor, when there is one.
2. **Who may receive the trigger?** The admitted subscription, when an event starts the run.
3. **What authorizes the business action?** The grant for this path, checked for this run.

Admission decides which atomic workflows may receive each event. The grant decides, at execution,
whether the workflow may act on it now. An automated action therefore has a grant of its own, with the
owner's reason, although no person starts it.

**The constitution keeps acts apart.** It names the roles nobody holds together. It also says whether a
role's holder may act on a record about themselves.

**Each consequential decision leaves evidence** that names:

- the atomic workflow and the run;
- the initiating actor and command, when there is one;
- the triggering event and its source, when an event started the run;
- the grant that let the run start;
- the snapshot the run executed under;
- the subject and the business action;
- the decision;
- the causal references that connect the run to its trigger.

The evidence keeps the initiating actor, the executing workflow and the grant as three separate
identities.

## 7. Commands and events

| Aspect | Command | Event |
|---|---|---|
| Meaning | Asks for an action | Reports that something happened |
| Origin | An actor | An atomic workflow whose run committed |
| Target | One operation | Every admitted subscriber |
| Effect | Starts the operation when a grant admits the actor | Starts each subscribed workflow whose grant admits the event |
| Decision | Accepted or refused under the grant | Delivered, settled without a run, or parked |

The platform owns the envelope, so every event has the same technical shape. Each event declaration
gives the event's name, meaning and carried values, which belong to its domain.

**A subscription allows delivery.** It lets a workflow receive one class of events. The workflow's
grant still decides each action that follows.

**Every successful run announces one event, a read included.** A list or a view announces that
it happened, and carries no field the read showed.

## 8. Records

An atomic workflow owns behavior. Its subdomain owns the record types, and the state operations apply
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

**Concurrency keeps the business invariants.** The state operations protect each fact a run's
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
- identifications, grants, separations and disclosures;
- coordination and consistency rules;
- bindings.

Admission establishes that this whole is complete and consistent. **Execution carries out the
authority the snapshot seals.** A change to a workflow, policy, subscription, grant or binding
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
| AW-04 | Own members | The workflow names its ingress, egress, event and component contracts, which serve it alone |
| AW-05 | Actors outside | Actors start an atomic workflow only under a command grant |
| AW-06 | Bindings outside | Bindings come from the domain's sealed composition and placement |
| AW-07 | Declared triggers | The ingress declares each start path, and each path has one grant |
| AW-08 | Events report | An event reports a fact. A grant of the receiver authorizes each run it starts |
| AW-09 | Explicit authority | Every consequential action has an explicit basis that a reader can inspect |
| AW-10 | Traceable causality | Evidence names the initiating actor, the triggering event, the executing workflow and the grant separately |
| AW-11 | Record ownership | One subdomain owns each record type. One atomic workflow owns each transition |
| AW-12 | Changes through state operations | An atomic workflow reads and changes records only through the state operations |
| AW-13 | Declared access | Every read and every change is declared in the intent |
| AW-14 | Concurrency keeps invariants | Parallel and asynchronous runs keep every declared business and record invariant |
| AW-15 | Declared coordination | A chain of runs declares its delivery, retries, ordering, deferral, compensation and closure |
| AW-16 | Sealed authority | Execution carries out exactly the authority and composition the snapshot seals |
