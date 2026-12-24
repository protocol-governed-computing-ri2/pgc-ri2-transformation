# Design 1a — Model and Mathematical Foundation

This document sets out the model behind Protocol-Governed Computing (PGC). The model says what a
specification can name, which rules it must obey, how it runs and how anyone can check a run. It
partitions a business system, gives each part one owner and states the checks that keep the parts
consistent. WebWallet illustrates the rules throughout.

The model leads, and RI-2 follows it. When RI-2 and the model disagree, the model answers first:
either RI-2 changes, or the model changes for a stated reason. Section 16 lists what the model asks
of RI-2 today.

Each rule appears first in plain words. A few rules also appear in set notation, which makes them
exact. The plain words always say the same thing, so a reader can skip every formula.

| Symbol | Read it as |
|---|---|
| $A \subseteq B$ | Everything in $A$ is also in $B$ |
| $A \cup B$ | $A$ and $B$ together |
| $A \cap B$ | What $A$ and $B$ have in common |
| $A \setminus B$ | What is in $A$ and missing from $B$ |
| $\varnothing$ | Nothing: an empty set |
| $\lvert A\rvert$ | How many items $A$ holds |
| $f : A \to B$ | $f$ gives each item of $A$ exactly one item of $B$ |
| $x \in A$ | $x$ is one of the items of $A$ |

## 1. Partitioning a system

A software architect divides a business system into parts that change independently while the
rules that hold the system together stay true. **Separation of concerns** gives each part one clear
responsibility, limits its authority to that responsibility and makes its dependencies explicit.

PGC starts with a **business capability**: something the system must be able to do, such as
accepting a user. The business capabilities within a boundary form its **capability surface**. A
designer starts with the whole system and divides its surface until one workflow carries each
business decision or action.

Three questions guide the division.

| Design question | Principle |
|---|---|
| Who has authority to make this decision? | Give each business responsibility one owner. State the policy that limits its authority |
| Which facts must change together? | Keep changes that succeed or fail together inside one transaction |
| What does another part need to know? | Declare the fact it may read or the event it may receive, and the authority it needs to act |

**The failure test** finds a transaction boundary. List the partial outcomes a failure could leave
behind. If any of them breaks a rule that must always hold, keep the changes in one transaction or
redraw the boundary. Separate transactions work when every in-between state is valid. Then name who
completes, retries or compensates an unfinished process.

### 1.1 The system as a governed state machine

The **state** of a system is the set of business facts it records at one moment. A **transition**
changes those facts. A **policy** says which states and transitions are allowed and who may act. An
**atomic workflow** says how the system responds to a command, an event or a deadline. A **state
workflow** carries out a requested record operation under the caller's authority.

Together these form a governed state machine. Given the current state and a trigger, the
specification names the responsible workflow, the conditions under which it may act and the
outcomes it may produce. An outcome may leave the state unchanged.

PGC separates the business decision from the mechanics of storing its result.

| Concept | Meaning |
|---|---|
| Record | One stored instance of a record type. The record type declares its fields, identity rule, uniqueness rules and lifecycle |
| Atomic workflow | The one workflow that carries one business capability. It decides which record changes the business rules require |
| State workflow | One of eight platform workflows that alone read and change records. It checks and stages each change an atomic workflow requests |
| Transaction | The changes the platform commits together or discards together. One run of an atomic workflow may call several state workflows, all inside one transaction |

## 2. The model in five layers

The model describes a system in five layers. Each layer answers one question and has one owner.

| Layer | Question | What it holds | Owner |
|---|---|---|---|
| 1. Vocabulary | What can a specification name? | The kinds of declaration, and the links allowed between them | The standard |
| 2. Rules | What must a specification satisfy? | Statements that a specification makes true or false | The standard, then the platform profile, then the domain |
| 3. Specification | What does this system declare? | One finite set of declarations and their links: a sealed snapshot | The governed unit |
| 4. Runs | What may happen when it runs? | The records, and the histories the specification allows | Worked out from the specification |
| 5. Binding | Who and what makes it real, and how can anyone tell? | Links from the specification's names to real actors, components and records | The binding lanes |

The first three layers stay fixed between releases. Records change in the fourth layer at every
run. Keeping the layers apart keeps "what the system declares" apart from "what has happened".

The three lanes of each scope sit across these layers. Policy artifacts state rules (layer 2).
Behavior artifacts declare what the system does (layer 3), and their runs make up layer 4. Binding
artifacts make up layer 5.

### 2.1 Vocabulary

The vocabulary lists the kinds of thing a specification can name: an atomic workflow, a component
contract, an actor, a grant, a record type. It also lists the links each kind may have. A workflow
*calls* a contract. A component *realizes* a contract. A grant *lets* an actor start a workflow.
A link belongs to the vocabulary just as a kind does, and much of a system's meaning lives in its
links. A count of declarations loses that meaning.

A kind code in RI-2 joins three things: a scope (platform, domain or federation), a lane (policy,
behavior or binding) and a concept. `DBWF` is the domain scope, the behavior lane and the workflow
concept. When one concept appears at two scopes under the same rules, the scope is a setting of
that concept, and the two codes name one kind of thing. `PERB` and `DERB` are a candidate pair:
each binds a capability to a component, one for the platform and one for a domain. A pair that
obeys different rules at each scope stays two kinds.

Some kinds describe the vocabulary and the rules themselves. In RI-2 these are the kind vocabulary
(`PPKV`), the kind contracts (`PPKC`), the admissibility table (`PPAD`) and the projection
contracts (`PPPJ`). RI-2 writes them as artifacts so that a machine can read the language it
checks. They describe the language, and every other kind describes a system. A study of how many
concepts systems need counts only the second group.

### 2.2 Rules

