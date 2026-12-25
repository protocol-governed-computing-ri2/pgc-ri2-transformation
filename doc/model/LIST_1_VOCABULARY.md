# List 1 — Canonical Vocabulary

This document names everything a PGC specification can declare: the kinds, the relations between
them and the wholes they form. It is layer 1 of the model, the language of declarations. It
describes what any implementation must be able to say. The appendix maps RI-2's 45 kind codes onto
it.

**The central choice.** A source owns the fact it announces. Each receiver owns its route and its
grant. Each verifier has a defined view of the evidence. An event keeps one definition at its
source, whether it has no receiver, three receivers or a receiver that lost its grant.

## Knowledge map

Two maps show the vocabulary. The first shows what the concepts mean to one another. The second
shows where each kind sits. In both, a node's color gives its category.

| Color | Category |
|---|---|
| Blue | Normative |
| Yellow | Definitional |
| Purple | Contractual |
| Green | Operational |
| Orange | Participatory |
| Teal | Binding |
| Grey | Evidential, at level 0 |

### What the concepts mean to one another

```mermaid
flowchart LR
    subgraph rules["Rules"]
        AU["Authority"]
        CN["Constitution"]
        MF["Manifest"]
        ER["Evidence content rule"]
    end
    subgraph state["State"]
        SD["Subdomain"]
        RT["Record type<br/>(state atom)"]
        OS["Outside system"]
    end
    subgraph decide["Decision"]
        AW["Atomic workflow<br/>(domain atom)"]
        CC["Component contract"]
        TR["Transform"]
        SE["Side effect"]
    end
    subgraph ports["Ports of an atomic workflow"]
        TI["Ingress"]
        TE["Egress"]
        EV["Event"]
        SC["Service contract"]
    end
    subgraph road["The platform: the road"]
        SO["State operation"]
        PD["Pure door"]
        CE["Condition evaluator<br/>(a pure door)"]
        DR["Door to the outside"]
    end
    subgraph bind["Binding"]
        GS["Grant set<br/>(security)"]
        ID["Identification<br/>(security)"]
        RB["Realization binding<br/>(runtime)"]
        EO["Evidence obligation<br/>(evidence)"]
    end
    AC["Actor"]
    IA(("Interaction<br/>atom"))
    subgraph l0["Level 0: what runs produce"]
        XR["Execution record"]
        EC["Event occurrence"]
        RC["Record"]
    end

    AU -- "accountable for" --> CN
    CN -- "conditions scoped to" --> SD
    CN -- "conditions scoped to" --> TI
    RT -- "belongs to" --> SD
    AW -- "belongs to" --> SD
    AW -- "claims transitions of" --> RT
    AW -- "port" --> TI
    AW -- "port" --> TE
    AW -- "port" --> EV
    TI -- "answers" --> SC
    AW -- "a step calls" --> CC
    AW -- "a step calls" --> SO
    AW -- "a step asks, or an outcome requests" --> SC
    TR -- "realizes" --> CC
    SE -- "realizes" --> CC
    CE -- "realizes each check" --> CC
    TR -- "uses" --> PD
    SE -- "uses" --> PD
    SE -- "uses" --> DR
    DR -- "reaches" --> OS
    SO -- "acts on" --> RT
    AC -- "command" --> IA
    EV -- "event" --> IA
    SC -- "service request or reply" --> IA
    RT -- "deadline" --> IA
    IA -- "starts through" --> TI
    GS -- "grants" --> IA
    MF -- "permits when it crosses members" --> IA
    ID -- "identifies" --> AC
    ID -- "signs in through" --> SC
    RB -- "binds" --> TR
    RB -- "binds" --> SE
    RB -- "binds" --> DR
    EO -- "about an outcome of" --> TE
    EO -- "selects fields defined by" --> ER
    XR -. "matched after the run" .-> EO
    AW -. "a run produces" .-> XR
    AW -. "a run announces" .-> EC
    SO -. "writes" .-> RC

    classDef normative fill:#DCE8F7,stroke:#2F5E99,color:#14304F
    classDef definitional fill:#FAF0D4,stroke:#946014,color:#593B09
    classDef contractual fill:#EAE1F5,stroke:#5E3D8F,color:#2E1A4D
    classDef operational fill:#D6EDE2,stroke:#216756,color:#123E34
    classDef participatory fill:#FBE3D2,stroke:#A0522D,color:#5A2A10
    classDef binding fill:#D3EEF0,stroke:#1F6F78,color:#0E3A3F
    classDef evidential fill:#E6E6E6,stroke:#6B6B6B,color:#2B2B2B
    classDef aggregate fill:#FFFFFF,stroke:#333333,color:#111111,stroke-dasharray: 5 3
    class AU,CN,MF,ER normative
    class SD,RT,OS definitional
    class TI,TE,EV,SC,CC contractual
    class AW,TR,SE,SO,PD,CE,DR operational
    class AC participatory
    class GS,ID,RB,EO binding
    class XR,EC,RC evidential
    class IA aggregate
```

**Reading the first map.** Each atomic workflow owns one business decision. It claims transitions of
its subdomain's record types and changes them through the platform's state operations. It meets the
world through its ports. An interaction atom carries a trigger from a source to a receiving ingress.
A grant permits each interaction, and the manifest also permits it when it crosses members. Bindings
say who an actor is, which component does the work and which observations prove a claim. Solid arrows
are declared. Dotted arrows appear only when something runs. The map shows the main relations, and
Section 8 lists every one.

