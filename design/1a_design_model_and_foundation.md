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

The table's examples use two small sets of WebWallet workflows:
$A = \{\text{accept}, \text{reject}, \text{list}\}$ and $B = \{\text{list}, \text{forget}\}$. The
two sets share one workflow, `list`.

```text
┌─ A ──────────────┐
│ accept           │
│ reject  ┌────────┼─ B ─────┐
│         │  list  │  forget │
└─────────┼────────┘         │
          └──────────────────┘
```

| Symbol | Read it as | Example |
|---|---|---|
| $A \subseteq B$ | Everything in $A$ is also in $B$ | $\{\text{list}\} \subseteq A$ is true. $A \subseteq B$ is false, because `accept` is missing from $B$ |
| $A \cup B$ | $A$ and $B$ together | $\{\text{accept}, \text{reject}, \text{list}, \text{forget}\}$: the whole of both boxes |
| $A \cap B$ | What $A$ and $B$ have in common | $\{\text{list}\}$: where the boxes overlap |
| $A \setminus B$ | What is in $A$ and missing from $B$ | $\{\text{accept}, \text{reject}\}$: the part of $A$ outside $B$ |
| $\varnothing$ | Nothing: an empty set | $A \cap \{\text{close}\} = \varnothing$: $A$ holds no `close` |
| $\lvert A\rvert$ | How many items $A$ holds | $\lvert A\rvert = 3$ and $\lvert A \cap B\rvert = 1$ |
| $f : A \to B$ | $f$ gives each item of $A$ exactly one item of $B$ | $\operatorname{sub}$ gives each workflow its one subdomain: $\operatorname{sub}(\text{accept}) = \text{Identity}$ |
| $x \in A$ | $x$ is one of the items of $A$ | $\text{reject} \in A$ is true. $\text{forget} \in A$ is false |
| $M \models T$ | Specification $M$ passes every rule in $T$ | The WebWallet snapshot passes every rule of its platform profile |
| $p \Rightarrow q$ | Whenever $p$ holds, $q$ holds too | A user is accepted $\Rightarrow$ the user was awaiting review |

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

The model describes a system in five layers. Each layer answers one question. Each has an
accountable source, or the model works it out from the other layers.

| Layer | Question | What it holds | Source |
|---|---|---|---|
| 1. Vocabulary | What can a specification name? | The kinds of declaration, and the links allowed between them | The standard |
| 2. Rules | What must a specification satisfy? | Statements that a specification makes true or false | The standard, then the platform profile, then the domain |
| 3. Specification | What does this system declare? | One finite set of declarations and their links: a sealed snapshot | The governed unit |
| 4. Runs | What may happen when it runs? | The records, and the histories the specification allows | Worked out from the specification and its binding |
| 5. Binding | Who and what makes it real, and how can anyone tell? | The meaning of the specification's names in one environment: real actors, components and records | The binding lanes |

**The layers are five aspects of one model.** Their numbers set no order of execution.

- **The specification holds the declarations from every lane, binding declarations included.** A
  declaration that names a component belongs to the specification. Finding that component and
  checking its use is binding. The call that actually happened belongs to a run.
- **Admission checks the specification against the structural rules.** It also checks the evidence
  of readiness that the stage requires. Anyone can inspect a partial seal. Execution needs a
  complete admitted release and a ready deployment.
- **Binding gives the specification's names their meaning in one environment.** The specification
  and that binding together decide which histories are allowed. An observed history is a
  candidate, and checking decides whether it is one of them.
- **Each verifier sees an authorized observation of each history:** the part of its records that
  the verifier may read.

The specification stays fixed between releases, and the records change at every run. Keeping the
layers apart keeps "what the system declares" apart from "what has happened".

**Policy, behavior and binding are responsibilities that cut across the layers.** Follow one grant.
The specification declares it. Policy limits it. Binding matches it to a caller or a standing
authority. The runtime enforces it at one start. A refusal can leave business state unchanged and
still produce evidence. One trigger may start no workflow, one workflow or several.

Later sections use a few short names for these layers. Each section says the same thing in words.

| Name | Means |
|---|---|
| $T$ | A set of rules |
| $M$ | One specification |
| $H$ | The histories a specification and its binding allow |
| $h$, $h'$ | Two histories |
| $O_v(h)$ | What verifier $v$ may see of history $h$ |

### 2.1 Vocabulary

The vocabulary lists the kinds of thing a specification can name: an atomic workflow, a component
contract, an actor, a grant, a record type. It also lists the links each kind may have. A workflow
*calls* a contract. A component *realizes* a contract. A grant *lets* an actor start a workflow.
A link belongs to the vocabulary just as a kind does, and much of a system's meaning lives in its
links. A count of declarations loses that meaning.

