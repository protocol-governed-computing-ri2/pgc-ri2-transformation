# Design 1a — Model and Mathematical Foundation

This document sets out how Protocol-Governed Computing (PGC) partitions a business system, who owns
each part, and the checks that keep the parts consistent. It uses WebWallet to illustrate the rules. Set notation makes the structural checks precise.
The designer supplies the business meaning. Execution evidence tests the runtime guarantees.

## 1. Partitioning a system

A software architect divides a business system into parts that change independently while the
rules that hold the system together stay true. **Separation of concerns** gives each part one clear
responsibility, limits its authority to that responsibility and makes its dependencies explicit.

PGC starts with a **business capability**: something the system must be able to do, such as
accepting a user. The set of business capabilities within a boundary is its **capability
surface**. A designer starts with the whole system and partitions its surface until one workflow
carries each business decision or action.

Three questions guide the partition.

| Design question | Principle |
|---|---|
| Who has authority to make this decision? | Give each business responsibility one owner. State the policy that limits its authority |
| Which facts must change together? | Keep changes that succeed or fail together inside one transaction |
| What does another part need to know? | Declare the fact it may read or the event it may receive, and the authority it needs to act |

**The failure test** helps locate a transaction boundary. List the partial outcomes that a
failure could leave behind. If any would violate a rule that must always hold, keep the changes
in one transaction or redesign the boundary. Separate transactions are a candidate when every
intermediate state is valid. Specify who completes, retries or compensates an unfinished process.

### 1.1 The system as a governed state machine

The **state** of a system is the set of business facts it records at a given time. A
**transition** changes those facts. A **policy** defines which states and transitions are allowed
and who may act. An **atomic workflow** describes how the system responds to a command, an event or a
deadline. A **state workflow** performs a requested operation under the caller’s authority.

Together these form a governed state machine. Given the current state and a trigger, the
specification names the responsible workflow, the conditions under which it may act and the
outcomes it may produce. An outcome may leave the state unchanged.

PGC separates the business decision from the mechanics of storing its result.

| Concept | Meaning |
|---|---|
| Record | One stored instance of a record type. The record type declares its fields, identity rule, uniqueness rules and lifecycle |
| Atomic workflow | The one workflow that carries one business capability. It decides which record changes the business rules require |
| State workflow | One of eight platform workflows that alone read and change records. It checks and stages each change an atomic workflow requests |
| Transaction | The set of changes the platform commits together or discards together. One run of an atomic workflow may call several state workflows, all inside one transaction |

The designer records these responsibilities, policies and dependencies in a machine-readable
specification. Construction uses it to check that the parts fit together, and to work out the
artifacts each part needs to run.

## 2. Two views of one system

Stakeholders and governance look at the same software from two sides.

- **The stakeholder view** follows business purpose. A system contains subsystems, and each
  subsystem groups the domains that serve its purpose. A finance subsystem may group a commercial
  banking domain and an investment banking domain, each from a different vendor.
- **The governance view** follows authority. It is flat. Each domain answers to its own authority,
  and a federation composes domains as peers. A finance domain and a mail domain stand side by
  side.

Both views are true at once. The subsystem helps people find and check the capabilities they need.
Authority starts at the domain.

### 2.1 Levels of responsibility

| Level | View | Scope | Question for the designer |
|---|---|---|---|
| System | Stakeholder | The whole | Which outcomes must the system provide? |
| Subsystem | Stakeholder | One major business purpose | Which domains together serve this purpose? |
| Domain | Governance | One owner's capabilities, released together | Which provider governs these capabilities? |
| Subdomain | Governance | Record types with one owner and one transaction boundary | Which records change together? |
| Atomic workflow | Governance | One business capability | Which single responsibility can one workflow carry out under explicit authority? |

A subsystem groups domains for stakeholders. Policies, ledgers and snapshots belong to domains, so
the subsystem sits outside the chain of authority. Each domain belongs to exactly one subsystem. A domain contains one or more
subdomains. Each subdomain contains one or more atomic workflows, and each atomic workflow belongs
to exactly one subdomain. The platform owns the eight state workflows. Each atomic workflow calls only the
record operations it needs. A computation with no record access calls none.