### Where each kind sits

```mermaid
flowchart TB
    subgraph L["The language: level 2, written in the level 3 definition language"]
        direction LR
        pKV["Kind vocabulary"]
        pKD["Kind definition"]
    end
    subgraph P["Platform road"]
        direction LR
        subgraph PP["Policy track"]
            pNP["Profile"]
            pEP["Environment profile"]
            pAU["Authority"]
            pCN["Constitution"]
            pAD["Admissibility table"]
            pEC["Evidence content rule"]
            pDV["Disclosure view"]
            pOS["Outside system"]
        end
        subgraph PB["Behavior track"]
            pSO["State operation"]
            pDR["Door"]
            pPL["Placement"]
            pSH["Scheduling"]
            pST["Storage"]
            pRC["Recovery"]
            pDL["Delivery"]
            pUP["Change and versioning"]
            pBG["Budget"]
            pEF["External effects"]
            pES["Evidence store"]
            pDG["Debug log"]
            pRO["Read operation"]
            pRD["Reader"]
        end
        subgraph PE["Binding track"]
            pBD["Boundary"]
            pID["Identification"]
            pRB["Realization binding"]
            pEO["Evidence obligation"]
        end
    end
    subgraph D["Domain road"]
        direction LR
        subgraph DP["Policy track"]
            dNP["Profile"]
            dAU["Authority"]
            dCN["Constitution"]
            dSD["Subdomain"]
            dRT["Record type"]
            dLT["Link type"]
        end
        subgraph DB["Behavior track"]
            dAW["Atomic workflow"]
            dCC["Component contract"]
            dTR["Transform"]
            dSE["Side effect"]
            dTI["Ingress"]
            dTE["Egress"]
            dEV["Event"]
            dSC["Service contract"]
            dAC["Actor"]
        end
        subgraph DE["Binding track"]
            dGS["Grant set"]
            dID["Identification"]
            dRB["Realization binding"]
            dEO["Evidence obligation"]
        end
    end
    subgraph F["Federation road"]
        direction LR
        subgraph FP["Policy track"]
            fNP["Profile"]
            fMF["Manifest"]
            fCN["Constitution"]
        end
    end
    subgraph Z["Level 0: what runs produce"]
        direction LR
        zRC["Record"]
        zEC["Event occurrence"]
        zXR["Execution record"]
        zDR["Determination record"]
        zRR["Read record"]
        zRL["Role change record"]
        zOR["Operator record"]
    end

    pNP -.- dNP -.- fNP
    pAU -.- dAU
    pCN -.- dCN -.- fCN
    pID -.- dID
    pRB -.- dRB
    pEO -.- dEO

    classDef normative fill:#DCE8F7,stroke:#2F5E99,color:#14304F
    classDef definitional fill:#FAF0D4,stroke:#946014,color:#593B09
    classDef contractual fill:#EAE1F5,stroke:#5E3D8F,color:#2E1A4D
    classDef operational fill:#D6EDE2,stroke:#216756,color:#123E34
    classDef participatory fill:#FBE3D2,stroke:#A0522D,color:#5A2A10
    classDef binding fill:#D3EEF0,stroke:#1F6F78,color:#0E3A3F
    classDef evidential fill:#E6E6E6,stroke:#6B6B6B,color:#2B2B2B
    class pNP,pEP,pAU,pCN,pAD,pEC,pDV,dNP,dAU,dCN,fNP,fMF,fCN normative
    class pOS,pKV,pKD,dSD,dRT,dLT definitional
    class pRO,dCC,dTI,dTE,dEV,dSC contractual
    class pSO,pDR,pPL,pSH,pST,pRC,pDL,pUP,pBG,pEF,pES,pDG,dAW,dTR,dSE operational
    class pRD,dAC participatory
    class pBD,pID,pRB,pEO,dGS,dID,dRB,dEO binding
    class zRC,zEC,zXR,zDR,zRR,zRL,zOR evidential
```

**Reading the second map.** Each road has one owner, and its tracks hold only the categories they
admit. A dotted line joins the kinds of one concept on several roads. The platform's policy track
carries the two language kinds, drawn apart here because they sit at level 2. Runs produce level 0,
and nobody authors it.

## 1. The units of meaning

| Term | Meaning |
|---|---|
| **Concept** | A responsibility, such as "who may start a workflow". It has one name everywhere |
| **Kind** | How one concept is declared on one road |
| **Declaration** | One identified instance of a kind, written under a pinned version of the vocabulary |
| **Relation** | A typed connection from one declaration to another |
| **Aggregate** | A whole that several declarations form, with a count for each member |

Seven principles govern them.

1. **One concept has one definition.** The definition states what stays the same on every road, what
   each road may set, and who is accountable. It keeps every decision each road makes.
2. **Every kind has six coordinates:** level, road, track, facet, concept and category (Section 2).
3. **Every relation is typed.** It names its target kind, its count and its owner (Section 8).
4. **Every aggregate declares its members and their counts.** It gets a declaration of its own only
   when it carries a decision or a lifecycle of its own.
5. **Each track admits only certain categories,** as a railway track admits only certain rolling
   stock.
6. **Decisions live in atomic workflows.** Interactions route triggers. Bindings connect names to
   real things. Neither makes a business decision.
7. **The vocabulary names the choices, and a profile makes them.** A profile says which call forms
   a platform admits, how it schedules, and what it trusts. An implementation may choose
   differently when it meets the same obligations.