A rule is a statement that a specification makes true or false. "Each atomic workflow has exactly
one ingress" is a rule. So is "each record type has exactly one owning subdomain".

Rules build up in layers. The standard states the rules every system obeys. A platform profile adds
rules for its platform. A domain adds rules for itself. **Each added rule can only rule things
out.** Every specification a domain's rules accept, its profile and the standard accept too. This
is why a profile cannot add a capability the standard leaves out, and a domain cannot add one its
platform leaves out.

**A domain's rules speak only about the domain.** A domain adds rules about its own workflows,
records and actors. It leaves the meaning of the platform's declarations as the platform states it.
Mathematicians call such an addition *conservative*. Construction can check it: read against the
platform's declarations alone, the domain's rules say nothing the platform's rules did not already
say.

### 2.3 Specification

A specification is one set of declarations and the links between them. A sealed snapshot is one
specification. It is finite: it names a fixed number of workflows, contracts and record types.

**Construction checks every rule against the specification.** The specification is finite and the
rules are fixed, so each check ends with yes or no, and the same input always gets the same answer.
That is why construction can be deterministic. **Admission** means the specification passes every
rule that applies to it.

### 2.4 Runs

The specification stays fixed while the system runs, and the records change. A **history** is the
sequence of steps one run takes: its trigger, each state workflow call, each component call, its
outcome and its event. The specification allows a set of histories, and that set includes refusals
and failures.

Some rules judge every step: "only the owner of a transition stages it" holds at each call. Other
rules judge a whole run: "a pending notice ends as sent, failed or uncertain by its deadline" holds
only once the run is complete. Before the deadline, that obligation is still open.

### 2.5 Binding

Binding connects the names in a specification to real things. It has three parts, and each part has
its own test.

| Part | Connects | To | Test |
|---|---|---|---|
| Security binding | An actor, a trigger and a grant | An identified and authenticated actor, or the standing authority for a mediated start | Policy permits every grant used. A missing grant refuses the start |
| Runtime binding | A contract | A component, by digest, and a place to run it | The component does what the contract says, including its observable effects |
| Evidence binding | A claim about a run | The records that prove it | The records settle the claim (Section 10) |

The three parts describe one specification, so they share its names. Each part is declared,
checked and replaced on its own, and every replacement needs a new admission. **A binding grants no
business authority.** A component that passes its check gains no right to be invoked.

Another component may replace a bound one when it does what the same contract says. That is the
whole test for substitution. A check contract is the case where the platform's condition evaluator
does the work. One link, *realizes*, covers both cases: a component realizing a contract, and the
evaluator realizing a check.

## 3. Four classes of rule

Every rule belongs to one of four classes. The class says where the rule can be checked.

| Class | The rule judges | Checked by | Example |
|---|---|---|---|
| Structural | The specification itself | Construction, at admission | Each workflow has exactly one ingress |
| Step | Every step of every run | The runtime, at each step | The runtime refuses a write outside the owning subdomain |
| Obligation | A complete run | The runtime and the evidence | A pending notice ends as sent, failed or uncertain by its deadline |
| Comparison | Two or more runs side by side | Analysis, then structural rules that guarantee it | Evidence never reveals a private input |

**Each rule has one home, and the home matches its class.** A structural rule checked only at run
time lets a broken release through. A comparison rule cannot be checked on a single run, so the
platform turns it into structural rules about what records may hold. Every requirement of the
standard sits in exactly one place, and its place suits its class.

## 4. Two views of one system

Stakeholders and governance look at the same software from two sides.

- **The stakeholder view** follows business purpose. A system contains subsystems, and each
  subsystem groups the domains that serve its purpose. A finance subsystem may group a commercial
  banking domain and an investment banking domain, each from a different vendor.
- **The governance view** follows authority. It is flat. Each domain answers to its own authority,
  and a federation composes domains as peers. A finance domain and a mail domain stand side by
  side.

Both views are true at once. The subsystem helps people find and check the capabilities they need.
Authority starts at the domain.

### 4.1 Levels of responsibility

| Level | View | Scope | Question for the designer |
|---|---|---|---|
| System | Stakeholder | The whole | Which outcomes must the system provide? |
| Subsystem | Stakeholder | One major business purpose | Which domains together serve this purpose? |
| Domain | Governance | One owner's capabilities, released together | Which provider governs these capabilities? |
| Subdomain | Governance | Record types with one owner and one transaction boundary | Which records change together? |
| Atomic workflow | Governance | One business capability | Which single responsibility can one workflow carry out under explicit authority? |

A subsystem groups domains for stakeholders. Policies, ledgers and snapshots belong to domains, so
the subsystem sits outside the chain of authority. Each domain belongs to exactly one subsystem. A
domain contains one or more subdomains. Each subdomain contains one or more atomic workflows, and
each atomic workflow belongs to exactly one subdomain. The platform owns the eight state workflows.
Each atomic workflow calls only the record operations it needs. A computation with no record access
calls none.

### 4.2 Composition and federation

A **federation** composes domains through a sealed manifest. The manifest names each member's
sealed release and every interaction the members may have. Each member keeps its own identity,
authority, records, placement and release cycle. A domain may belong to several federations, and a
federation refers to its members without containing them.

The members' authorities decide what the federation is.

- A federation whose members all answer to one authority is a **composition**.
- A federation whose members answer to two or more authorities, each of which accepts the
  federation, is a **true federation**.

Each member names, in its own policy, the federations that may compose it. Construction admits a
manifest only when every member it lists accepts its federation.

**Joining members.** Each member passes its own rules. The members share an interface: the events
one publishes and another receives, the service requests one makes and another answers, and the
platform under them all. When the members agree on that interface, the federation asks one
question. Does the joined whole still pass every member's rules? Where the answer depends on more
than the members declare, the federation states its own rules in its manifest and its policy. A
federation is **closed** when every rule the joined whole needs has a home in a member or in the
federation.