### 2.2 Composition and federation

A **federation** composes domains through a sealed manifest. The manifest names each member's
sealed release and every interaction the members may have. Each member keeps its own identity,
authority, records, placement and release cycle. A domain may belong to several federations, and a
federation references its members without containing them.

The members' authorities decide what the federation is.

- A federation whose members all answer to one authority is a **composition**.
- A federation whose members answer to two or more authorities, each of which accepts the
  federation, is a **true federation**.

Each member names, in its own policy, the federations that may compose it. Construction admits a
manifest only when every member it lists accepts its federation.

### 2.3 Example: registering a user and opening a wallet

An online services system offers financial services, among other things. One provider operates
WebWallet: people register, a reviewer accepts or rejects each applicant, and an accepted user who
supplies a valid public key opens a digital wallet.

WebWallet divides its work between two subdomains. **Identity** manages registration and review.
**Wallet** manages accounts. The figure follows Identity down to three of its atomic workflows.

```mermaid
flowchart TB
    subgraph system["System — Online services"]
        subgraph finance["Subsystem — Financial services (a view)"]
            subgraph domain["Domain — WebWallet"]
                subgraph identity["Subdomain — Identity"]
                    register(["Register user"])
                    accept(["Accept user"])
                    reject(["Reject user"])
                end
                wallet["Subdomain — Wallet"]
            end
        end
    end
    style system fill:#EDF3FC,stroke:#385A89,color:#162F52
    style finance fill:#F7FBFC,stroke:#306875,color:#123F48,stroke-dasharray: 6 4
    style domain fill:#C4E4DC,stroke:#216756,color:#123E34
    style identity fill:#FAF0D4,stroke:#946014,color:#593B09
    classDef workflow fill:#194B47,stroke:#123D39,color:#FFFFFF
    class register,accept,reject workflow
    style wallet fill:#FAF0D4,stroke:#946014,color:#593B09
```

**Figure 1.** The dashed region is the stakeholder's subsystem. It groups WebWallet for people, and
governance reads the domain directly. Identity and Wallet are sibling subdomains of WebWallet. The three rounded shapes
are atomic workflows, each with its own business responsibility. Only position carries meaning: it
shows containment.

Apply the failure test to two points in this example.

**Acceptance and account opening commit separately.** When the public key is invalid, the
applicant still passed the review. Identity commits the acceptance and announces it. Wallet then
refuses to open the account, and the acceptance stands.

**Registration needs one transaction.** WebWallet creates a user, reserves the email address
through a unique fingerprint, issues a handle and links both to the user. A handle is the public
name the service gives the user. If the last link fails, an orphaned reservation would block the
person's next attempt. So Identity owns all five record types, and the registration workflow calls
`CREATE_RECORD` five times inside one transaction. The platform commits all five records together.

The same split holds at a larger scale. In a national health care system, a primary care
subsystem may group many providers' domains. Each provider governs its own domain under its own
authority. A federation connects those domains by referencing their sealed releases and naming the
interactions it permits.

### 2.4 Containment and refinement

Write the responsibility structure as a rooted tree $H=(V_H,E_H)$. The root is the system. Its
children are the domains, then the subdomains, then the atomic workflows. Each edge joins a scope
to one of its children. The tree records who is responsible for which capabilities. Authority
starts at the domains, and a federation is a separate relation over them.

A child takes responsibility for part of its parent's specified behavior. Write $B_v$ for the
behavior of scope $v$.

$$
B_c \subseteq B_v \qquad (c \in \operatorname{Children}(v))
$$

For each scope with children, the decomposition is complete when its children together
account for every capability it specifies. The test stops at an atomic workflow.

$$
\bigcup_{c\in\operatorname{Children}(v)} B_c = B_v
$$

A capability the parent promises and no child carries is a gap. Section 5 adds the check that no
two atomic workflows claim the same responsibility.

**Subsystems partition the domains.** Write $G$ for the set of domains and $\Sigma$ for the set of
subsystems. Each domain belongs to exactly one subsystem, so a total function assigns it:

$$
\sigma : G \to \Sigma
$$