## 2. Coordinates

| Coordinate | Question it answers | Values |
|---|---|---|
| **Level** | How far is this kind's instance from a running system? | 3, 2, 1 or 0, as below |
| **Road** | Who owns it? | Platform, domain or federation. Each declaration also names its governed unit and version |
| **Track** | Which role does it play on that road? | Policy, behavior or binding. Level 0 has no track |
| **Facet** | Which part of the binding track? | Security, runtime or evidence. The other tracks have no facets |
| **Concept** | What does it mean? | One name, whatever its code or spelling |
| **Category** | What may it refer to, and what may it do? | One of seven, below |

The coordinates describe a kind. Some depend on others: a track, for example, limits the category.

### The four levels

Each level is written in the terms of the level above it.

| Level | Holds | Example |
|---|---|---|
| **3** | The language for defining kinds | "Every kind lists its fields and relations" |
| **2** | The kinds | "An atomic workflow has one ingress, one egress and one event" |
| **1** | The declarations of one governed unit | `ACCEPT_USER`, one atomic workflow |
| **0** | What runs produce | The record of one run of `ACCEPT_USER` |

A kind's level is the level of its instances. *Atomic workflow* is a level 1 kind, because its
instances, such as `ACCEPT_USER`, sit at level 1. *Execution record* is a level 0 kind.
*Kind definition* is a level 2 kind, because each instance defines a kind.

### Categories

| Category | May refer to | Authority | Execution |
|---|---|---|---|
| **Definitional** | Definitional | None | Does not run |
| **Normative** | Definitional, normative, contractual, participatory | Carries authority | Does not run |
| **Contractual** | Definitional, normative, contractual | None | Runs only as part of something else |
| **Operational** | Definitional, normative, contractual, operational | None | Runs |
| **Participatory** | Definitional, normative | None | Acts through an operational kind |
| **Binding** | Definitional, normative, contractual, operational, participatory | None, except that a grant confers permission to start, within policy | Does not run. Gives meaning to what runs |
| **Evidential** | Definitional, operational, participatory, evidential | None | Produced by execution |

**A rule names what it constrains, and never an implementation.** A normative kind may name an
interface or a participant. No normative kind refers to an operational kind, so changing a
component never changes the scope of a rule.

These rules cover the relations of Section 8. Three things sit outside them:

- **An inverse** is a view worked out from a relation. It adds no dependency.
- **A field's value type** says what kind of record a value refers to. The field language checks it.
- **The envelope** every declaration carries names its accountable authority, its governing profile
  and its provenance, such as the digest of a check record.

### Tracks admit categories

| Track | Admits |
|---|---|
| Policy | Definitional, normative |
| Behavior | Contractual, operational, participatory |
| Binding | Binding |

## 3. Level 3: the definition language

One artifact, the **kind definition for kind definitions**, says how every kind is written. It holds:

- **the field language:** the value types a field may hold, including a reference to a record, to a
  principal or to a member;
- **the seven categories,** with their reference, authority and execution rules;
- **relation shapes** (Section 8) and **aggregate shapes** (Section 7);
- **the trust decision,** one shape for saying what a declaration relies on that nobody has proved: who
  decided, under which authority, what it covers and when to look again;
- **levels:** the level of each kind.

**Construction starts from a trusted language.** It checks in this order:

1. Construction pins the definition language and its version before it reads any vocabulary.
2. It checks the level 3 definition against that pinned language.
3. It checks the level 2 kinds against level 3.
4. It checks the level 1 declarations against level 2.

The rules already pinned judge each incoming definition, so a definition cannot approve itself. The
platform keeps each version's definitions, so a reader can still interpret older records.

## 4. Level 2: the language kinds

Both sit on the platform road, in the policy track, and both are definitional.

| Concept | Holds |
|---|---|
| **Kind vocabulary** | The list of kinds, each with its six coordinates and its definition |
| **Kind definition** | One kind's fields, relations, rules and changes of meaning |

## 5. Level 1: the kinds

### 5.1 Rules and governance (policy track)

| Concept | Roads | Holds |
|---|---|---|
| **Profile** | Platform, domain, federation | What a governed unit is, what it owns and what it claims. A platform profile selects facilities, conditions and call forms, and says how each call form resolves. A domain profile names its subjects and the federations it accepts. A federation profile names its purpose, steward and judging platform |
| **Environment profile** | Platform | What the environment must provide: availability, placement rules, resources, timing, isolation and the failures it must survive. It also names what it takes on trust, such as the clock and whoever runs the machines |
| **Authority** | Platform, domain | Who holds it, which authority constituted it, and its jurisdiction: subjects, decisions and effective scope. A domain authority also names the owner's office. Which person holds the office is state, as with any role. It may **delegate** a decision it holds to another authority. The act is declared and can be revoked, and the delegating authority stays answerable. Only a platform authority may be the root |
| **Constitution** | Platform, domain, federation | The source it restates, pinned, the tracks it governs, its enforcement rows and its conditions, as below |
| **Admissibility table** | Platform | Which sources may fill each role in a decision. Policy fills a rule, and the requester fills a proposal's content. Evidence fills none |
| **Evidence content rule** | Platform | Which fields each kind of evidence record may hold, and the class of each field. The platform never writes a field the rule does not list |
| **Disclosure view** | Platform | What a reader of the governance sees, what the view leaves out on purpose, where it refuses, and how it is worked out |