### 4.3 Example: registering a user and opening a wallet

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
governance reads the domain directly. Identity and Wallet are sibling subdomains of WebWallet. The
three rounded shapes are atomic workflows, each with its own business responsibility. Position
alone carries meaning: it shows containment.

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
authority. A federation connects those domains by referring to their sealed releases and naming the
interactions it permits.

### 4.4 Containment and refinement

The responsibility structure is a tree. The system is the root. Its children are the domains, then
the subdomains, then the atomic workflows. The tree records who is responsible for which
capabilities. Authority starts at the domains, and a federation is a separate link between them.

**Each child takes responsibility for part of its parent's behavior.** Write $B_v$ for the
behavior that scope $v$ specifies, and $c$ for any child of $v$. The child's behavior lies inside
its parent's:

$$
B_c \subseteq B_v
$$

**Together, the children cover the parent.** Every capability the parent specifies belongs to at
least one child. The test stops at an atomic workflow, which has no children.

$$
\bigcup_{c\ \text{a child of}\ v} B_c = B_v
$$

A capability the parent promises and no child carries is a gap. Section 7 adds the check that no
two atomic workflows claim the same responsibility.

**Each domain belongs to exactly one subsystem.** Write $G$ for the domains and $K$ for the
subsystems. The function $\operatorname{sub}: G \to K$ gives each domain its one subsystem.

Requirements and delivered capabilities use the same stakeholder vocabulary. The link $q$ maps
each domain capability to the stakeholder capabilities it serves, and $q[B_g]$ is what domain $g$
provides, in stakeholder terms. Two providers can both offer primary care and still keep distinct
workflows, policies and records.

**Each subsystem is covered by its domains.** Write $C_k$ for the capabilities the stakeholders of
subsystem $k$ expect. The domains of that subsystem, whichever vendors provide them, together carry
every one of them:

$$
C_k \subseteq \bigcup_{\operatorname{sub}(g)=k} q[B_g]
$$

## 5. Policy encloses behavior

Policy states the constraints. Behavior describes how the system acts within them. Bindings choose
implementations and placement and grant no business authority.

| | Policy | Behavior |
|---|---|---|
| Answers | What must hold? | What happens? |
| Form | Rules that are true or false: profiles, constitutions, record types and their lifecycles | Steps that run: workflows, events, component contracts, ingress and egress |
| Time | Applies for the lifetime of the admitted version | Occurs in time: runs, events and transitions |
| Change | Rare. Each change judges again everything that claims it | Frequent. It keeps the policy it claims |
| Sealing | First | After the policy it claims |

Construction checks that each declared action has an applicable rule. At execution, the runtime
evaluates the conditions that depend on the current actor, record or request. A release may declare
approval of a pending user while one particular approval attempt still fails.

**Policy defines a space, and behavior moves within it.** Two relations stay apart.

- **Policy judges behavior.** Behavior claims one policy, and construction judges it against that
  policy alone.
- **Domain policy narrows platform policy.** A domain's space lies inside its platform's space.
  Narrowing relates two policies.

**A test for any artifact: remove it and see what changes.** When the system does less, the
artifact was behavior. When the system may do more because fewer refusals apply, the artifact was
policy. A building code and a building design relate the same way, as do a type system and a
program.

Policy may require a capability, permit it without requiring it, or rule it out. Authority comes
only from a declared permission.

**What is required lies inside what is specified, and what is specified lies inside what is
permitted.** For a business scope $v$, write $Q_v$ for its required capabilities, $B_v$ for its
specified capabilities and $P_v$ for its permitted capabilities. A conforming specification
satisfies

$$
Q_v \subseteq B_v \subseteq P_v
$$

A policy may permit both opening and closing accounts while one release offers only opening. A
child narrows the permissions of its parent. An admitted release keeps the policy version under
which construction admitted it, so new authority needs a governed policy change first.

### 5.1 Platform policy and the state workflows

Business policy says which actions a domain permits. Platform policy limits the operations
available to carry them out.

The platform defines eight state workflows once, for every domain. Four manage record types during
a release. Four manage records during runs. Every platform profile refers to the same eight. A
profile may constrain their use and choose storage bindings that meet their contracts. A domain
declares its record types and permissions, and a subdomain may narrow them further.

| | Record type, in a release | Record, in a run |
|---|---|---|
| Create | `CREATE_RECORD_TYPE` | `CREATE_RECORD` |
| Read | `READ_RECORD_TYPE` | `READ_RECORD` |
| Update | `UPDATE_RECORD_TYPE` | `UPDATE_RECORD` |
| Delete | `DELETE_RECORD_TYPE` | `DELETE_RECORD` |

Atomic workflows and state workflows hold different privileges, and no workflow is both. The eight
state workflows split into four for record types and four for records. The number eight counts
definitions. Many runs may call the same definition at once.

**A workflow may request a record operation only when the platform, the domain and the subdomain
all permit it.** Write $U(w,x)$ for the record operations atomic workflow $w$ requests in context
$x$, the caller and target of one call. Write $L_p(x)$, $L_g(x)$ and $L_h(x)$ for the operations
the platform profile, the domain and the subdomain permit in that context, and $S_{rec}$ for the
four record operations. Then

$$
U(w,x) \subseteq S_{rec} \cap L_p(x) \cap L_g(x) \cap L_h(x)
$$

A subdomain that adds no restriction inherits its domain's permissions. Passing this test is
necessary, and the state workflow still checks more: the record, the fields, the transition and the
current state. Only the release process changes a record type, so a registration command reaches
records alone.

### 5.2 Specification and execution

A **specification** describes the permitted outcomes for every supported input and state. An
**execution trace** records what happened in one run. The specification gives the conditions for
accepting or rejecting a user. The trace shows which decision one reviewer made, what authorized it
and which facts changed.