Use the same stakeholder vocabulary for requirements and delivered capabilities. Let $q$ link
each domain capability to the stakeholder capabilities it serves. Write $q[B_g]$ for the set of
capabilities that domain $g$ provides in that vocabulary. Two providers can both offer primary
care while retaining distinct workflows, policies and records.

For each subsystem $k$, write $C_k$ for the capabilities its stakeholders expect. The subsystem is
covered when its domains together carry every one of them, whichever vendors provide those
domains:

$$
C_k \subseteq \bigcup_{g \in G,\ \sigma(g)=k} q[B_g]
$$

## 3. Policy encloses behavior

Policy states the constraints. Behavior describes how the system acts within them. Bindings
select implementations and placement without granting business authority.

| | Policy | Behavior |
|---|---|---|
| Answers | What must hold? | What happens? |
| Form | Rules that are true or false: profiles, constitutions, record types and their lifecycles | Steps that run: workflows, events, component contracts, ingress and egress |
| Time | Applies for the lifetime of the admitted version | Occurs in time: runs, events and transitions |
| Change | Rare. Each change judges again everything that claims it | Frequent. It keeps the policy it claims |
| Sealing | First | After the policy it claims |

Construction checks that each declared action has an applicable rule. At execution, the
runtime evaluates conditions that depend on the current actor, record or request. A release
may declare approval of a pending user while a particular approval attempt still fails.

**Policy defines a space, and behavior moves within it.** Two relations stay apart:

- **Policy judges behavior.** Behavior claims one policy, and construction judges it against that
  policy alone.
- **Domain policy narrows platform policy.** A domain's space lies inside its platform's space.
  Narrowing relates two policies.

**A test for any artifact: remove it and see what changes.** When the system does less, the
artifact was behavior. When the system may do more because fewer refusals apply, the artifact was
policy. A building code and a building design relate the same way, as do a type system and a
program.

Policy may require a capability, permit it without requiring it, or exclude it. Authority comes
only from a declared permission.

For a governed business scope $v$, write $Q_v$ for required capabilities, $B_v$ for specified
capabilities and $P_v$ for permitted capabilities. A conforming specification satisfies

$$
Q_v \subseteq B_v \subseteq P_v
$$

A policy may permit both opening and closing accounts while one release offers only opening. A
child narrows the permissions of its parent. An admitted release keeps the policy version under
which construction admitted it, so new authority needs a governed policy change first.

### 3.1 Platform policy and the state workflows

Business policy governs which actions a domain permits. Platform policy limits the operations
available to carry them out.

The platform defines eight state workflows once, for every domain. Four manage record types during
a release. Four manage records during runs. Every platform profile references the same eight. A
profile may constrain their use and choose storage bindings that meet their contracts. A domain
declares its record types and permissions, and a subdomain may narrow them further.

| | Record type, in a release | Record, in a run |
|---|---|---|
| Create | `CREATE_RECORD_TYPE` | `CREATE_RECORD` |
| Read | `READ_RECORD_TYPE` | `READ_RECORD` |
| Update | `UPDATE_RECORD_TYPE` | `UPDATE_RECORD` |
| Delete | `DELETE_RECORD_TYPE` | `DELETE_RECORD` |

Write $W$ for the set of atomic workflows and $S$ for the set of state workflows. The two sets hold
different privileges.

$$
W \cap S = \varnothing, \qquad
S = S_{type} \mathbin{\dot\cup} S_{rec}, \qquad
|S_{type}| = |S_{rec}| = 4
$$

The number eight counts definitions. Many runs may call the same definition at once.

For an atomic workflow $w$ in execution context $x$, let $U(w,x)$ be the record operations it
requests. Let $L_p(x)$, $L_g(x)$ and $L_h(x)$ be the operations the platform profile, the domain
and the subdomain permit for that caller and target. A call is permitted only when

$$
U(w,x) \subseteq S_{rec} \cap L_p(x) \cap L_g(x) \cap L_h(x)
$$

A subdomain that adds no restriction inherits its domain's permissions. Membership in this set is
necessary and not sufficient: the state workflow also checks the record, the fields, the transition
and the current state. Only the release process changes a record type, so a registration command
reaches records alone.