All seven are normative.

**A constitution gives each requirement one accountable source and one or more checks.** Each check
names the subject it judges, its stage, its assumptions, its evidence and its response to a failure.
Each check answers one of four questions.

| Question | Judges | Example |
|---|---|---|
| **Structural** | The specification | Each atomic workflow has one ingress |
| **Step** | Each step of each run | Only the owner of a transition stages it |
| **Obligation** | A stretch of history | A pending notice ends as sent, failed or uncertain by its deadline |
| **Comparison** | Two or more histories | Evidence never reveals a private input |

One requirement may need several checks. Take "at most one live order for a unit", a condition
scoped to one subdomain. The order's record type names the states in which an order holds its unit.
Construction checks that every live state is among them. Execution keeps the rule true while runs
commit at once, and it frees the unit when the order leaves those states.

**A domain's constitution lists its business capabilities:** those it requires, and those it permits
without requiring. Each is a name, and one atomic workflow serves it. Construction compares the list
with the workflows.

**A constitution also holds separations.** A role separation names roles one principal may never hold
together. A record separation keeps a principal from acting on a record about themselves, or from
taking two named steps on one record. The role says who may act. The assignment, the separation and
the proof of identity are three separate facts.

**A constitution also holds disclosures.** Each one names a protected class of data or an outcome, who
may learn it, and why. For each class, the constitution also says which side channels, such as counts
and timing, the domain closes, makes coarser or accepts.

**A constitution also says who may act for another person.** It names the link type whose record gives
that standing, such as a guardianship. When another domain owns the guardianships, it names the
local copy.

### 5.2 State (policy track)

| Concept | Roads | Holds |
|---|---|---|
| **Subdomain** | Domain | Its purpose and terms. It bounds a local transaction: each run commits inside one subdomain. It may hold no record types |
| **Record type**, a state atom | Domain | Fields, identity, uniqueness, owner field and lifecycle. Each uniqueness rule names the states in which a record holds its value. The type says which fields name a principal. It gives each protected field one or more classes of data, and it may protect the fact that a record exists. A local copy of another domain's facts also names the owning domain and how far behind the copy may be |
| **Link type**, a state atom | Domain | A connection between two record types that has its own identity, lifecycle and governed changes. It names its two ends, its cardinality and what happens when either end goes |
| **Outside system** | Platform | A system outside the platform that holds state: a mail server, or a log on the local machine. It says whether domains may observe it, change it, or both, and what its answers are trusted for |

All four are definitional.

**A move and a transition differ.** A **move** is a change of state, such as ordered to cancelled. A
**transition** is a move together with the atomic workflow that decides it. A customer's
cancellation and a scheduler's expiry can both cancel an order. They share one move and make two
transitions, each with its own owner. Construction refuses two workflows that claim the same
decision.

**A connection becomes a link type when it has a life of its own.** A patient's enrollment in a
provider network can end while the patient and the network both stay active, so it is a link type. A
connection with no life of its own stays a field of its owning record type.

### 5.3 Domain behavior (behavior track)

| Concept | Category | Holds |
|---|---|---|
| **Atomic workflow**, the domain atom | Operational | One business decision: its intent (operation, inputs, key, what it changes and reads), its steps and its outcomes. It may only read, or make several changes in one transaction |
| **Component contract** | Contractual | One step's inputs, blocks and outcomes, and its form: a check, a transform or a side effect |
| **Transform** | Operational | A pure computation that realizes a component contract. It may use only pure doors |
| **Side effect** | Operational | An action outside the run that realizes a component contract. It names its target, whether it observes or changes, whether a repeat is safe and what it captures |
| **Ingress**, a port | Contractual | Each start path of the workflow: its trigger, how inputs are filled, and its guard |
| **Egress**, a port | Contractual | What each outcome returns to the caller |
| **Event**, a port | Contractual | The fact a committed run announces, what it carries, and whether other members may take it |
| **Service contract**, a port | Contractual | A request one member may make of another, its delivery class and its replies. The member that publishes it owns its meaning. In each member that answers it, one atomic workflow does |
| **Actor** | Participatory | Who may call: a person, a role or a member. A person or a role calls by command, and a member by service request |

**Steps run forward only.** Each outcome of a step leads to a later step or ends the workflow, so a
checker can list every path.

**Each step resolves to exactly one operation,** in a call form the profile admits: a state
operation, a component contract or a service request. Construction refuses a release that uses a
call form its profile leaves out.

**Every transform and every side effect realizes one component contract.** A workflow that calls only
state operations has no transform or side effect, so it needs no component contract.

**A step's service request and an outcome's service request differ.** A step asks and waits for the
reply inside the run. An outcome sends its request after the run commits.

**Several members may answer one contract.** The request then names the member it asks, from a field
that holds a member's name. An insurer can then ask whichever provider a patient chose. The manifest
lists every member that may answer, and a new provider leaves the insurer's release as it was.

### 5.4 Platform behavior: the road (behavior track)