## 6. Atomic workflows and the authority to change records

An **atomic workflow** is the one workflow that carries one business capability. It holds the
conditions under which its action may proceed, the data it needs and the outcomes it may produce.
The domain declares it once under a stable identity. Many runs may execute it at the same time.

An atomic workflow usually acts on one business entity. The record type declares the entity's
fields. The workflow requests only the fields it needs, and the called state workflow enforces the
permitted access and transition. One business action may change several related records in the
same transaction.

### 6.1 Steps and operations

**Each step of an atomic workflow invokes one operation.** Every operation has a contract and an
owner. The model has three forms of operation.

| Form | Owner of the contract | Example |
|---|---|---|
| State workflow call | The platform | `ACCEPT_USER` calls `UPDATE_RECORD` |
| Component contract call | The domain | A send step calls the contract for sending a notice |
| Service request | Another domain, through its public atomic workflow | A notice workflow asks the contact domain for a delivery address |

An atomic workflow has at least one step. A state workflow call carries the platform's contract, so
a workflow whose steps are all state workflow calls meets its contracts through the platform's.

### 6.2 The workflow's three transport contracts

Three contracts describe how an atomic workflow meets its surroundings.

| Contract | Purpose |
|---|---|
| Ingress (`TI_`) | How a command, event or deadline fills the workflow's inputs |
| Egress (`TE_`) | What each outcome returns to the caller |
| Event (`EV_`) | The business fact the workflow announces when its run commits |

WebWallet's `ACCEPT_USER` takes a user reference and the reviewer's grounds through its ingress. It
checks that the user awaits review, and asks `UPDATE_RECORD` to change only `stage` and `grounds`.
The caller receives the outcome through egress. A successful commit announces `USER_ACCEPTED`. A
refusal returns its reason and announces nothing.

Three questions separate the responsibilities in a change of state.

| Question | Responsible part |
|---|---|
| Who defines the record type and its lifecycle? | One subdomain owns each record type |
| Who decides whether to request a transition? | Exactly one atomic workflow in that subdomain owns each transition |
| Who may stage the stored change? | The called state workflow checks the request and stages it |

In WebWallet, Identity owns the user record type. Five atomic workflows show how business decisions
map to record operations.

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

### 6.3 The ownership rule

**Each transition has exactly one owning atomic workflow, in the subdomain that owns its record
type.** A transition names its record type, its operation and the change it permits. Write $T$ for
the declared transitions and $W$ for the atomic workflows. The function
$\operatorname{Owner}: T \to W$ gives each transition its one owner. The function $h$ gives each
record type and each atomic workflow its subdomain. For every transition $t$,

$$
h(\operatorname{Owner}(t)) = h(\operatorname{Type}(t))
$$

In words: the owner and the record type sit in the same subdomain.

An atomic workflow may own several transitions. A read-only atomic workflow owns none.

**A state workflow stages a change only for the transition's owner.** Three state workflows change
records: `CREATE_RECORD`, `UPDATE_RECORD` and `DELETE_RECORD`. A request to apply a transition is
staged only when the requesting workflow owns that transition and calls one of these three.

Only state workflows hold the storage binding that changes records. Component transforms and
component side effects reach records only through them. The platform keeps its evidence and
recovery data apart from records.

An atomic workflow declares in `affects` the record types it may change, and in `reads` the further
record types it may read. It reads through `READ_RECORD`, and may read across the subdomains of its
own domain. It changes records only in its own subdomain. A link and both its ends belong to one
subdomain. A reference may cross the boundary, and access still comes only from a declared read. A
reader in another domain uses a **projection**: a local copy of selected facts the owning domain
publishes.

### 6.4 One transaction per run

**A run commits all of its changes or none of them.** Write $X$ for the committed state and
$\Delta$ for everything one transaction proposes to change. When the transaction commits, the new
state is $X$ with $\Delta$ applied. When it aborts, the state stays $X$. A run may use provisional
identities in its later calls, and other runs see none of its staged changes until it commits.

An abort leaves evidence of its cause. A policy refusal and a failed commit are distinct outcomes.
The platform coordinates the transaction across the record operations in the run. The four
guarantees below cover committed state, and each binding must demonstrate them.

| Property | What the platform guarantees |
|---|---|
| Atomicity | All changes in the transaction take effect together, or none do |
| Consistency | Each committed change keeps the business rules and integrity constraints that apply |
| Isolation | Concurrent runs in a subdomain give the same result as some serial order, including the values they read |
| Durability | A committed change survives a crash and recovery |

WebWallet registration creates a user, an email fingerprint, an issued handle and two links.
Atomicity commits all five together, or none of them.

Isolation matters when two reviewers accept and reject the same user at once. Both workflows
require `awaiting_review`, and both may see it. At most one decision commits. After a conflict, the
other run rechecks its precondition before it proceeds.

A successful run commits its records, its outcome and its event together. Only then does the
platform acknowledge completion or deliver the event. A workflow that reacts to the event runs in a
separate transaction. When that second run fails, the first commit stands. Any compensation is an
authorized action of its own. A transaction cannot undo an action an outside service already took.
Before it retries an uncertain effect, the platform recovers the effect's outcome from the effect
journal and the service, or uses a request identity the service can deduplicate. When neither is
possible, the platform reports the uncertainty and follows the declared recovery procedure.

### 6.5 Parallel execution

Serializability is the isolation target. The runtime runs operations in parallel where their
dependencies allow. During registration, the links depend on identities that earlier calls return,
and the independent creations run at once inside the same transaction.

**Two transactions can run in parallel safely when neither writes a fact the other reads or
writes.** The facts include uniqueness keys, conditions and checks that something is absent. Two
registrations may both depend on an email fingerprint being free, and their new user identities
alone would hide that conflict. Write $R_i$ and $W_i$ for the facts transaction $i$ reads and
writes. With complete dependencies, the safe case is