### 3.2 Specification and execution

A **specification** describes the permitted outcomes for every supported input and state. An
**execution trace** records what happened in one run. The specification gives the conditions for
accepting or rejecting a user. The trace shows which decision one reviewer made, what authorized
it and which facts changed.

## 4. Atomic workflows and the authority to change records

An **atomic workflow** is the one workflow that carries one business capability. It holds the
conditions under which its action may proceed, the data it needs and the outcomes it may produce.
The domain declares it once under a stable identity. Many runs may execute it concurrently.

An atomic workflow usually acts on one business entity. It calls state workflows to create, read, update
or delete records. The record type declares the entity's fields. The workflow requests only the
fields it needs, and the called state workflow enforces the permitted access and transition. One
business action may change several related records in the same transaction.

Three contracts describe how an atomic workflow meets its surroundings.

| Contract | Purpose |
|---|---|
| Ingress (`TI_`) | How a command, event or deadline fills the workflow's inputs |
| Egress (`TE_`) | What each outcome returns to the caller |
| Event (`EV_`) | The business fact the workflow announces when its run commits |

WebWallet's `ACCEPT_USER` takes a user reference and the reviewer's grounds through its ingress.
It checks that the user awaits review, and asks `UPDATE_RECORD` to change only `stage` and
`grounds`. The caller receives the outcome through egress. A successful commit announces
`USER_ACCEPTED`. A refusal returns its reason and announces nothing.

Three questions separate the responsibilities in a change of state.

| Question | Responsible part |
|---|---|
| Who defines the record type and its lifecycle? | One subdomain owns each record type |
| Who decides whether to request a transition? | Exactly one atomic workflow in that subdomain owns each transition |
| Who may stage the stored change? | The called state workflow checks the request and stages it |

In WebWallet, Identity owns the user record type. Five atomic workflows show how business
decisions map to record operations.

| Atomic workflow | Business effect | State workflow calls |
|---|---|---|
| `REGISTER_NEW_USER` | Creates the user in `awaiting_review` with its related records and links | Five calls to `CREATE_RECORD` |
| `ACCEPT_USER` | Moves a pending user to `accepted` | `READ_RECORD`, then `UPDATE_RECORD` |
| `REJECT_USER` | Moves a pending user to `rejected` | `READ_RECORD`, then `UPDATE_RECORD` |
| `FORGET_USER` | Moves an accepted user to `forgotten` and erases the named personal fields | `READ_RECORD`, then `UPDATE_RECORD` |
| `LIST_USERS` | Returns an authorized selection of users | `READ_RECORD` |

Acceptance and rejection both update `stage` and `grounds`. The reviewer makes the decision. The
atomic workflow checks that the business rules allow it. `UPDATE_RECORD` checks the transition the
calling workflow owns, and stages the change.

### 4.1 The ownership invariant

Let $T$ be the set of declared transitions. Each transition names its record type, its operation
and the change it permits, and $\operatorname{Type}(t)$ gives its record type. The function $h$
maps each record type and each atomic workflow to its subdomain. The owner of a transition and its
record type belong to the same subdomain.

$$
\operatorname{Owner}: T \to W, \qquad
h(\operatorname{Owner}(t)) = h(\operatorname{Type}(t)) \quad (t \in T)
$$

An atomic workflow may own several transitions. A read-only atomic workflow owns none. Let
$S_w$ hold the three state workflows that change records: `CREATE_RECORD`, `UPDATE_RECORD` and
`DELETE_RECORD`. A request by $w$ to apply transition $t$ through state workflow $s$ is staged only
when

$$
\operatorname{Stage}(w,t,s) \implies w = \operatorname{Owner}(t) \ \land\ s \in S_w
$$

Only state workflows hold the storage binding that changes records. Component transforms and
component side effects reach records only through them. The platform keeps its evidence and
recovery data apart from records.

An atomic workflow declares in `affects` the record types it may change, and in `reads` the further
record types it may read. It reads through `READ_RECORD`, and may read across subdomains of its own
domain. It changes records only in its own subdomain. A link and both its ends belong to one
subdomain. A reference may cross the boundary, and access still comes only from a declared read. A reader in another domain
uses a **projection**: a local copy of selected facts the owning domain publishes.