| Concept | Category | Holds |
|---|---|---|
| **State operation** | Operational | One of the eight operations every state atom shares: create, read, update or delete, on a record during a run or on a record type during a release, with the checks it enforces |
| **Door** | Operational | An operation the platform offers to components. A door is pure, such as a keyed hash, or it observes or changes an outside system. The condition evaluator is a pure door |
| **Placement** | Operational | The node roles, where the platform accepts snapshots, which worker runs each execution, and what keeps executions apart |
| **Scheduling** | Operational | How the platform schedules executions, and whether a run's independent steps run at once |
| **Storage** | Operational | The store classes, the platform's own stores, how many writers a store may have, how a run commits, and the unit in which writes are ordered |
| **Recovery** | Operational | Which attempts the platform records durably, and what happens to an open one on restart |
| **Delivery** | Operational | How the platform delivers events and queued requests: partitions, the limit on attempts, and who releases a parked delivery |
| **Change and versioning** | Operational | How the platform moves to a new snapshot, and what a change of a record type does to stored records |
| **Budget** | Operational | How the platform enforces limits: deterministic budgets with a routable exhausted outcome |
| **External effects** | Operational | How the platform makes a change to an outside system safe: an effect note before the change, a receipt after it, and reconciliation |
| **Evidence store** | Operational | Where evidence lives, what protects it, and the envelope added to every event |
| **Debug log** | Operational | Whether and how the platform keeps a diagnostic log, and who may read it |
| **Read operation** | Contractual | A declared question about the governance: what it reads and the shape of its answer |
| **Reader** | Participatory | Who may read the governance |

**A limit on attempts does not make a repeat safe.** Delivery sets the limit. The side effect says
whether a repeat is safe. When a change may already have happened, the platform reconciles it,
retries under a deduplication key, or ends with a declared uncertain outcome.

**Three tracks share a resource limit.** Policy states the limit, behavior enforces it, and binding
records the measured cost.

### 5.5 Binding (binding track)

| Concept | Facet | Roads | Holds |
|---|---|---|---|
| **Grant set** | Security | Domain | For one atomic workflow, one grant per start path: who may start it through that path, which facts about them must be proved, under which conditions, with a reason kept for audit. A grant that asks for a record's owner says whether it accepts the owner's representative |
| **Identification** | Security | Platform, domain | How the platform establishes who a caller or reader is: a declared name, a verified credential, or a sign-in through another member's service contract. It states which facts the method proves, such as control of an address or one principal per person. It also says how long one identification lasts and what it takes on trust |
| **Boundary** | Security | Platform | The protocols that reach the platform, and who can reach it |
| **Realization binding** | Runtime | Platform, domain | The component that realizes a capability, by digest, its place, its measured cost and its basis of fitness |
| **Evidence obligation** | Evidence | Platform, domain | A claim, and the observations that let a verifier check it (Section 9) |

**Only a grant confers permission to start.** Identification says who asks. The boundary says what
can reach the platform. A caller who is known and can reach the platform still needs a grant. A
reader still needs a permitted read and its disclosure view.

**One identification applies in each context.** An actor may have several across contexts. A domain
chooses only a method its platform's boundary supports.

**Each realization binding states its basis of fitness.** The basis is a passing component check, or
a pinned trust decision that names its authority and scope. The place a component runs is no basis.

**Each required call has one effective realization.** In the simplest profile, one binding names it.
A profile may permit alternatives. Each one must then meet the contract, the selection rule must give
one result or a declared failure, and the execution record names the one that ran. A replacement
must also keep the contract's recovery behavior.

### 5.6 Federation (policy track)

| Concept | Category | Holds |
|---|---|---|
| **Manifest** | Normative | The pinned release of each member, and every crossing it permits. Each crossing names the source member, the receiving member, the public contract, the direction and the replies it allows. For a member that leaves, the manifest records its stage, its date and an answer for each authority, record, duty, proof and identifier it held |

A federation also has a profile and a constitution. **A federation that creates a duty across its
members states it in its constitution.** Forgetting a person in every member is such a duty. The rule
names:

- what it concerns: a class of data, a kind of record or an operation;
- the action it asks for and, when someone learns something, who that is;
- the condition that starts it, the members it binds and the outcome each owes;
- its time limit and its exceptions, such as a legal hold;
- how the members' evidence is joined, and who verifies it;
- who answers for recovery.

Each member accepts its part. A queued request to forget proves nothing yet: each bound member
reports that its part is settled, or the duty stays open. Construction refuses a composition whose
duties conflict.

**A member has power over another only through a duty the other accepted.** A regulator suspends a
license in its own domain. The provider stops because it accepted that duty when it joined.

**A federation has no binding track.** Its rule refers to the members' public contracts and
disclosure views, and each member binds its own proof to them. When a federation needs a verifier of
its own, a governed unit takes that role.

## 6. Level 0: what runs produce

These kinds are evidential. Runs produce them, and nobody authors them. Each instance names the
operation that produced it and the version of the declaration it ran under.

| Concept | What it is | Produced by |
|---|---|---|
| **Record** | One stored instance of a state atom. It is business state, and it can change later | A state operation |
| **Event occurrence** | One announcement of an event, with its envelope | A committed run |
| **Execution record** | What one run did: its trigger, path, authority, components, outcome and resulting state | A run, a refused start included |
| **Determination record** | What a checker decided about one proposal, release or component | Construction, acceptance or a component check |
| **Read record** | One answer to a read operation, and who asked | The inspector |
| **Role change record** | One assignment or revocation of a role | The platform |
| **Operator record** | One act of the operator: a stop, the end of a stop, or the release or closing of a parked delivery | The platform |

A record takes its fields from its record type. An event occurrence takes its fields from its event and
the envelope. The evidence content rule lists the fields of the other five kinds.

An execution record names its trigger as one of the five of Section 7. A queued service request stays
a service request, whatever carries it. The platform keeps role changes, so a reader can evaluate a
past decision.