A kind code in RI-2 joins a scope (platform, domain or federation), a lane (policy, behavior or
binding) and a two-letter suffix. `DBWF` is the domain scope, the behavior lane and the workflow
suffix. **A suffix shared by two scopes is a lead, not a finding.** `PBSC` is scheduling and `DBSC`
is a service contract. When one concept does appear at two scopes, the scope may be a setting of a
single shared definition. `PERB` and `DERB` are a candidate: each binds a capability to a
component, one for the platform and one for a domain. The test translates each into the other and
back, and keeps the ownership and admission rules of both. A pair that fails that round trip stays
two kinds.

RI-2's kind contracts already sort its nine shared suffixes. Authority (`PPAU`, `DPAU`) and
execution runtime binding (`PERB`, `DERB`) are strong candidates for one definition each. The two
constitutions (`PPCN`, `DPCN`) share one shape. The other six suffixes name different concepts at
each scope: profile, actor, capability transform, capability side effect, scheduling against
service contract, and platform evidence against domain event. **A shared definition changes the
kind contracts and keeps every code**, because each code names a lane, and each lane has its own
owner.

Two kinds describe the language itself: the kind vocabulary (`PPKV`) and the kind contracts
(`PPKC`). RI-2 writes them as artifacts so that a machine can read the language it checks. Three
nearby platform policy kinds serve the system instead. The admissibility table (`PPAD`) states
rules about what may enter a proposal. The record field classification (`PPEC`) says which fields
evidence records may hold, so it supports privacy. The projection contracts (`PPPJ`) define what
readers of the governance see. An inventory of a business system leaves the two language kinds
out. A study of how the language itself is governed keeps them.

### 2.2 Rules

A rule is a statement that a specification makes true or false. "Each atomic workflow has exactly
one ingress" is a rule. So is "each record type has exactly one owning subdomain".

Rules build up in layers. The standard states the rules every system obeys. A platform profile adds
rules for its platform. A domain adds rules for itself. **Over one shared vocabulary, each added
rule can only rule things out.** Every specification a profile's rules accept, the standard accepts
too. This is why a profile cannot add a capability the standard leaves out.

A domain also adds vocabulary: its own workflows, records and actors. To compare a domain with its
platform, set the domain's own names aside and look at what remains. **What remains must be a
specification the platform accepts, with every platform declaration the domain refers to
unchanged.** Construction can check this.

The test runs one way. A domain that needs durable scheduling can choose only platforms that
provide it. That choice rules some valid platforms out for this domain, and it leaves their
declarations untouched. Mathematicians call a stronger property *conservative*: the addition proves
nothing new about the platform at all. The model claims that property only where a separate
argument supports it.

### 2.3 Specification

A specification is one set of declarations and the links between them. A sealed snapshot is one
specification. It is finite: it names a fixed number of workflows, contracts and record types.

**Construction checks every structural rule against the specification.** It writes those rules in
a language whose checks always finish, and reads fixed, versioned inputs. So each check ends with
yes or no, and the same input always gets the same answer. That is why construction can be
deterministic.

A finite snapshot still allows histories without end, and it cannot show that every component
finishes. For a rule about future runs, admission checks what the specification declares to
enforce it: the mechanism, its assumptions or a proof. Execution and later review supply the
observations that rule needs.

**Admission** means the specification passes every structural rule that applies to it, and
declares how each rule about runs is enforced.

### 2.4 Runs

The specification stays fixed while the system runs, and the records change. A **history** is the
sequence of steps one run takes: its trigger, each state workflow call, each component call, its
outcome and its event. The specification allows a set of histories, and that set includes refusals
and failures.

Some rules judge every step: "only the owner of a transition stages it" holds at each call. Other
rules judge a longer stretch of history: "a pending notice ends as sent, failed or uncertain by its
deadline". A deadline can span a request, a receiver's run and a later timeout. So its rule names
the clock, the start, the outcomes that end it and what recovery does. Once the deadline passes
with no required outcome, the history already breaks the rule, even when the run that started it
has ended.

### 2.5 Binding

Binding connects the names in a specification to real things. It has three parts, and each part has
its own test.

| Part | Connects | To | Test |
|---|---|---|---|
| Security binding | An actor, a trigger and a grant | An identified and authenticated actor, or the standing authority for a mediated start | Policy bounds every grant. A start needs an admitted route, its conditions met and a matching grant, all in one configuration |
| Runtime binding | A contract | A component, by digest, and a place to run it | The component does what the contract says, and meets every obligation that applies to it |
| Evidence binding | A claim about a run | The records that prove it | What the verifier may see settles the claim (Section 10) |