$$
W_i \cap W_j = \varnothing, \qquad
W_i \cap R_j = \varnothing, \qquad
R_i \cap W_j = \varnothing
$$

Transactions may share reads. Where dependencies overlap, the runtime orders the work or validates
speculative results at commit. After a concurrency conflict, a retry evaluates the rules against
the current state. A business refusal ends the request. Construction refuses a storage binding that
cannot enforce these guarantees.

The serializability target covers the local transaction. A workflow that relies on a fact from
another subdomain declares how current that fact must be. When correctness needs one indivisible
change across records, those records belong to one subdomain.

## 7. Additive decomposition and completeness

A designer checks for gaps and for overlaps. In WebWallet, leaving out `REJECT_USER` leaves a
required decision with no owner. Giving two atomic workflows independent authority to reject the
same applicant assigns that decision twice.

Within a domain $g$, each business capability has a stable identity apart from any workflow name.
The designer confirms when two names express the same decision. Construction checks the declared
identities. Write $K_i$ for the capabilities atomic workflow $i$ carries.

**Each atomic workflow carries exactly one capability, and that capability is specified and
permitted:**

$$
\lvert K_i\rvert = 1, \qquad K_i \subseteq B_g \subseteq P_g
$$

**No two atomic workflows carry the same capability:**

$$
K_i \cap K_j = \varnothing \quad \text{for different workflows } i \text{ and } j
$$

Sharing a state workflow adds no overlap. Two atomic workflows may update the same fields and still
meet this rule.

**Behavioral completeness: every specified capability has an owner.**

$$
\bigcup_i K_i = B_g
$$

A capability in $B_g$ that no workflow carries needs an owner. A capability required ($Q_g$) and
missing from the specification ($B_g$) is a missing requirement, even when every specified
capability has an owner.

**Full policy coverage: the specification uses every permission of the domain's policy**, so
$B_g = P_g$. A release can be behaviorally complete and still leave permissions unused.

No two workflows share a capability, so capabilities can be counted per workflow and added up
without counting any of them twice. Completeness still rests on the sets being equal, not on
totals. A weighting can give a missing capability zero weight, and a rule that constrains several
workflows adds no capability to the count.

## 8. Interaction between independently owned capabilities

The responsibility tree says who is responsible. The **interaction graph** says who depends on
whom. In Figure 1, Identity and Wallet sit side by side, and an event connects their workflows
while each keeps its own records.

Each node of the graph is a participant: an actor, the scheduler or a workflow. Each arrow is one
governed interaction, and it names five things: its source, its target, the kind of interaction,
the authority behind it and the contract it uses.

A command, event or deadline can start a run. A record operation takes part in that run. A
cross-domain service request reaches a public atomic workflow through its command path. The
manifest must permit the request, and the receiving domain must authorize the action. The reply
uses egress. The receiving run has its own transaction.

Each atomic workflow has one ingress, one egress and one event contract. Ingress declares how each
trigger fills the workflow's inputs. Egress maps outcomes to what the caller receives. Neither
transport stores data.

| Trigger | Meaning | Authority to act |
|---|---|---|
| Command | An actor requests an action | The actor rule of the workflow's constitution |
| Event | A workflow reports a fact to admitted subscribers | Each receiver's own standing policy |
| Deadline | The scheduler reports that a record has spent its declared time in a state | The receiver's standing policy, and whether the wait still applies |

Each successful run announces one event, and the event never changes. A refused or failed run
leaves evidence and announces nothing. The event reports what happened, and each receiver's own
policy decides what it may do about it.

WebWallet's `ACCEPT_USER` in Identity announces `USER_ACCEPTED`. `CREATE_WALLET` in Wallet may then
run under WebWallet's standing policy. It reads the user through a declared read, and changes only
Wallet records.

### 8.1 State workflow calls within a run

An atomic workflow calls a state workflow through a typed request. The request names the record
type, the target, the requested change or selection, and any expected revision. The runtime
supplies the verified caller, the transaction, the authority and the snapshot. A snapshot
identifies the sealed release under which the workflow runs. The runtime takes the caller's
privileges from this trusted context alone.

The state workflow returns a provisional result through egress, and records the call as a step of
the run. Only the enclosing run commits its changes and announces the event that may start a
subscriber.

### 8.2 When an event starts a workflow

**An event starts a receiving workflow only when two things hold in the same admitted
configuration.** A declared link runs from the event to the receiver's ingress, and its guard
holds. The receiver holds a grant that lets it start on that event. A link without a grant starts
nothing, and a grant without a link starts nothing. A receiver that may start has no promise of
delivery or of success.

The event's definition decides neither of these. The receiver's ingress, its input mapping, its
guard and its grant decide them. This keeps three choices independent. A policy may keep an event
as evidence and refuse a receiver. It may start a receiver and keep only the run's own evidence. It
may do both.

Two shapes follow from this rule.

- **Fan-out.** One event may start several receivers. Each receiver needs its own link and its own
  grant. When Identity accepts a user, a wallet domain could open one wallet for each currency it
  offers, each through its own workflow.
- **Convergence.** Two events may reach one receiver. The receiver's guard tests the record's state,
  so the second event finds the work already done. Exactly-once effects still need the
  deduplication rules of Section 8.4 and evidence from execution.

### 8.3 Validating an interaction

Before construction admits a release, the checker establishes that each interaction meets five
conditions.

1. Each participant and activation path resolves. An event that crosses domains is published by its
   source and subscribed in the federation manifest.
2. The contracts in the relevant snapshots agree. Every required input has an explicit mapping.
   Events carry only permitted fields of changed records, and only fields that stay for the
   record's whole life.