## 7. Aggregates

| Aggregate | Members, with counts | Outside its membership |
|---|---|---|
| **Atomic workflow** | Workflow: one. Ingress, egress, event: one each. Steps: one or more. Service contracts it answers: any. Component contracts: any. Transforms and side effects: any, each realizing one of its contracts | Its grant set, its realization bindings, and the actors that call it |
| **Interaction atom** | Start path in the receiver's ingress: one. Grant in the receiver's grant set: one. Source: one, as below. Crossing in the manifest: one when the source belongs to another member, none otherwise | The source's port and the manifest. The receiver owns the atom |
| **Subdomain** | Subdomain: one. Record types and link types: any. Atomic workflows: one or more. Conditions scoped to it: any | |
| **Domain release** | Profile, constitution, authority: one each. Subdomains: one or more. Actors: one or more. One grant set per workflow. Realization bindings, identifications and evidence obligations as its workflows require | |
| **Platform release** | Profile, environment profile: one each. Authorities: one or more, one of them the root. Constitutions, the language kinds, the eight state operations, its doors, its mechanisms and its bindings | |
| **Federation composition** | Profile, manifest: one each. Constitution: at most one, and exactly one when the federation creates a duty. Members: two or more | |

### The interaction atom

An interaction atom is identified by its receiving workflow and the start path's own name. The grant
matches the path by that name, by its source and by its conditions. Two grants with the same trigger
type stay distinct.

| Trigger | Source | Kept separate |
|---|---|---|
| **Command** | The operation the ingress offers. One grant may admit several people and roles | The admitted actors and their conditions |
| **Event** | A published event | The receiver's guard, grant and input mapping |
| **Service request** | A calling member and its call, or a sign-in the platform makes on a person's behalf, with the contract it uses | The person, the caller in between, and the provider's grant |
| **Reply** | A service contract, its reply outcome and the request it answers | The match with the pending request |
| **Deadline** | A record type, a lifecycle state and a timer rule | The scheduler's identity and its standing authority |

**Three questions stay apart.** The guard asks whether the trigger applies. The grant asks whether
the start is allowed. The workflow decides the business outcome. The platform records a different
reason for a trigger that does not apply and for a start it refuses.

**Each occurrence that crosses members matches exactly one permission in the manifest.** One
permission may allow several replies. It never creates a grant at the receiver.

## 8. Relations

A **relation** says what one declaration means to another. Each row below states five things: the
declaration that holds the reference, its role, its target, how many targets it takes, and how many
sources reach one target.

**The declaration in the first column holds the reference and owns it.** Construction works out the
inverse, and nobody writes it down. It checks an inverse inside one member against that member's
release, and an inverse across members against the pinned composition. So a provider never lists its
future callers, and a new caller never changes a provider's sealed release. A new provider of a shared
contract leaves every caller's release as it was.

A relation marked *crosses* may name a declaration in another member, and resolves through the
manifest. A target may be part of a declaration, such as a path or an outcome, by its name within
that declaration.

### Rules and governance

| From | Relation | To | Count | Inverse |
|---|---|---|---|---|
| Kind vocabulary | defines each kind by | Kind definition | Exactly one per kind and version | One or more: a shared concept serves several kinds |
| Platform profile | relies on | Environment profile, kind vocabulary, evidence content rule, admissibility table | Exactly one each | One or more |
| Domain profile | runs on | Platform profile | Exactly one | Any |
| Domain profile | accepts | Federation profile, at a pinned version | Any | Any |
| Federation profile | is judged by | Platform profile | Exactly one | Any |
| Authority | constituted by | Authority | Exactly one, or none for the root | Any |
| Constitution | a condition is scoped to | Kind vocabulary for every kind it lists, kind definition, subdomain, component contract, service contract, ingress | One or more per condition | Any |
| Constitution | a role separation names | Actor | Two or more per separation | Any |
| Constitution | a record separation reads | Record type, link type, by the field that names a principal | Exactly one per separation | Any |
| Constitution | acting for another rests on | Link type, or a record type that copies one | Exactly one per permission | Any |
| Constitution | a disclosure releases | Record type, component contract, service contract, egress, by a field, an outcome or a record's existence | One or more per disclosure | Any |
| Constitution | a disclosure admits | Actor, reader, outside system | One or more per disclosure | Any |
| Evidence content rule | classifies fields of | Kind definition, at level 0, except record and event occurrence | One or more | Exactly one |
| Manifest | composes under | Federation profile | Exactly one | One or more: each version of the manifest |
| Manifest | a member | Domain profile, at a pinned release | Two or more | Any |
| Manifest | a crossing permits, *crosses* | Service contract, event | Exactly one per crossing | Any |

### State

| From | Relation | To | Count | Inverse |
|---|---|---|---|---|
| Record type | belongs to | Subdomain | Exactly one | Any |
| Link type | belongs to | Subdomain | Exactly one | Any |
| Link type | each of its two ends | Record type | Exactly one per end | Any |

### Behavior