The three parts describe one specification, so they share its names. Each part is declared,
checked and replaced on its own, and every replacement needs a new admission. **A binding grants no
business authority.** A component that passes its check gains no right to be invoked.

**Each part supplies its own fact, and none stands in for another.** A route says a start can
reach the workflow. An authenticated identity says who asked. A passing component check says the
component fits its contract under the tested conditions. The run records the initiating identity,
when there is one, apart from the authority the receiver used.

**A replacement component meets every obligation of the one it replaces.** It does what the same
contract says. It also meets the obligations that apply to it: placement, authorization, effects,
retry, recovery and evidence. Admission rechecks everything that depends on it. A component can
return the same value and still repeat an outside effect when the platform retries it. That
replacement fails the recovery obligation.

A check contract may use the platform's condition evaluator, when its governing declaration names
the evaluator and the meaning it gives the check. One link, *realizes*, then covers both cases: a
component realizing a contract, and the evaluator realizing a check.

### 2.6 The structure behind the kind codes

A list of kind codes looks flat. Behind it sits a structure: four levels, roads with lanes, and the
links and wholes the kinds form. The model makes that structure explicit, so that construction
checks shapes the same way everywhere, instead of rule by rule.

#### Four levels

| Level | What it holds | Example |
|---|---|---|
| 3. How kinds are defined | The rules for writing any kind: the field language, and the categories that say what a kind may refer to | The kind contract for kind contracts |
| 2. Kinds | One definition per kind of declaration | The workflow kind and its contract |
| 1. Artifacts | The declarations of one system | `ACCEPT_USER` |
| 0. Records and evidence | What runs produce | One accepted user, and the record of the run that accepted them |

People write levels 1 to 3, and machines produce level 0. A platform stores levels 2 and 3 as
artifacts too, so a machine can read the language it checks. **Each kind declares its level.** The
language kinds then stand apart from the system kinds, with no separate list to keep.

#### Roads, lanes and facets

**Each scope is a road, and each road has one owner:** the platform, a domain or a federation.
**Each road has lanes: policy, behavior and binding.** A lane holds the kinds of one role, and the
road's owner governs every lane on it. **A lane may divide into facets.** The binding lane has three
(Section 2.5): security, runtime and evidence.

Every lane's artifacts are declarations in the specification. The lanes differ in what they
declare. The policy lane states rules (layer 2). The behavior lane declares what the system does
(layer 3). The binding lane fixes what the specification's names mean in an environment (layer 5).
The two remaining layers have no lane of their own. The vocabulary (layer 1) travels on the
platform's road, in its policy lane, as the language kinds. Runs (layer 4) have no lane, because
machines produce them and nobody authors them.

| Road | Policy lane | Behavior lane | Binding lane: security | Binding lane: runtime | Binding lane: evidence |
|---|---|---|---|---|---|
| Platform | Profiles, authority, constitutions, the language | State workflows, effects, placement, scheduling, storage, recovery, evidence, inspection | How the boundary identifies an actor, and who can reach it | Which component realizes each platform capability | Open |
| Domain | Profile, authority, constitution, subdomains, record types | Workflows, contracts, transforms, side effects, events, transports, actors | Who may start each workflow, through which trigger | Which component realizes each domain capability, and where it runs | Open |
| Federation | Profile, manifest | None | None | None | None |

**Binding stays a lane on each road, and is not a road of its own.** A road is an owner, and the
binding facets have different natural owners. A domain owner grants who may start its workflows.
A platform owner chooses how the boundary identifies actors. Read across both roads, the three
binding facets still form a useful view, the binding road, for comparing how each facet is met. A
road answers "who governs this". A view answers "what is being bound, everywhere".

The evidence facet is open on both roads. Evidence today sits in the platform's behavior lane
(where it lives and what protects it) and its policy lane (which fields evidence may hold).
Nothing in either binding lane connects a claim to the records that settle it (Section 10).

**Open question: does each lane admit only certain categories?** On a road, a vehicle's class
decides which lane it may use. A kind's category says what it may refer to, whether it carries
authority and how it stands toward execution. A candidate rule: policy lanes admit definitional
and normative kinds, and behavior lanes admit contractual, operational and participatory kinds. In
RI-2, 38 of the 45 kinds fit. The binding lanes have no category of their own, and each binding
kind borrows another lane's. No authored kind is evidential, because evidence is what runs produce.
The rule holds as a question until each exception has a reason or a new home.

The policy and behavior lanes have facets too. The kind-to-decision matrix suggests candidates:
authority, rules, unit description and records in the policy lane; computation, interaction,
effects and platform mechanism in the behavior lane. They stay candidates until the tests of
Section 11 confirm them.