3. An actor rule or a standing policy authorizes the action, apart from the permission to receive
   its trigger.
4. Each state workflow call uses a permitted state workflow, fields and subdomain. For a change, the
   calling atomic workflow owns the transition. Each record operation takes part in the current
   transaction.
5. Egress covers every outcome. When a later event advances a waiting record, its path fills the
   workflow key from the identity of a carried record of the required type.

At execution, the platform checks the current conditions and records the trigger, the initiating
actor when there is one, the authority, the decision, the run and the snapshot. **Causation** names
what triggered the run. **Correlation** connects related events. Each delivery attempt leaves its
own evidence, including when a condition prevents a run.

### 8.4 Delivery and recovery

The platform may queue a whole business request before it starts. It records the request and its
recovery context durably before it acknowledges the request as pending. On resumption it checks the
authority again. A volatile cache holds only work the platform can rebuild.

A retry after a lost acknowledgement carries the original request identity, caller and input. The
platform returns the committed outcome, and repeats neither the change nor the event. Reusing the
identity with different input fails. Each listener uses the event identity and the receiving
workflow as a deduplication key, and commits that key with the receiving run's effects. Delivery
may repeat. A repeat cannot commit a second effect. An event may also settle without starting a
run.

## 9. Recursive normative refinement

A stakeholder grouping checks coverage (Section 4.4). The system root and the subsystem give a
domain no authority. Inside a domain, compare a subdomain or atomic workflow $c$ with its parent $v$,
using the same business capabilities on both sides.

**A child's permissions lie inside its parent's, and a child's behavior lies inside both its
parent's behavior and its own permissions:**

$$
P_c \subseteq P_v, \qquad B_c \subseteq B_v \cap P_c
$$

Platform constraints apply separately, to operations. For a given caller and target $x$, the
subdomain permits no more than the domain, and the domain permits no more than the platform
(Section 5.1):

$$
L_h(x) \subseteq L_g(x) \subseteq L_p(x)
$$

A business decision and a storage operation mean different things. The checker connects them by
following the decision's declared calls.

WebWallet may allow both acceptance and rejection. Identity assigns only acceptance to
`ACCEPT_USER`. `UPDATE_RECORD` can write either value, and the acceptance workflow still gains no
authority to reject.

## 10. Evidence and privacy

A **verifier** is a party allowed to read some of a run's records: an auditor, a regulator, the
person the run concerned, or another domain. Each verifier sees part of each run. Two questions
about what a verifier sees govern every evidence obligation.

**A claim is proved when the records settle it.** Take any two runs that look the same to the
verifier. If a claim is true of one, it must be true of the other. Then the verifier's records
settle the claim. If two runs look the same and the claim differs between them, the records fall
short, and the platform must record more.

**A secret stays private when the records cannot reveal it.** Take two runs that differ only in a
private input. If they look the same to the verifier, the records keep the secret.

Both tests use one thing: what each verifier sees. The platform chooses what it records so that,
for each verifier, every required claim is settled and every protected input stays hidden. These
are comparison rules (Section 3). The platform makes them hold through structural rules about which
fields records and events may carry.

**Example: a notice that cannot be sent.** A notice workflow reads the recipient's address and then
sends. In one run it finds no address and ends with `no_address`. In another it sends, and ends
with `notice_sent`. The sending component's check record exists in both runs, so that record
settles neither claim. The verifier must see which path the run took. When the mail server accepts
the message, the records settle "the server accepted it". They leave "the applicant received it"
open, and the claim the platform makes must say only what its records settle.

Each evidence obligation names four things: the claim, the records that settle it, the verifier,
and what follows when the proof is missing. The obligation exists before the run, and the records
appear as the run proceeds. A refusal can owe evidence even though it announces no event.

## 11. Independent concerns and the size of the vocabulary

How many independent concerns does a governed system have? The model answers with a test, and the
number depends on what the test is applied to.

**A kind is redundant when the rest of the specification settles it.** Take two valid
specifications that agree on every other kind and link. If they must also agree on this kind, the
others settle it, and the kind adds nothing. If two valid specifications agree everywhere else and
differ on this kind, the kind carries a decision of its own.

For example, narrow one grant so that a receiver refuses a start it used to accept. Keep the
workflow, its ingress and its event unchanged. The two releases hold the same number of artifacts
of every kind, and they differ in who may start the workflow. So the grant carries its own
decision, and a count of artifacts cannot see it.

**Count the kinds that nothing else settles.** That count belongs to a stated class of systems and
one vocabulary. Two vocabularies can say the same things in different words, and their counts can
differ. So the model looks for a smallest vocabulary for a stated class, and expects to find more
than one.

**State the class without the vocabulary.** "Every system RI-2 can express" makes the test
circular. State the class in business terms instead. A first candidate: systems with explicit
business responsibilities, governed changes of state, independently authorized interactions and
checkable obligations, including refusals, failures and recovery. A system in the class that the
vocabulary can express only through an unwritten convention is a counterexample. A business
decision hidden inside a component or in free text does not count as expressed.

**Artifact counts measure coverage.** How many artifacts of each kind a store holds shows which
kinds the examples use. A kind with no artifacts marks a gap in the examples, and is no reason by
itself to retire the kind. Several kinds that always appear once per workflow are still separate
when each carries its own decision.

Five experiments apply the test.

| Experiment | What it does | What a result shows |
|---|---|---|
| Vary one decision | Change one grant, one component or one evidence obligation, and hold everything else fixed | A valid pair that differs in one decision shows that decision is independent |
| Seek a rule that derives a kind | Propose a rule that works out one kind from the others, then look for two valid specifications that break it | One such pair disproves the rule |
| Merge or remove a kind | Translate the examples into the smaller vocabulary and back. Compare authority, ownership, allowed histories, refusals and evidence | A lost distinction names what the smaller vocabulary cannot keep |
| Join two complete domains | Compose them with delegation, revocation, retries and partial failure | An obligation with no home shows a missing link, rule or concern |
| Try an unfamiliar system | Apply the fixed vocabulary to a workload chosen in advance, such as providers leaving a health care federation while patient records stay available | A counterexample narrows the class or calls for an extension |