| From | Relation | To | Count | Inverse |
|---|---|---|---|---|
| Atomic workflow | belongs to | Subdomain | Exactly one | One or more |
| Atomic workflow | ingress, egress, event | Ingress, egress, event | Exactly one each | Exactly one each |
| Atomic workflow | claims a transition of | Record type, link type | Any | Exactly one per transition |
| Atomic workflow | erases a field of | Record type | Any | Any |
| Atomic workflow | reads | Record type, link type | Any | Any |
| Atomic workflow | a step calls | State operation | At most one per step | Any |
| Atomic workflow | a step calls | Component contract | At most one per step | Exactly one workflow, from one or more steps |
| Atomic workflow | a step asks, *crosses* | Service contract | At most one per step | Any |
| Atomic workflow | an outcome requests, *crosses* | Service contract | Exactly one per request. An outcome may make several | Any |
| Ingress | answers, *crosses* | Service contract | Any | Exactly one in each member that answers it |
| Ingress | a path takes, *crosses* | Event | At most one per path | Any |
| Ingress | a path takes a reply from, *crosses* | Service contract | At most one per path | Any |
| Ingress | a path waits on a state of | Record type, link type | At most one per path | Any |
| Service contract | is governed by a rule of | Constitution | Exactly one | Any |
| Transform, side effect | realizes | Component contract | Exactly one | Exactly one, for a contract of that form |
| Condition evaluator (a door) | realizes every contract of the form check | Kind definition, of the component contract | Exactly one | At most one |
| Transform | uses | Door, pure | Any | Any |
| Side effect | uses | Door | Any | Any |
| Side effect | targets | Outside system | Exactly one per access | Any |
| Door | reaches | Outside system | Any. None for a pure door | Any |
| Door | touches | Storage | At most one | Any |
| Read operation | answers through | Disclosure view | One or more | Any |

Each step uses exactly one of its three call forms. The evaluator names a form and no contract, because
the platform seals before any domain exists. Construction works out which contracts have that form.
Construction also works out which members a domain depends on, from its calls, its event paths and its
sign-ins.

### Binding

| From | Relation | To | Count | Inverse |
|---|---|---|---|---|
| Grant set | grants starts of | Atomic workflow | Exactly one | Exactly one |
| Grant set | a grant matches | A path of that workflow's ingress | Exactly one per grant | Exactly one |
| Grant set | a grant admits | Actor: a person or a role for a command, a member for a service request | One or more for a command or a service request, none otherwise | Any |
| Grant set | a grant's owner check reads | Record type, by its owner field | At most one per grant | Any |
| Grant set | a grant's condition is | A condition of a constitution | Any | Any |
| Identification | identifies | Actor, reader | Exactly one | One per applicable context |
| Identification | signs in through, *crosses* | Service contract | At most one | Any |
| Realization binding | binds | Transform, side effect, door | Exactly one | One effective binding per context |
| Evidence obligation | concerns | One typed subject (Section 9) | Exactly one | Any |
| Evidence obligation | observes fields defined by | Evidence content rule | One or more per alternative | Any |
| Evidence obligation | is verified by | Actor, reader | One or more | Any |
| Evidence obligation | is seen through | Disclosure view, egress, service contract | One or more per verifier | Any |

## 9. Evidence obligations

An evidence obligation ties a required claim to the observations a verifier may use. The authority
that requires the claim owns its meaning. The obligation says how to check it.

| Field | Holds |
|---|---|
| **Subject** | One of: a port's outcome, a refused start, a determination, a governed read, a role change, an act of the operator, or a condition that spans several runs. It also states when the obligation applies, and to which versions |
| **Claim** | One statement about the subject, and the rule that requires it |
| **Alternatives** | For each verifier, which observations it needs together, and which sets each suffice alone |
| **Observations** | Typed selectors: the produced record's schema, the fields, the identity that joins them, their source, their strength and the view that discloses them. An observation is worked out again, observed or vouched for |
| **Availability** | Where the evidence must be, by when and for how long, within the retention and access rules |
| **Missing proof** | Who answers, and what follows when evidence is absent, late, conflicting or out of reach |
| **Basis** | Why these observations settle the claim: a complete list of paths, a proof or a review |

**Construction checks the selectors. A verifier checks the records.** An obligation names the schema
of a record, so construction can admit it before any run. The runtime or a later verifier matches the
real records.

**Missing proof leaves a claim unknown, and the committed outcome stands.** When the doubt arises
during the run, the run ends in a declared uncertain outcome.

**An example.** A notice workflow asks for a person's address, then sends mail through a mail server.

| Claim | What settles it | What it leaves open |
|---|---|---|
| The mail server accepted this notice | The caller sees the matching reply. An operator sees the recorded acknowledgement | Whether the person received it |
| The address lookup failed for a given reason | An operator sees the recorded outcome of the lookup step | The caller's coarser reply shows only that no address came back |
| This request caused this run | The request's identity and the chain of causes | |

**Each obligation also passes a privacy test.** Take every history with the same public circumstances
and the same permitted disclosures, and vary only the protected input. The verifier must see the same
thing in all of them, omissions and linkable values included. When proving a claim would reveal a
protected fact, the designer changes the verifier, narrows the claim or resolves the conflict before
admission.

## 10. Cases the vocabulary must decide

A vocabulary is ready when construction, execution or a verifier can decide each case from the
declarations alone.