### 4.2 One transaction per run

Write $X$ for the committed state and $\tau$ for one transaction. A run may use provisional
identities in later calls within $\tau$, and other runs see none of its staged changes. Write
$\Delta_\tau$ for the complete proposed change. Holding other transactions fixed,

$$
X' =
\begin{cases}
\operatorname{Apply}(X,\Delta_\tau) & \text{when the transaction commits} \\
X & \text{when it aborts}
\end{cases}
$$

An abort leaves evidence of its cause. A policy refusal and a failed commit are distinct
outcomes. The platform coordinates the transaction across the record operations in the run.
The four guarantees below cover committed state. Each binding must demonstrate them.

| Property | What the platform guarantees |
|---|---|
| Atomicity | All changes in the transaction take effect together, or none do |
| Consistency | Each committed change keeps the business rules and integrity constraints that apply |
| Isolation | Concurrent runs in a subdomain give a result equal to some serial order, including the values read |
| Durability | A committed change survives a crash and recovery |

WebWallet registration creates a user, an email fingerprint, an issued handle and two links.
Atomicity commits all five together, or none of them.

Isolation matters when two reviewers accept and reject the same user at once. Both workflows
require `awaiting_review`, and both may see it. At most one decision can commit. After a conflict,
the other run must recheck its precondition before it can proceed.

A successful run commits its records, its outcome and its event together. Only then does the
platform acknowledge completion or deliver the event. A workflow that reacts to the event runs in a
separate transaction. When that second run fails, the first commit stands. Any compensation is an
authorized action of its own. A transaction cannot undo an action already
taken by an outside service. Before retrying an uncertain effect, recover its outcome from the
effect journal and the service, or use a request identity the service can deduplicate. If neither
is possible, report the uncertainty and follow the declared recovery procedure.

### 4.3 Parallel execution

Serializability is the isolation target. The runtime runs operations in parallel where their
dependencies allow. During registration, the links depend on identities that earlier calls return,
and the independent creations may proceed at once inside the same transaction.

Write $R_i$ and $W_i$ for the facts transaction $\tau_i$ reads and writes, including uniqueness
keys, predicates and absence checks. Two registrations may both depend on an email fingerprint
being free, and their new user identities alone would hide that conflict. With complete dependencies, a sufficient
condition for two transactions to have no read or write conflict is

$$
W_i \cap W_j = \varnothing, \qquad
W_i \cap R_j = \varnothing, \qquad
R_i \cap W_j = \varnothing
$$

Transactions may share reads. Where dependencies overlap, the runtime orders the work or validates
speculative results at commit. After a concurrency conflict, a retry evaluates the rules against current state.
A business refusal ends the request. Construction refuses a storage binding that cannot enforce these guarantees.

The serializability target covers the local transaction. A workflow that relies on a fact from
another subdomain declares how current that fact must be. When correctness needs an indivisible
change across records, those records belong to one subdomain.

## 5. Additive decomposition and completeness

A designer checks for gaps and for overlaps. In WebWallet, leaving out `REJECT_USER` leaves a
required decision unassigned. Giving two atomic workflows independent authority to reject the same
applicant assigns that decision twice.

Within domain $g$, give each business capability a stable identity independent of the workflow
name. The designer confirms when two names express the same decision. For each atomic workflow
$i$, let $K_i$ contain the single capability it carries. Construction checks declared identities.

$$
|K_i|=1
$$

$$
K_i \subseteq B_g \subseteq P_g
$$

Distinct atomic workflows of a domain carry disjoint responsibilities. Sharing a state workflow
adds no overlap: two atomic workflows may update the same fields and still meet this rule.

$$
K_i \cap K_j = \varnothing \quad (i \ne j)
$$

**Behavioral completeness** means that every specified capability has an owner.

$$
\bigcup_{i=1}^{n} K_i = B_g
$$

Each capability in $B_g \setminus \bigcup_i K_i$ needs an owner. The set $Q_g \setminus B_g$ identifies
missing requirements even when every specified capability has an owner.