#### The coordinates of a kind

Each kind sits at six coordinates.

| Coordinate | Says | Where it is declared |
|---|---|---|
| Level | Which of the four levels the kind belongs to | The kind vocabulary |
| Road | Which scope owns it | The kind code's first letter |
| Lane | Its role on that road | The kind code's second letter |
| Facet | Its part of the lane, where the lane has facets | The kind vocabulary |
| Concept | What it is, which may recur on several roads | The kind contract. A shared concept shares one definition |
| Category | What it may refer to, whether it carries authority and how it stands toward execution | The kind vocabulary |

The kind code spells the road, the lane and a two-letter suffix. A suffix names the kind on its
road, and a concept is what several roads may share. The two need not match (Section 2.1).

#### Three structures to declare

The language declares three structures that today sit spread across separate rules and prose. Each
is written once, in the language, and every check reads it from there.

1. **Links with a shape.** Each link declares its target kind, how many targets it takes (exactly
   one, at most one, one or more, or any number) and its inverse, when the far end must know about
   it. "A workflow announces exactly one event" then becomes part of the link's shape, rather than a
   rule of its own. "A member serves its workflow alone" becomes an inverse of exactly one.
2. **Wholes made of several kinds.** An **aggregate** is a governed whole that several kinds make up
   together. The atomic workflow is one: its workflow, ingress, egress and event, its component
   contracts, transforms and side effects, each member serving it alone. A domain release and a
   federation composition are others. Each aggregate declares its members and the count of each.
   Actors, bindings and the shared state workflows stay outside the atomic workflow's membership.
   The open count of component contracts (Section 6.1) becomes one value in that declaration,
   decided once.
3. **Levels.** Each kind declares its level, as above.

With these three declared, the link graph of a whole system becomes a view that anyone can work
out from the language. Construction checks every link and every aggregate against its declared
shape, using one rule for all of them.

### 2.7 Three atoms

A governed state machine needs three things: rules that decide each change, the states that
change, and the inputs and outputs that drive it from one step to the next. The model gives each
its own atom.

| Atom | Holds | Owner | Example |
|---|---|---|---|
| **Domain atom** | One business decision: when a change may proceed, and which changes it requests | Its subdomain | `ACCEPT_USER` |
| **State atom** | One record type: its fields, identity, uniqueness rules and lifecycle | Its subdomain | The user record type |
| **Interaction atom** | One governed connection: a trigger from a source port to a receiving port | Its receiver | `USER_ACCEPTED` starting `CREATE_WALLET` |

The domain atom is the atomic workflow, and this document keeps the name *atomic workflow* for it.
The other names appear where the three atoms are compared.

**The three atoms describe the business, and the platform is the road they run on.** The platform
holds no atoms of its own. It holds rules, and four classes of its own: the language (Section
2.6), the operations every state atom shares, the mechanisms that run the atoms (placement,
scheduling, storage, recovery, delivery, evidence) and inspection, which lets readers see the
governance. In RI-2's census, 282 of the 304 domain artifacts are atoms, ports, members or rules.
The other 22 are actors and runtime bindings, which are trigger sources and bindings rather than
atoms. 87 of the platform's 118 artifacts belong to its own four classes and its bindings.

**The eight state workflows are not atoms.** They are the operations every state atom shares. The
platform owns the operations, and each subdomain owns its record types.

**A state atom may have an outside counterpart.** Some state lives outside the system: a mail
server, or a log the platform appends to. An **outside system** holds such state. The domain reaches
it only through side effects, which are members of atomic workflows, and it holds no record type
there. A subdomain whose state all lives outside has no state atom. In RI-2, the mail client and
the Collatz domain are such subdomains.

#### Ports and connections

Each atomic workflow meets its surroundings through **ports**: its ingress, its egress, its event
contract (Section 6.2), and each service contract it answers. A workflow may answer several
service contracts. The ports are members of the atomic workflow. An interaction atom joins one
source port to one receiving port, and owns neither.

A trigger comes from one of three sources: an actor, an atomic workflow or a state atom. An actor
acts in two ways.

| Source | Trigger | Interaction |
|---|---|---|
| An actor | A command | The actor reaches the workflow's ingress |
| An actor, through the platform | A sign-in | The platform signs a person in through another member's service contract, on that person's behalf |
| An atomic workflow | An event, a service request or a reply | One workflow's outcome reaches another's ingress |
| A state atom | A deadline | A record has waited its declared time in a state, and the scheduler raises the trigger |

A sign-in is an actor's interaction that the platform carries. The actor's declaration names the
service contract it signs in through, so identifying an actor can itself cross domains.