| Case | Expected result |
|---|---|
| Someone swaps two reply grants with the same trigger type and different outcomes | Construction refuses the mismatched paths, though every count still balances |
| One of an event's three receivers loses its grant and keeps its path | Construction refuses the release. With the path removed too, the event and the other two receivers stay as they were |
| Two workflows take the same move under different decisions | Construction admits both. It refuses two workflows that claim the same decision |
| A new component repeats an outside change after a timeout, and the old one did not | Construction refuses the replacement, unless recovery still gives the promised effect |
| A verifier asks for proof of a refused start, which announced no event | The refusal's execution record settles it through the verifier's view |
| An insurer asks whichever provider the patient chose | The request names the member. A provider joins through the manifest, and the insurer's release stays as it was |
| One domain sends another a command | Construction refuses the grant. A member calls by service request, and the manifest judges that crossing |
| A provider leaves the federation while a patient's records must stay available | The closing manifest version answers for each authority, record, open duty, proof and identifier. Construction refuses it while one has no answer |

## Appendix. RI-2's kind codes on the canonical vocabulary

RI-2 names two things differently today. Its **lane** is a track, and its typed **link** is a
relation.

A code in the third column is proposed. RI-2 uses the first column until its kind vocabulary
changes. A dash keeps the code. "Same" means the concept keeps its content.

| RI-2 code | Canonical concept | Proposed code | Change |
|---|---|---|---|
| `PPNP` | Profile, platform road | — | States the call forms it admits |
| `PPEP` | Environment profile | — | Drops its list of the profiles it serves |
| `PPKV` | Kind vocabulary | — | The categories move into the kind definition for kind definitions |
| `PPKC` | Kind definition | `PPKD` | Gains relation shapes, aggregate shapes and levels. One artifact is level 3 |
| `PPEC` | Evidence content rule | — | Renamed. Normative. Supplies the schemas evidence obligations select from |
| `PPAD` | Admissibility table | — | Same. It names sources, and no kinds |
| `PPPJ` | Disclosure view | `PPDV` | Renamed. Normative |
| `PPAU` | Authority, platform road | — | Shares one definition with `DPAU`. States each decision it delegates |
| `PPCN` | Constitution, platform road | — | Shares one definition with `DPCN`. Rows record every check |
| `PBPL` | Placement | — | Same |
| `PBSC` | Scheduling | `PBSH` | The write order moves to storage. The suffix `SC` then names only the service contract |
| `PBST` | Storage | — | Gains the write order |
| `PBRC` | Recovery | — | Same |
| `PBCT` | Door, pure | None | Merged into door |
| `PBCS` | Door | — | Renamed. Includes the condition evaluator |
| `PBSW` | State operation | — | Renamed |
| `PBEF` | External effects | — | Its list of outside systems moves to outside system |
| `PBDL` | Debug log | — | Same |
| `PEIB` | Boundary, and identification on the platform road | — | Splits. Protocols and reach stay in boundary |
| `PBRO` | Read operation | — | Same |
| `PBAC` | Reader | — | How a reader is identified moves to identification |
| `PBEV` | Evidence store | `PBED` | The suffix `EV` then names only the domain event |
| `PBBG` | Budget | — | Operational |
| `PBLS` | Delivery | `PBDY` | Gains the limit on attempts for queued requests. `PBDL` already names the debug log |
| `PBUP` | Change and versioning | `PBCV` | Same |
| `PERB` | Realization binding, platform road | — | Shares one definition with `DERB`. States its basis of fitness |
| `DBAC` | Actor | — | How an actor is identified moves to identification. Role separations move to the constitution. A member no longer calls by command |
| `DBWF` | Atomic workflow | — | Claims its transitions and erasures. Its relations are typed |
| `DBCC` | Component contract | — | States its form. Exactly one realization, counting the evaluator |
| `DBCT` | Transform | — | Same |
| `DBCS` | Side effect | — | Its outside system is a typed relation |
| `DBEV` | Event | — | Contractual |
| `DBSC` | Service contract | — | Every relation to it is typed, including those that cross members. Several members may answer one |
| `DBTI` | Ingress | — | Its paths have names, and take five triggers |
| `DBTE` | Egress | — | Same |
| `DPNP` | Profile, domain road | — | Drops `depends_on`, which construction works out |
| `DPCN` | Constitution, domain road | — | May hold conditions scoped to a subdomain, obligation conditions, separations and disclosures. Lists the capabilities it requires, and says who may act for another person |
| `DPAU` | Authority, domain road | — | Shares one definition with `PPAU` |
| `DPSD` | Subdomain | — | Same |
| `DPOT` | Record type | `DPRT` | The workflow holds each transition and erasure. The type's list of deciders is worked out. Uniqueness names its states, and a field may name a principal |
| `DPLT` | Link type | — | A state atom. No artifact uses it yet |
| `DERB` | Realization binding, domain road | — | Shares one definition with `PERB`. States its basis of fitness |
| `DESB` | Grant set | `DEGS` | Binding category. Each grant is typed to its start path and its actors, and names the facts it needs |
| `FPNP` | Profile, federation road | — | Same |
| `FPMF` | Manifest | — | Its crossings are typed relations, each with its direction and allowed replies. It records a member's exit |

**New kinds with no RI-2 code yet:** outside system, identification on both roads, evidence
obligation on both roads, the federation's constitution, and the seven level 0 kinds. The interaction
atom is an aggregate, so it needs no kind.

**The count.** Level 1 has 40 concepts. Six of them serve more than one road: profile and
constitution on three, and authority, identification, realization binding and evidence obligation on
two. That adds eight placements and makes 48 kinds: 26 platform, 19 domain and three federation. The
two language kinds and the seven level 0 kinds come on top. RI-2 has 43 kinds at level 1. Merging the
pure door removes one, and the new kinds add six. These counts describe how this vocabulary is
organized. They do not show that it is the smallest one.