In RI-2 today, 45 kind codes use 35 concepts. Ten codes repeat a concept at a second scope. Several
platform kinds describe the language. The number of independent concerns is open.

## 12. Deterministic specification by progressive refinement

Explicit, governed refinement steps turn the business problem into a specification that
construction can use.

**Each step takes the current specification and one explicit design decision, and produces the
next specification.** Write $M_0$ for the admitted business problem, $x_i$ for the decisions at
step $i$ and $f_i$ for the rule the step applies:

$$
M_{i+1} = f_i(M_i, x_i)
$$

With the same inputs and the same rule versions, the result is always the same. When several
allocations meet the constraints, a declared decision chooses one before construction proceeds.
Each step records the decision, the rule or business requirement behind it, and the questions that
remain. Execution order is a separate concern, which the transaction rules of Section 6 govern.

### 12.1 Closure without invention

A specification is **closed** when every required decision has an explicit basis and every
applicable check passes. When Wallet depends on acceptance and no policy authorizes opening a wallet
after acceptance, construction reports the missing authorization. The event alone supplies none.

The checker names gaps, conflicts and ambiguous declarations. The designer resolves each one
through an explicit decision or an applicable rule. A guessed default could change the business
requirement or grant authority nobody intended. So the checker reports the question and leaves the
answer to the designer.

### 12.2 Checking closure

Before construction, the checker answers each question from the declarations and their rules.

| Check | Question |
|---|---|
| Scope | Does every scope hold one place in the tree, with one root and no cycles? Does every domain belong to exactly one subsystem? |
| Narrowing | Does each layer of rules only rule things out? Do the domain's rules speak only about the domain? |
| Policy | Do business permissions narrow within each domain, and do requested operations meet the applicable platform constraints? |
| Coverage | Is each subsystem covered? Within each domain, does every required capability appear, and does every specified capability have exactly one owner? |
| Ownership | Does each record type have one owning subdomain, and each transition one owning atomic workflow in that subdomain? |
| Steps | Does every step invoke a state workflow, a component contract or a service request, and does every contract resolve to its realization? |
| Interactions | Do the activation paths and state workflow calls pass the checks of Section 8.3? Does every event activation have both a link and a grant? |
| Binding | Does policy permit every grant? Does every runtime binding name a component checked against its contract? |
| Evidence | Does every evidence obligation name its claim, records, verifier and the consequence of missing proof? |
| Transaction | Can the binding commit every required change, outcome and event together, and protect the facts each decision depends on? |
| References | Does every reference resolve to the intended declaration and version in the snapshot or its declared dependencies? |

A missing or contradictory answer blocks construction. The checker names the declarations involved,
so the designer can resolve them. Closure establishes what the specification says. Tests at run
time establish how the implementation behaves.

## 13. The machine-readable model

Construction takes the admitted specification as its source. The model holds the following, grouped
by layer.

#### Vocabulary and rules (layers 1 and 2)

1. **Kinds and links:** the kinds a specification may name, their scope, lane and concept, and the
   links each kind may have.
2. **Policy:** the applicable standard, platform and domain rules, their scope, their versions and
   the class of each rule.

#### Specification (layer 3)

3. **System identity and scope:** the boundary of the business system and its declared purpose.
4. **Subsystems:** each subsystem's purpose, its expected capabilities, its domains and their
   mappings to stakeholder capabilities.
5. **Responsibility tree:** the containment of scopes, and the capabilities each one carries.
6. **Behavior:** workflows, their steps, business rules, conditions, transitions and permitted
   outcomes.
7. **Atomic workflows:** each workflow's identity and the one business capability it carries.
8. **State workflows:** references to the eight platform workflows, their typed contracts and the
   operations each caller may request.
9. **Records and ownership:** object and link types, identity rules, fields, constraints,
   lifecycles, owning subdomains and the atomic workflow that owns each transition.
10. **Contracts:** inputs, outputs, events and interactions.
11. **Interactions:** the links between independently owned capabilities, and the federations each
    domain accepts.

#### Runs (layer 4)

12. **Transaction and recovery rules:** groups of changes that commit together, read dependencies,
    isolation, request identity, retries and delivery evidence.

#### Binding (layer 5)

13. **Authorization:** actor rules for commands, and standing policies and grants for events and
    deadlines.
14. **Realization:** for each contract, the component or platform facility that realizes it, and
    where it runs.
15. **Evidence obligations:** for each claim, its records, its verifier and the consequence of
    missing proof.

#### Across all layers

16. **Closure evidence:** open declarations, invariant checks and the evidence of closure.
17. **Version and snapshot identity:** the admitted domain snapshots, the platform definitions and
    each federation manifest that refers to them.

The model keeps declarations apart from derived results. Each derived artifact and each validation
result traces back to the declarations and refinement rules that produced it.

## 14. Snapshot and construction boundary

**Admission** is construction's decision to approve one release for governed execution.
Construction admits a domain whole. Its snapshot seals the workflows, contracts, record types,
policies, subscriptions and bindings that govern its runs. A contract keeps its identity when it
changes, and the snapshot identifies the definition that applies.

Each version of a federation manifest refers to specific member snapshots and lists the permitted
interactions. Version 0 seals on the genesis of the federation's platform. Each later version seals
on the version before it. A new release of one member leaves the existing manifest as it was, and a
later manifest version adopts it.

A snapshot identifies what a domain may execute. An atomic workflow identifies one business
capability within that snapshot. A placement binding says where the capability runs, so moving a
workload to another machine keeps its authority and ownership.