#### What an occurrence carries, and where

One occurrence of a trigger can carry three things at once. Each answers to its own authority, and
each sits in its own place.

| Facet | What follows | Where it sits | Who governs it |
|---|---|---|---|
| Persistence | The occurrence is kept as evidence | The source port: once per occurrence | The evidence obligation (Section 10) |
| Status | The occurrence informs the caller or an observer, and starts nothing | The source port: its egress, or the event as observers read it | The disclosure policy of the data's owner |
| Cascade | The occurrence starts a receiving workflow | The interaction atom: once per receiver | The receiver, through its grant (Section 8.2) |

**The event contract is a port of its source workflow.** The fan-out test shows why. In Wallet,
`ENROLL_USER` announces `USER_ENROLLED`, and three workflows open a bitcoin, an ether and a dollar
wallet on it. Three placements were compared.

| Test | Event as the source's port, one interaction atom per receiver | Event as each interaction atom's source end | One interaction atom with three receivers |
|---|---|---|---|
| One fact has one definition | Yes | No: three copies of one fact | Yes |
| One receiver's grant changes alone | Yes: only that receiver's binding changes | Yes | No: the shared atom changes |
| An event with no receiver still has a home | Yes | No | No |
| Evidence is kept once per occurrence | Yes, at the port | No: three times, or never | Yes |

Only the first placement passes all four tests. The third test is not a corner case: in RI-2, 41 of
44 events have no receiver at all. They exist for evidence and status alone.

**Each atom then has one owner.** The source owns its port and the fact it announces. **The
receiver owns each interaction atom that reaches it:** the route its ingress declares, the route's
guard and its own grant. A crossing between domains needs two consents beyond that: the source
publishes the event, and the federation's manifest permits the connection.

#### The subdomain as a molecule

A subdomain groups atomic workflows and state atoms that commit together, the way a molecule groups
atoms. Each atomic workflow owns transitions of state atoms in its own subdomain (Section 6.3). A
rule that spans two record types, such as a unique email fingerprint for every user, belongs to
neither state atom alone. It belongs to the subdomain, which is also the transaction boundary.

**A transition is a move together with the decision that takes it.** A state atom's lifecycle
declares each transition with its move, from one state to another, and the atomic workflow that
takes it. Several decisions may share one move. An order moves from ordered to cancelled when a
customer cancels it, and also when its hour expires. Those are two transitions with one move, and
each has one owner. So the state atom names its deciders, and each decider names the transitions
it takes: a link and its inverse (Section 2.6).

#### What the three atoms rule out

- **An interaction atom decides nothing.** It may test whether a trigger applies, such as whether a
  record stands in the state an event concerns. It never chooses a change. Every decision sits in
  an atomic workflow, where one owner answers for it. So a long-running process is a chain of
  atomic workflows, joined by interaction atoms and paced by state atom lifecycles. PGC uses no
  process engine that decides from outside the atoms.
- **A state atom computes nothing.** It declares its record type and lifecycle, and the shared
  state workflows act on it. A computed value belongs in an atomic workflow or its component. Its
  one way to start anything is a deadline, which the scheduler raises.
- **No atom spans two subdomains.** A change across subdomains travels as an interaction, and each
  side commits on its own (Section 6.4).

#### What the three atoms open

- **A home for interactions.** The parts of one interaction sit today in several kinds: the
  source's event, the receiver's route and its grant, the federation's subscription and the
  service contract. The interaction atom is the aggregate of Section 2.6 that names them together.
- **A home for evidence.** The persistence facet gives an evidence obligation a place to attach:
  the source port, where each occurrence is kept once (Section 10).
- **A home for rules across record types.** The subdomain needs a place for rules that span its
  state atoms. Today a subdomain declares its purpose and terms, and the domain's constitution
  holds every rule.
- **Composition as a set of crossings.** A federation's manifest lists exactly the interaction
  atoms that cross between members. Federation closure (I-24) then asks whether every crossing has
  its source's publication, the federation's permission and the receiver's grant.

## 3. Four questions about a rule

Four questions help a reviewer place a rule. They are questions, not boxes: one requirement can
answer several. A deadline, for instance, constrains each step and also a whole stretch of history.

| Question | The rule judges | Checked by | Example |
|---|---|---|---|
| Structural | The specification itself | Construction, at admission | Each workflow has exactly one ingress |
| Step | Every step of every run | The runtime, at each step | The runtime refuses a write outside the owning subdomain |
| Obligation | A stretch of history, which may span several runs | The runtime and the evidence | A pending notice ends as sent, failed or uncertain by its deadline |
| Comparison | Two or more histories side by side | Analysis, then structural rules that support it | Evidence never reveals a private input |