**Full policy coverage** means that the specification uses every permission of the domain's
policy.

$$
B_g = P_g
$$

A release can be behaviorally complete and leave permissions in $P_g \setminus B_g$ unused.

For a measure $\mu$ on these sets, disjoint regions allow additive accounting.

$$
\sum_{i=1}^{n}\mu(K_i)
= \mu\left(\bigcup_{i=1}^{n}K_i\right)
\leq \mu(B_g) \leq \mu(P_g)
$$

Completeness uses set equality. A measure may give zero weight to a missing capability. A rule
that constrains several regions adds no capability to the count.

## 6. Interaction between independently owned capabilities

The tree $H$ says who is responsible. The **interaction graph** says who depends on whom. In
Figure 1, Identity and Wallet sit side by side, and an event connects their workflows while each
keeps its own records.

$$
G_I = (V_I, E_I)
$$

Each vertex is a participant: an actor, the scheduler or a workflow. Each directed edge is one
governed interaction.

$$
e = (\text{source}, \text{target}, \text{interaction}, \text{authorization}, \text{contract})
$$

A command, event or deadline can start a run. A record operation participates in that run.
A cross-domain service request reaches a public atomic workflow through its command path. The
manifest must permit the request and the receiving domain must authorize the action. The reply
uses egress. The receiving run has its own transaction.

Each atomic workflow has one ingress, one egress and one event contract. Ingress declares how each
trigger fills the workflow's inputs. Egress maps outcomes to what the caller receives. Neither
transport stores data.

| Trigger | Meaning | Authority to act |
|---|---|---|
| Command | An actor requests an action | The actor rule of the workflow's constitution |
| Event | A workflow reports a fact to admitted subscribers | Each receiver's own standing policy |
| Deadline | The scheduler reports that a record has spent its declared time in a state | The receiver's standing policy, and whether the wait still applies |

Each successful run announces one immutable event. A refused or failed run leaves evidence and
announces nothing. The event reports what happened, and the receiver's own policy decides what it
may do about it.

WebWallet's `ACCEPT_USER` in Identity announces `USER_ACCEPTED`. `CREATE_WALLET` in Wallet may then
run under WebWallet's standing policy. It reads the user through a declared read, and changes only
Wallet records.

### 6.1 State workflow calls within a run

An atomic workflow calls a state workflow through a typed request. The request names the record
type, the target, the requested change or selection, and any expected revision. The runtime
supplies the verified caller, the transaction, the authority and the snapshot. A snapshot
identifies the sealed release under which the workflow runs. The runtime takes the caller's
privileges from this trusted context alone.

The state workflow returns a provisional result through egress, and records the call as a step of
the run. Only the enclosing run commits its changes and announces the event that may start a
subscriber.

### 6.2 Validating an interaction

Before construction admits a release, the checker establishes that each interaction meets five
conditions.

1. Each participant and activation path resolves. An event that crosses domains is published by its
   source and subscribed in the federation manifest.
2. The contracts in the relevant snapshots agree. Every required input has an explicit mapping.
   Events carry only permitted fields of changed records, and only fields that stay for the
   record's whole life.
3. An actor rule or a standing policy authorizes the action, apart from the permission to receive
   its trigger.
4. Each state workflow call uses a permitted state workflow, fields and subdomain. For a change,
   the calling atomic workflow owns the transition. Each record operation takes part in the
   current transaction.
5. Egress covers every outcome. When a later event advances a waiting record, its path fills the
   workflow key from the identity of a carried record of the required type.

At execution, the platform checks the current conditions and records the trigger, the initiating
actor when present, the authority, the decision, the run and the snapshot. **Causation** names what
triggered the run. **Correlation** connects related events. Each delivery attempt leaves its own
evidence, including when a condition prevents a run.

### 6.3 Delivery and recovery

The platform may queue a whole business request before it starts. It records the request and its
recovery context durably before it acknowledges the request as pending. On resumption it checks the
authority again. A volatile cache holds only work the platform can rebuild.