### 14.1 Readiness

Before the first registration, the release process calls `CREATE_RECORD_TYPE` to establish each
sealed record type. It verifies their revisions, indexes, bindings, permissions and recovery
facilities. A deployment is ready with zero records, and a missing facility blocks readiness.

Changes to record types carry their own administrative authority and release transactions. A new
revision passes compatibility and migration checks. Retirement keeps the definitions needed to
read retained records and evidence.

### 14.2 Record lifecycle

`DELETE_RECORD` removes a record from active use. Archival keeps an inactive record. Restoration
returns an eligible record to use. Erasure removes named fields for good. Each of these follows the
record type's declared lifecycle within the eight state workflows.

Forgetting a user keeps the record's identity. One transaction moves the stage and erases the named
fields together. Erasure across replicas, indexes, caches, backups and outside processors completes
later, and needs its own evidence under the applicable retention and hold rules.

## 15. Core invariants

A proposed partition explains how each rule holds before construction, and how execution evidence
shows the guarantees at run time.

| ID | Invariant | Requirement |
|---|---|---|
| I-01 | Parent containment | Every child's capability surface lies within its parent's |
| I-02 | Policy containment | Specified behavior covers every required capability and stays within its applicable policy |
| I-03 | Recursive refinement | A child policy stays within its parent policy |
| I-04 | Exclusive capability ownership | Within a domain, each specified business capability belongs to exactly one atomic workflow |
| I-05 | Record and transition ownership | Each record type belongs to one subdomain. Each transition has exactly one owning atomic workflow in that subdomain |
| I-06 | Additive accounting | Capabilities with distinct owners add up without double counting |
| I-07 | Explicit interaction | Governed contracts and links carry all communication across boundaries |
| I-08 | Explicit authority | An admitted path permits delivery. An actor rule or standing policy separately authorizes the action |
| I-09 | Closure without invention | The checker reports each missing or ambiguous declaration for the designer to resolve |
| I-10 | Snapshot integrity | A complete domain release identifies its sealed parts. Each manifest version names its member releases and its authorized baseline |
| I-11 | One transaction per run | Each run that changes records commits within one subdomain under serializable isolation, with atomicity, consistency and durability |
| I-12 | Exclusive change privilege | Only `CREATE_RECORD`, `UPDATE_RECORD` and `DELETE_RECORD` change records |
| I-13 | Shared definitions | Every platform profile refers to the same eight state workflows. Concurrent runs keep their transactions separate |
| I-14 | Publication and recovery | Only a committed run announces an event. A retry with the same identity and input recovers any committed outcome without repeating its effects |
| I-15 | Subsystem partition | Each domain belongs to exactly one subsystem, and its domains cover each subsystem's expected capabilities |
| I-16 | Member acceptance | A manifest lists only members that accept its federation |
| I-17 | Narrowing only | Each layer of rules only rules things out. A domain's rules speak only about the domain |
| I-18 | Rule placement | Each requirement has one home, and the home matches the rule's class |
| I-19 | Three step forms | Every step invokes a state workflow, a component contract or a service request, and every contract resolves to one realization |
| I-20 | Binding correctness | Policy permits every grant. Every realization does what its contract says. No binding grants business authority |
| I-21 | Event activation | An event starts a receiver only through a declared link and the receiver's own grant |
| I-22 | Evidence sufficiency | For each verifier, the records settle every claim the platform must prove |
| I-23 | Evidence privacy | For each verifier, the records reveal no protected input |
| I-24 | Federation closure | Every rule the joined federation needs has a home in a member or in the federation |

## 16. What the model asks of RI-2

Each item gives the model's rule, where RI-2 stands and the change to study. The model decides the
direction, and the regression decides when RI-2 is ready to follow.

| # | Model rule | RI-2 today | Change to study |
|---|---|---|---|
| 1 | At least one step, in three forms (I-19) | Design 3a asks for at least one component contract and describes two step forms. Most workflows call only state workflows, and one uses a service request (`ask`) | Restate design 3a around steps and the three forms |
| 2 | One link, *realizes*, covers components and the condition evaluator (Section 2.5) | Check contracts declare no realization | Declare the platform's condition evaluator as the realization of every check contract |
| 3 | An effect class says what retry and recovery need (Section 6.4) | `DBCS` covers both reading from and changing an outside system | Test whether an outside read and an outside change need separate classes |
| 4 | Authority lives in rules, not in text (Section 12.1) | Each grant carries a free-text reason. Some reasons say "only the reply completes it" beside a command grant | Write grant reasons as conditions construction checks. Then decide which workflows keep a command path |
| 5 | One concept at two scopes is one kind (Section 2.1) | Ten codes repeat a concept at a second scope | Test each pair. Merge the pairs that obey the same rules, and keep apart the pairs that differ |
| 6 | Language kinds sit in layers 1 and 2 (Section 2.1) | `PPKV`, `PPKC`, `PPAD` and `PPPJ` sit beside system kinds in platform policy | Mark the language kinds, and test whether `PPEC` belongs with them |
| 7 | Each requirement's home matches its class (I-18) | The census checks that each requirement has exactly one home | Record each requirement's class in the census, and check its home against it |
| 8 | A domain's rules speak only about the domain (I-17) | Construction checks that a domain narrows its platform | Add the check that a domain's rules leave platform declarations unchanged |
| 9 | Every evidence obligation names its claim, records, verifier and missing-proof consequence (Section 10) | Platform evidence records each run's snapshot, workflow, outcome and cause | Write the obligations for one workflow end to end, starting with a notice that can end as `no_address` |
| 10 | A kind with no artifacts marks a gap in the examples (Section 11) | `PBCT` and `DPLT` have no artifacts | Find examples that need them before considering retirement |