**Each requirement has one accountable source and a complete set of checks.** The source is the one
place that states the requirement. Its checks may sit at several stages. The census records every
check, its stage and the assumptions it rests on. A structural rule checked only at run time lets a
broken release through. A comparison rule cannot be checked on a single run. So the platform
supports it with structural rules about what records may hold, and records the assumption that
links the two.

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
than the members declare, the federation states its own rules in its manifest and its policy.

**A federation is closed for a declared purpose when its joined whole meets every obligation
together.** Three things hold. Its pinned interfaces resolve. The interactions it needs are
covered. The members' obligations and the federation's own obligations hold together, and the
required outcomes stay achievable under the stated assumptions about the environment. Every
obligation has an owner and names the evidence or enforcement it rests on.

A rule with a home can still conflict with another. Two members agree on a message format. The
sender requires erasure within 30 days, and the receiver requires keeping the same copy for a year.
Each rule has a home, and no transfer can meet both. Construction reports the conflict before it
admits the interaction. A store-wide choice of each member's latest release proves nothing about
the pinned composition.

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

**A test for any artifact: compare two well-formed alternatives that differ only in it.** When one
alternative does more, the artifact is behavior. When one may do more because fewer refusals apply,
the artifact is policy. Deleting an artifact tells little. Removing an ingress makes the whole
specification invalid, and that says nothing about what the ingress was responsible for. A
building code and a building design relate the same way, as do a type system and a program.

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

**Each step of an atomic workflow resolves to one authorized operation.** Every operation has a
contract and an owning scope. The platform profile declares which call forms it supports and how
each one resolves. For each step, resolution finds the contract, its owner and the authorized way
to invoke it. RI-2 uses three call forms today.

| Form | Resolves to | Example |
|---|---|---|
| State workflow call | The platform operation | `ACCEPT_USER` calls `UPDATE_RECORD` |
| Component contract call | The contract's admitted realization | A send step calls the contract for sending a notice |
| Service request | The other domain's pinned public interface. That domain controls how it realizes the request | A notice workflow asks the contact domain for a delivery address |

**The number of component contracts per workflow is an open decision.** Design 3a gives each atomic
workflow one or more component contracts. RI-2's workflows separate two rules that sound alike:
30 call only state workflows, six make no direct state call, and one makes a service request. "At
least one operation" and "at least one component contract" are different rules, and a workflow
that calls only state workflows meets the first and breaks the second. Design 3a stays the
baseline until the owner chooses. The choice traces direct and delegated calls separately.
Workflow ownership, record ownership and the line between a workflow's own members and its
bindings hold either way.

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
type.** A transition names its record type, its move from one state to another, the change it
permits and the atomic workflow that takes it. Several transitions may share one move, each with
its own owner (Section 2.7). Write $T$ for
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
- **Convergence.** Two events may reach one receiver. Both deliveries may see the guard pass before
  either commits. So the receiver rechecks its guard at commit, or the transaction enforces an
  equal condition. The deduplication key of Section 8.4 stops a repeat of one event. Two different
  events carry two event identities, so the key lets both through. The test delivers two such
  events for one record at the same time, such as an order paid and an order picked, and expects
  at most one committed shipment decision. Section 6.4 governs the outside effect separately.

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

**A verifier can settle a claim when what it sees tells the cases apart.** Take any two allowed
histories within the claim's scope. If the verifier sees the same thing in both, the claim must
have the same answer in both. In symbols, for claim $c$:

$$
O_v(h)=O_v(h') \;\Rightarrow\; c(h)=c(h')
$$

This test asks only whether what the verifier sees separates the cases the claim needs. Whether
the records are authentic, complete and correctly attributed are separate checks. When the test
fails, the declared consequence of missing proof applies. The fix may be a narrower claim, another
authorized verifier or a different record.

**A protected input stays private when changing it leaves what the verifier sees unchanged.** Take
every history with the same public circumstances and the same disclosures the policy explicitly
permits. Vary only the protected input, and let everything downstream of it vary too. The verifier
must see the same thing in all of them. What it sees includes visible outcomes, missing items,
counts and timing, wherever the policy covers them. When the behavior is not deterministic, the
policy says which sets or spreads of observations must match.

**Revealing part of a secret still reveals it.** A verifier who sees the first digit of a private
identifier cannot rebuild the identifier, and the digit still leaks.

**The two tests can pull against each other.** Both depend on one thing: what each verifier sees.
These are comparison rules (Section 3). Structural rules about which fields records and events
carry support them, and settle neither test alone.