A retry after a lost acknowledgement carries the original request identity, caller and input. The
platform returns the committed outcome, and repeats neither the change nor the event. Reusing the
identity with different input fails. Each listener uses the event identity and receiving workflow as a
deduplication key. It commits that key with the receiving run’s effects. Delivery may repeat.
A repeat cannot commit a second effect. An event may also settle without starting a run.

## 7. Recursive normative refinement

A stakeholder grouping checks coverage (§2.4). The system root and subsystem give a domain
no authority. Inside a domain, compare a subdomain or atomic workflow $c$ with its parent $v$
using the same business capabilities on both sides.

$$
P_c \subseteq P_v, \qquad B_c \subseteq B_v \cap P_c
$$

Platform constraints apply separately to operations. For a given caller and target $x$, the
effective permissions of the domain and subdomain narrow the platform allowance (§3.1).

$$
L_h(x) \subseteq L_g(x) \subseteq L_p(x)
$$

A business decision and a storage operation have different meanings. Check the connection by
following the decision’s declared calls.

WebWallet may allow both acceptance and rejection. Identity assigns only acceptance to
`ACCEPT_USER`. `UPDATE_RECORD` can write either value, and the acceptance workflow still gains no
authority to reject.

## 8. Deterministic specification by progressive refinement

Explicit, governed refinement steps turn the business problem into a model construction can use.

Write $M_0$ for the admitted business problem. At step $i$, refinement rule $f_i$ takes the
current specification and the explicit design decisions $x_i$, and produces the next one.

$$
M_{i+1} = f_i(M_i, x_i)
$$

For fixed inputs and rule versions, the result is reproducible. When several allocations meet the
constraints, a declared decision selects one before construction proceeds. Each step records the
decision, the rule or business requirement behind it, and the questions that remain. Execution
order is a separate concern, which the transaction rules of Section 4 govern.

### 8.1 Closure without invention

A specification is **closed** when every required decision has an explicit basis and every
applicable check passes. When Wallet depends on acceptance and no policy authorizes opening a wallet
after acceptance, construction reports the missing authorization. The event alone supplies none.

The checker names gaps, conflicts and ambiguous declarations. The designer resolves each one
through an explicit decision or an applicable rule. A guessed default could change the business
requirement or grant authority nobody intended, so the checker reports the question and leaves the
answer to the designer.

### 8.2 Checking closure

Before construction, the checker answers each question from the declarations and their rules.

| Check | Question |
|---|---|
| Scope | Does every scope hold one place in the tree, with one root and no cycles? Does every domain belong to exactly one subsystem? |
| Policy | Do business permissions narrow within each domain, and do requested operations meet the applicable platform constraints? |
| Coverage | Is each subsystem covered? Within each domain, does every required capability appear and every specified capability have exactly one owner? |
| Ownership | Does each record type have one owning subdomain, and each transition one owning atomic workflow in that subdomain? |
| Interactions | Do the activation paths and state workflow calls pass the checks of Section 6.2? |
| Transaction | Can the binding commit every required change, outcome and event together, and protect the facts each decision depends on? |
| References | Does every reference resolve to the intended declaration and version in the snapshot or its declared dependencies? |

A missing or contradictory answer blocks construction, and the checker names the declarations
involved so the designer can resolve them. Closure establishes what the model specifies. Tests at
run time establish how the implementation behaves.

## 9. The machine-readable model

Construction takes the admitted specification as its source. The model holds:

1. **System identity and scope:** the boundary of the business system and its declared purpose.
2. **Subsystems:** each subsystem’s purpose, its expected capabilities, its domains and their mappings to stakeholder capabilities.
3. **Responsibility tree:** the containment of scopes, and the capabilities each one carries.
4. **Policy:** the applicable platform and domain policies, their scope and their versions.
5. **Behavior:** workflows, business rules, conditions, transitions and permitted outcomes.
6. **Atomic workflows:** each workflow’s identity and the one business capability it carries.
7. **State workflows:** references to the eight platform workflows, their typed contracts and the
   operations each caller may request.
8. **Records and ownership:** object and link types, identity rules, fields, constraints,
   lifecycles, owning subdomains and the atomic workflow that owns each transition.