**Example: a notice that cannot be sent.** A notice workflow reads the recipient's address and then
sends. In one run it finds no address and ends with `no_address`. In another it sends, and ends
with `notice_sent`. The sending component's check record exists in both runs, so that record
settles neither claim. The verifier must see which path the run took. When the mail server accepts
the message, the records settle "the server accepted it". They leave "the applicant received it"
open, and the claim the platform makes must say only what its records settle.

Proving `no_address` also reveals that no address is on file. When that fact is protected from
this verifier, the platform discloses a coarser permitted outcome, or gives the detailed claim to a
different verifier. A list of allowed fields cannot settle this conflict on its own.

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

**Test removals together, and rebuild what each one removes.** Suppose a specification records
both "this workflow owns this decision" and its exact inverse, "this decision is owned by this
workflow". Each settles the other, so a one-at-a-time test calls both redundant. One of them must
stay, because the owner can change. So each proposed reduction comes with a rebuild: a way to
reconstruct the removed declarations from the ones kept, checked across the whole target class. The
rebuild keeps authority, change ownership, histories and what each verifier sees. After each
removal, the analysis works out again what depends on what. A bounded search can find a
counterexample. When it finds none, the general claim stays open.

Two vocabularies can say the same things in different words, and their sizes can differ. So the
model looks for a smallest vocabulary for a stated class, and expects to find more than one.

**Dimensions are a view of the model, not a layer of it.** A specification with typed links can be
laid out as a table with one column for each kind of link. With fixed sets of workflows and events,
one column can hold the whole activation relation: which event may start which workflow. Another
column can hold the grants. Rules then limit which combinations may appear. That layout keeps the
links. Replacing each column by a count loses them. The right columns depend on what the analysis
must keep.

So the model uses the layers to say what is being studied, and a **named view** to measure
inventory, variation or coverage. Each named view states its scope and what it leaves out. The five
layers, the three lanes and the number of independent concerns answer three different questions.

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

In RI-2 today, the 45 kind codes use 35 distinct two-letter suffixes. Nine suffixes recur: eight
twice and `NP` three times, which gives eleven pairs to compare. A shared suffix is only a lead.
`PBSC` is scheduling and `DBSC` is a service contract. `PBEV` is platform evidence and `DBEV` is a
domain event. So the suffix count gives neither a count of concepts nor a limit on one. The number
of independent concerns is open, and no count from the census enters the standard on its own.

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
| Shape | Does every link reach its declared target kind, in its declared count? Does every aggregate hold exactly its declared members? |
| Narrowing | Does each added rule only rule things out? With the domain's own names set aside, does what remains pass the platform's rules, with every platform declaration the domain refers to unchanged? |
| Policy | Do business permissions narrow within each domain, and do requested operations meet the applicable platform constraints? |
| Coverage | Is each subsystem covered? Within each domain, does every required capability appear, and does every specified capability have exactly one owner? |
| Ownership | Does each record type have one owning subdomain, and each transition one owning atomic workflow in that subdomain? |
| Steps | Does every step resolve, in a call form the profile supports, to an authorized operation with an owner and a contract? |
| Interactions | Do the activation paths and state workflow calls pass the checks of Section 8.3? Does every event activation have both a link and a grant? |
| Binding | Does policy bound every grant? Does every realization meet its contract and the admission and recovery obligations that apply? |
| Evidence | Does every evidence obligation name its claim, records, verifier and the consequence of missing proof? |
| Rules about runs | Does the specification declare how each rule about future runs is enforced, with its assumptions? |
| Federation | Do the pinned interfaces resolve, and do the members' and the federation's obligations hold together? |
| Transaction | Can the binding commit every required change, outcome and event together, and protect the facts each decision depends on? |
| References | Does every reference resolve to the intended declaration and version in the snapshot or its declared dependencies? |

A missing or contradictory answer blocks construction. The checker names the declarations involved,
so the designer can resolve them. Closure establishes what the specification says. Tests at run
time establish how the implementation behaves.

## 13. The machine-readable model

Construction takes the admitted specification as its source. The model holds the following, grouped
by layer.

#### Vocabulary and rules (layers 1 and 2)

1. **Kinds and links:** the kinds a specification may name, and each kind's level, road, lane,
   facet, concept and category; the links each kind may have, each with its target kind, count and
   inverse; and the aggregates, each with its members and their counts.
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

12. **Transaction and recovery rules, as declared:** groups of changes that commit together, read
    dependencies, isolation, request identity and retries. The transactions and delivery attempts
    that actually happen belong to runs and their evidence, and the model keeps them apart from
    these rules.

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
| I-05 | Record and transition ownership | Each record type belongs to one subdomain. Each transition, a move together with the decision that takes it, has exactly one owning atomic workflow in that subdomain. Several transitions may share one move |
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
| I-17 | Inherited constraints | A child keeps its inherited constraints. With its own names set aside, it passes the parent's rules and leaves every parent declaration it refers to unchanged |
| I-18 | Accountable source | Each requirement has one accountable source and a complete set of checks, each with its stage and assumptions recorded |
| I-19 | Resolved steps | Each step resolves to an authorized operation with an owner and a contract. The profile declares the call forms it supports and how each resolves |
| I-20 | Binding correctness | Policy bounds every grant. Every realization meets its contract and the admission and recovery obligations that apply. No binding grants business authority |
| I-21 | Event activation | A receiver starts only on an enabled, admitted path with a matching grant. Concurrent starts keep the declared transition constraints |
| I-22 | Evidence sufficiency | For each required claim, what its verifier may see tells the cases apart, under the stated trust assumptions. Missing proof has a declared consequence |
| I-23 | Evidence privacy | Changing a protected input leaves what each verifier sees unchanged, apart from disclosures the policy explicitly permits |
| I-24 | Federation closure | The pinned composition covers its required interactions, and the members' and the federation's obligations hold together |
| I-25 | Declared shape | Every link declares its target kind, its count and, where the far end must know, its inverse. Every aggregate declares its members and their counts. Every kind declares its level. Construction checks each one against its declaration |
| I-26 | Three atoms | Each atomic workflow and each state atom has one owning subdomain. An interaction atom joins one source port to one receiving port, belongs to its receiver and decides nothing. Persistence and status sit at the source port, once per occurrence. Cascade sits in the interaction atom, once per receiver |

## 16. What the model asks of RI-2

Each item gives the model's rule, where RI-2 stands and the change to study. The model decides the
direction, and the regression decides when RI-2 is ready to follow. A census alone carries no
count of dimensions, no merger of kinds and no change to a workflow's members into the standard.
Each such change needs the tests of Section 11 first.

| # | Model rule | RI-2 today | Change to study |
|---|---|---|---|
| 1 | Each step resolves to an authorized operation, in a call form the profile declares (I-19) | Design 3a asks for at least one component contract and describes two step forms. 30 workflows call only state workflows, six make no direct state call, and one uses a service request (`ask`) | Choose between "at least one operation" and "at least one component contract", tracing direct and delegated calls separately. Design 3a stays the baseline until then |
| 2 | A check contract may use the platform's evaluator when its governing declaration names the evaluator and its meaning (Section 2.5) | Check contracts declare no realization | Declare the evaluator and its meaning, and resolve every check contract to it |
| 3 | An effect declares whether it observes or changes the outside world, and recovery reads that declaration (Section 6.4) | `DBCS.effect` records whether an effect observes or mutates, beside `idempotent` and `determinism` | Check that the retry and recovery rules read `DBCS.effect`. RI-2 needs no new kind |
| 4 | Authority lives in rules, and a reason explains them (Section 12.1) | Each grant encodes its restriction in `actors` and an `authorization` condition, and a free-text `reason` explains it. Some reasons say "only the reply completes it" beside a command grant | Compare each reason with its encoded restriction in review. Then decide which workflows keep a command path |
| 5 | A shared suffix is a lead (Sections 2.1 and 11) | Nine suffixes recur. The kind contracts mark authority and runtime binding as strong candidates for one definition, the constitutions as a candidate, and six suffixes as different concepts | Test the three candidates by translating both ways while keeping ownership and admission rules. Share a definition only where the round trip succeeds, and keep every code |
| 6 | Language kinds sit in layers 1 and 2 (Section 2.1) | `PPKV` and `PPKC` sit beside system kinds in platform policy | Mark the two language kinds. `PPAD`, `PPEC` and `PPPJ` stay system kinds |
| 7 | Each requirement has one accountable source and a complete set of checks (I-18) | The census checks that each requirement has exactly one home | Let the census record several checks for one requirement, each with its stage and assumptions |
| 8 | With its own names set aside, a domain passes its platform's rules and leaves platform declarations unchanged (I-17) | Construction checks that a domain narrows its platform | Add that one-way check. Claim the stronger conservative property only with a separate argument |
| 9 | Every evidence obligation names its claim, records, verifier and missing-proof consequence (Section 10) | Platform evidence records each run's snapshot, workflow, outcome and cause | Write the obligations for one workflow end to end, starting with a notice that can end as `no_address` |
| 10 | A kind with no artifacts marks a gap in the examples (Section 11) | `PBCT` and `DPLT` have no artifacts | Find examples that need them before considering retirement |