9. **Contracts:** inputs, outputs, events and interactions.
10. **Authorization:** actor rules for commands, and standing policies for events and deadlines.
11. **Interactions:** the relationships between independently owned capabilities, and the
    federations each domain accepts.
12. **Closure evidence:** open declarations, invariant checks and the evidence of closure.
13. **Version and snapshot identity:** the admitted domain snapshots, the platform definitions and
    each federation manifest that references them.
14. **Transaction and recovery rules:** groups of changes that commit together, read dependencies,
    isolation, request identity, retries and delivery evidence.

The model keeps declarations apart from derived results. Each derived artifact and each validation
result traces to the declarations and refinement rules that produced it.

## 10. Snapshot and construction boundary

**Admission** is construction's decision to approve one release for governed execution.
Construction admits a domain whole. Its snapshot seals the workflows, contracts, record types,
policies, subscriptions and bindings that govern its runs. A contract keeps its identity when it
changes, and the snapshot identifies the definition that applies.

Each version of a federation manifest references specific member snapshots and lists the permitted
interactions. Version 0 seals on the genesis of the federation's platform. Each later version seals on the
version before it. A new release of one member leaves the
existing manifest as it was, and a later manifest version adopts it.

A snapshot identifies what a domain may execute. An atomic workflow identifies one business
capability within that snapshot. A placement binding says where the capability runs, so moving a
workload to another machine keeps its authority and ownership.

### 10.1 Readiness

Before the first registration, the release process calls `CREATE_RECORD_TYPE` to establish each
sealed record type. It verifies their revisions, indexes, bindings, permissions and recovery
facilities. A deployment is ready with zero records, and a missing facility blocks readiness.

Changes to record types carry their own administrative authority and release transactions. A new
revision passes compatibility and migration checks. Retirement keeps the definitions needed to
interpret retained records and evidence.

### 10.2 Record lifecycle

`DELETE_RECORD` removes a record from active use. Archival keeps an inactive record. Restoration
returns an eligible record to use. Erasure removes named fields for good. Each of these intents
follows the record type's declared lifecycle within the eight state workflows.

Forgetting a user keeps the record's identity. One transaction moves the stage and erases the named
fields together. Erasure across replicas, indexes, caches, backups and external processors
completes later, and needs its own evidence under the applicable retention and hold rules.

## 11. Core invariants

A proposed partition explains how each rule holds before construction, and how execution evidence
shows the guarantees at run time.

| ID | Invariant | Requirement |
|---|---|---|
| I-01 | Parent containment | Every child's capability surface lies within its parent's |
| I-02 | Policy containment | Specified behavior covers every required capability and stays within its applicable policy |
| I-03 | Recursive refinement | A child policy stays within its parent policy |
| I-04 | Exclusive capability ownership | Within a domain, each specified business capability belongs to exactly one atomic workflow |
| I-05 | Record and transition ownership | Each record type belongs to one subdomain. Each transition has exactly one owning atomic workflow in that subdomain |
| I-06 | Additive accounting | Disjoint capability regions add up without double counting |
| I-07 | Explicit interaction | Governed contracts and relationships carry all communication across boundaries |
| I-08 | Explicit authority | An admitted path permits delivery. An actor rule or standing policy independently authorizes the action |
| I-09 | Closure without invention | The checker reports each missing or ambiguous declaration for the designer to resolve |
| I-10 | Snapshot integrity | A complete domain release identifies its sealed parts. Each manifest version names its member releases and its authorized baseline |
| I-11 | One transaction per run | Each run that changes records commits within one subdomain under serializable isolation, with atomicity, consistency and durability |
| I-12 | Exclusive change privilege | Only `CREATE_RECORD`, `UPDATE_RECORD` and `DELETE_RECORD` change records |
| I-13 | Shared definitions | Every platform profile references the same eight state workflows. Concurrent runs keep their transactions separate |
| I-14 | Publication and recovery | Only a committed run announces an event. A retry with the same identity and input recovers any committed outcome without repeating its effects |
| I-15 | Subsystem partition | Each domain belongs to exactly one subsystem, and each subsystem's expected capabilities are covered by its domains |
| I-16 | Member acceptance | A manifest lists only members that accept its federation |
