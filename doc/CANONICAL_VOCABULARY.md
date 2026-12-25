# Canonical vocabulary

This is a draft of layer 1 of the PGC model: the vocabulary that names everything a specification
can declare. It follows from design 1a and from the wave 0 analyses (`ATOM_CENSUS.md`,
`LINK_SHAPES.md`, `LEVELS_AND_CATEGORIES.md`, `CONCEPTS_ACROSS_SCOPES.md`, `MISSING_HOMES.md`). It
describes what any implementation must be able to say, and it is written without reference to any
implementation's codes. The appendix maps RI-2's 45 kind codes onto it.

## Knowledge map

Two maps show the vocabulary on one page. The first shows what the concepts mean to one another.
The second shows where each kind sits. In both, a node's color gives its category.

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
    end
    subgraph state["State"]
        SD["Subdomain"]
        RT["Record type<br/>(state atom)"]
        OS["Outside system"]
    end
    subgraph decide["Decision"]
        AW["Atomic workflow<br/>(domain atom)"]
        CC["Component contract"]
        TS["Transform or<br/>side effect"]
    end
    subgraph ports["Ports of an atomic workflow"]
        TI["Ingress"]
        TE["Egress"]
        EV["Event"]
        SC["Service contract"]
    end
    subgraph road["The platform: the road"]
        SO["State operation"]
        DR["Door"]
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

    AU -- "governs" --> CN
    CN -- "judges" --> AW
    CN -- "may be scoped to" --> SD
    SD -- "groups" --> RT
    SD -- "groups" --> AW
    AW -- "takes transitions of" --> RT
    AW -- "port" --> TI
    AW -- "port" --> TE
    AW -- "port" --> EV
    AW -- "port" --> SC
    AW -- "a step calls" --> CC
    AW -- "a step calls" --> SO
    TS -- "realizes" --> CC
    TS -- "uses" --> DR
    DR -- "reaches" --> OS
    SO -- "acts on" --> RT
    AC -- "command" --> IA
    EV -- "event" --> IA
    SC -- "request or reply" --> IA
    RT -- "deadline" --> IA
    IA -- "starts through" --> TI
    GS -- "grants" --> IA
    MF -- "permits when it crosses members" --> IA
    ID -- "identifies" --> AC
    RB -- "binds" --> TS
    RB -- "binds" --> DR
    EO -- "at an outcome of" --> TE
    EO -- "settled by" --> XR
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
    class AU,CN,MF normative
    class SD,RT,OS definitional
    class TI,TE,EV,SC,CC contractual
    class AW,TS,SO,DR operational
    class AC participatory
    class GS,ID,RB,EO binding
    class XR,EC,RC evidential
    class IA aggregate
```

**Reading the first map.** A subdomain groups record types and atomic workflows. Each atomic
workflow decides one change and takes transitions of its subdomain's record types, through the
platform's state operations. It meets the world through four ports. An interaction atom carries a
trigger from a source to a receiving ingress: a command from an actor, an event, a service request
or reply, or a deadline from a record type. A grant permits each interaction, and the manifest
permits it when it crosses members. Bindings give the names their meaning: who an actor is, which
component does the work, and which records prove a claim. Runs produce the level 0 records.

### Where each kind sits

```mermaid
flowchart TB
    subgraph P["Platform road"]
        direction LR
        subgraph PP["Policy lane"]
            pNP["Profile"]
            pEP["Environment profile"]
            pAU["Authority"]
            pCN["Constitution"]
            pAD["Admissibility table"]
            pEC["Evidence content rule"]
            pDV["Disclosure view"]
            pOS["Outside system"]
            pKV["Kind vocabulary"]
            pKD["Kind definition"]
        end
        subgraph PB["Behavior lane"]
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
        subgraph PE["Binding lane"]
            pBD["Boundary"]
            pID["Identification"]
            pRB["Realization binding"]
            pEO["Evidence obligation"]
        end
    end
    subgraph D["Domain road"]
        direction LR
        subgraph DP["Policy lane"]
            dNP["Profile"]
            dAU["Authority"]
            dCN["Constitution"]
            dSD["Subdomain"]
            dRT["Record type"]
            dLT["Link type"]
        end
        subgraph DB["Behavior lane"]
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
        subgraph DE["Binding lane"]
            dGS["Grant set"]
            dID["Identification"]
            dRB["Realization binding"]
            dEO["Evidence obligation"]
        end
    end
    subgraph F["Federation road"]
        direction LR
        subgraph FP["Policy lane"]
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
    class zRC,zEC,zXR,zDR,zRR,zRL evidential
```

**Reading the second map.** Each road has one owner, and its lanes hold only the categories they
admit: blue and yellow in policy, purple, green and orange in behavior, teal in binding. A dotted
line joins the kinds of one concept on several roads: each such concept has one definition, with
its road as a setting. The federation road has a policy lane alone. Level 0 sits apart, because
runs produce it and nobody authors it.

## 1. Principles

1. **One concept, one name.** A concept that appears on several roads has one definition. Its road
   is a setting of that definition.
2. **Every kind has six coordinates:** level, road, lane, facet, concept and category (Section 2).
3. **Every link is typed.** A link names its target kind, its count and its inverse. A link that
   crosses into another member names that member, and resolves through the federation's manifest.
   No link is a bare word or free text.
4. **Every aggregate is declared,** with its members and their counts. Construction checks every
   link and every aggregate against its declared shape, with one rule for all of them.
5. **Each lane admits only certain categories,** the way a railway line admits only certain
   rolling stock.
6. **Decisions live in atoms.** Interactions route, and they decide nothing. Bindings give names
   their meaning, and they grant no business authority.

## 2. Coordinates

| Coordinate | Values |
|---|---|
| **Level** | 3: how kinds are defined. 2: kinds. 1: artifacts. 0: what runs produce |
| **Road** | Platform, domain or federation. Each road has one owner |
| **Lane** | Policy, behavior or binding |
| **Facet** | Within the binding lane: security, runtime and evidence |
| **Concept** | What the kind is, shared across roads where one definition serves |
| **Category** | One of seven, below |

### Categories

| Category | May refer to | Authority | Execution |
|---|---|---|---|
| **Definitional** | Definitional | None | Does not run |
| **Normative** | Definitional, normative, contractual | Carries authority | Does not run |
| **Contractual** | Definitional, normative, contractual | None | Runs only as part of something else |
| **Operational** | Definitional, normative, contractual, operational | None | Runs |
| **Participatory** | Definitional, normative | None | Acts through an operational kind |
| **Binding** | Definitional, normative, contractual, operational, participatory | Start authority within policy, and never business authority | Does not run. Gives meaning to what runs |
| **Evidential** | Definitional, operational, participatory, evidential | None | Produced by execution |

**No normative kind refers to an operational kind,** so a rule never names an implementation.

### Lanes admit categories

| Lane | Admits |
|---|---|
| Policy | Definitional, normative |
| Behavior | Contractual, operational, participatory |
| Binding | Binding |
| Level 0 | Evidential |

## 3. Level 3: the definition language

One artifact, the **kind definition for kind definitions**, defines how every kind is written. It
holds:

- **The field language:** the value types a field may hold, including a value whose type is a
  record type.
- **The seven categories,** with their reference, authority and execution rules.
- **Link shapes:** for each link, its target kind, its count (exactly one, at most one, one or
  more, any number) and its inverse.
- **Aggregate shapes:** for each aggregate, its members and their counts.
- **Levels:** each kind's level.

A value's type is a different relation from a link. A link joins two declarations. A value's type
says what kind of record a value refers to, and the field language checks it.

## 4. Level 2: the language kinds

| Concept | Road, lane | Category | Holds |
|---|---|---|---|
| **Kind vocabulary** | Platform, policy | Definitional | The list of kinds, each with its six coordinates and its definition |
| **Kind definition** | Platform, policy | Definitional | One kind's fields, links, rules and changes of meaning |

## 5. Level 1: the kinds

### 5.1 Rules and governance (policy lane)

| Concept | Roads | Category | Holds |
|---|---|---|---|
| **Profile** | Platform, domain, federation | Normative | What a governed unit is, what it owns and depends on, and what it claims. Each road has its own profile, with its own fields: a platform profile selects facilities and conditions, a domain profile names its subjects and the federations that may compose it, a federation profile names its purpose, steward and judging platform |
| **Environment profile** | Platform | Normative | What the environment must provide: availability, placement rules, resources, timing, isolation and the failures it must survive |
| **Authority** | Platform, domain | Normative | Who, which authority constituted it, its jurisdiction (subjects and decisions) and, for a domain, its owning principal. Only a platform authority may be the root. For each decision it hands on, a constituting authority says whether it keeps it |
| **Constitution** | Platform, domain, federation | Normative | The source it restates, pinned (a part of the standard, a ledger), the lanes it governs, its enforcement rows and its conditions. Each row names every check of its requirement, each with its stage and evidence class. Each condition states its class: **structural** (judges a specification, and may be scoped to one subdomain), **step** (judges each request or event) or **obligation** (judges a stretch of history) |
| **Admissibility table** | Platform | Normative | What may fill each role of a proposal |
| **Evidence content rule** | Platform | Normative | Which fields each kind of record may hold, and the class of each field. A field it does not list is never written |
| **Disclosure view** | Platform | Normative | What a reader of the governance sees, what it leaves out on purpose, where it refuses, and how it is derived |

### 5.2 State (policy lane)

| Concept | Roads | Category | Holds |
|---|---|---|---|
| **Subdomain** | Domain | Definitional | Its purpose and terms. It groups the record types and atomic workflows that commit together, and it is the transaction boundary |
| **Record type**, the state atom | Domain | Definitional | Fields, identity, uniqueness, owner field and lifecycle. Each lifecycle transition is a move with the atomic workflow that takes it |
| **Link type** | Domain | Definitional | A relation between two record types: its ends, cardinality and what happens when either end goes |
| **Outside system** | Platform | Definitional | A system outside the platform that holds state: a mail server, a log on the local machine. It says whether domains may observe it, change it, or both |

### 5.3 Domain behavior (behavior lane)

| Concept | Category | Holds |
|---|---|---|
| **Atomic workflow**, the domain atom | Operational | One business decision: its intent (operation, inputs, key, what it changes and reads), its steps and its outcomes. Each step resolves to one operation: a state operation, a component contract, or a service request to another domain |
| **Component contract** | Contractual | One step's inputs, blocks and outcomes. Exactly one realization realizes it: a component, or the platform's evaluator for a check |
| **Transform** | Operational | A pure computation that realizes a component contract |
| **Side effect** | Operational | An effect that realizes a component contract: on a store, or on an outside system through a door. It states whether it observes or changes, whether a repeat is safe and what it captures |
| **Ingress**, a port | Contractual | Each start path of the workflow: its trigger, how inputs are filled, and its guard. A trigger is a command, an event, a deadline, a service request or a reply |
| **Egress**, a port | Contractual | What each outcome returns to the caller |
| **Event**, a port | Contractual | The fact a committed run announces, what it carries, and whether other members may take it |
| **Service contract**, a port | Contractual | A request another member may make, its delivery class and its replies. Exactly one atomic workflow answers it |
| **Actor** | Participatory | Who may call: a person, a role or a member, and the roles one principal may never hold together |

### 5.4 Platform behavior: the road (behavior lane)

| Concept | Category | Holds |
|---|---|---|
| **State operation** | Operational | One of the eight operations every record type shares: create, read, update or delete, on a record during a run or on a record type during a release, with the checks it enforces |
| **Door** | Operational | An operation the platform offers to components: a pure computation, a keyed hash, observing an outside system or changing one |
| **Placement** | Operational | The node roles, where snapshots are accepted, which worker runs each execution, and what keeps executions apart |
| **Scheduling** | Operational | How executions are scheduled, and whether a run's independent steps run at once |
| **Storage** | Operational | The store classes, the platform's own stores, how many writers a store may have, how a run commits, and the unit in which writes are ordered |
| **Recovery** | Operational | Which attempts are recorded durably, and what happens to an open one on restart |
| **Delivery** | Operational | How events and queued requests are delivered: partitions, attempts before parking, and who releases a parked delivery |
| **Change and versioning** | Operational | How the platform moves to a new snapshot, and what a change of schema does to stored state |
| **Budget** | Operational | How the platform enforces limits: deterministic budgets with a routable exhausted outcome |
| **External effects** | Operational | How a change to an outside system is made safe: intent, receipt and reconciliation |
| **Evidence store** | Operational | Where evidence lives, what protects it, and the envelope added to every event |
| **Debug log** | Operational | Whether and how the platform keeps a diagnostic log, and who may read it |
| **Read operation** | Contractual | A declared question about the governance: what it reads and the shape of its answer |
| **Reader** | Participatory | Who may read the governance |

### 5.5 Binding (binding lane)

| Concept | Facet | Roads | Holds |
|---|---|---|---|
| **Grant set** | Security | Domain | For one atomic workflow, one grant per start path: who may start it through that path, under which conditions, with a reason kept for audit |
| **Identification** | Security | Platform, domain | How a caller or reader is identified: a declared name, a verified credential, or a sign-in through another member's service contract. A domain's choice stays within what its platform's boundary supports |
| **Boundary** | Security | Platform | The protocols that reach the platform, and who can reach it |
| **Realization binding** | Runtime | Platform, domain | Which component realizes a capability, by digest, and its basis of fitness: a passing check for a guest component, or the genesis's trust for a host door. A guest also carries its metering and its place |
| **Evidence obligation** | Evidence | Platform, domain | At one outcome of a source port: the claim, the records that settle it, the verifiers who may read them, and what follows when proof is missing. The default consequence is a declared outcome with a declared next step |

### 5.6 Federation (policy lane)

| Concept | Category | Holds |
|---|---|---|
| **Manifest** | Normative | The pinned release of each member, and every crossing it permits: each event one member takes from another, and each request one member may make of another |

A federation also has a profile and a constitution (Section 5.1). Its constitution holds the
obligations that span members, such as forgetting a person in every member.

## 6. Level 0: what runs produce

These kinds are evidential. Runs produce them, and nobody authors them. Evidence obligations link
to them.

| Concept | What it is |
|---|---|
| **Record** | One stored instance of a record type |
| **Event occurrence** | One announcement of an event, with its envelope |
| **Execution record** | What one run did: its trigger, path, authority, outcome and resulting state |
| **Determination record** | What construction decided about one proposal |
| **Read record** | One answer to a read operation, and who asked |
| **Role change record** | One assignment or revocation of a role |

## 7. Aggregates

| Aggregate | Members, with counts | Outside its membership |
|---|---|---|
| **Atomic workflow** | Workflow: one. Ingress, egress, event: one each. Service contracts it answers: any. Component contracts: any. Transforms and side effects: any, each realizing one of its contracts | Its grant set, its realization bindings, and the actors that call it |
| **Interaction atom** | A source: a port, an actor, or a record type's lifecycle state for a deadline. One start path in the receiver's ingress. One grant in the receiver's grant set. One crossing in the manifest when source and receiver belong to different members | The source owns its port. The receiver owns the interaction atom |
| **Subdomain** | Subdomain: one. Record types and link types: any. Atomic workflows: one or more. Structural conditions scoped to it: any | |
| **Domain release** | Profile, constitution, authority: one each. Subdomains: one or more. Actors: one or more. Grant sets and realization bindings as its workflows require | |
| **Platform release** | Profile, environment profile: one each. Authorities: one or more, one of them the root. Constitutions, the language kinds, the eight state operations, its doors, its mechanisms and its bindings | |
| **Federation composition** | Profile, manifest: one each. Constitution: at most one. Members: two or more | |

## 8. Links

Every link below is typed, with its count and its inverse. A link marked *crosses* may name a
declaration in another member, and resolves through the manifest.

| From | Link | To | Count | Inverse |
|---|---|---|---|---|
| Atomic workflow | ingress, egress, event | Ingress, egress, event | Exactly one each | Exactly one each: the port serves it alone |
| Atomic workflow | belongs to | Subdomain | Exactly one | One or more |
| Atomic workflow | a step calls | Component contract | Any | Exactly one |
| Atomic workflow | a step calls | State operation | Any | Any |
| Atomic workflow | a step asks, *crosses* | Service contract | Any | Any |
| Atomic workflow | requests, *crosses* | Service contract | Any | Any |
| Atomic workflow | changes, reads | Record type, link type | Any | Any |
| Ingress | answers | Service contract | Any | Exactly one |
| Ingress | a path takes | Event, *crosses* | Any | Any |
| Ingress | a path takes a reply from, *crosses* | Service contract | Any | Any |
| Ingress | a path waits on | Record type, at a lifecycle state | Any | Any |
| Transform, side effect | realizes | Component contract | Exactly one | Exactly one, counting the evaluator's realization of checks |
| Side effect | reaches | Outside system | At most one | Any |
| Side effect | uses | Door | Any | Any |
| Record type | belongs to | Subdomain | Exactly one | Any |
| Record type | a transition is taken by | Atomic workflow | Exactly one per transition | Any |
| Record type | a field is erased by | Atomic workflow | Any | Any |
| Grant set | grants | Atomic workflow | Exactly one | Exactly one |
| Grant set | a grant matches | A start path of that workflow's ingress | Exactly one per grant | Exactly one per path |
| Grant set | a grant admits | Actor | Any | Any |
| Grant set | a grant's condition | Constitution | Any | Any |
| Identification | identifies | Actor, reader | Exactly one | At most one |
| Identification | signs in through, *crosses* | Service contract | At most one | Any |
| Realization binding | binds | Transform, side effect, door | Exactly one | Exactly one |
| Evidence obligation | at | A port's outcome | Exactly one | Any |
| Evidence obligation | settled by | Execution record or event occurrence, by field | One or more | Any |
| Evidence obligation | read by | Actor, reader | One or more | Any |
| Constitution | a condition governs | Atomic workflow, subdomain | Any | Any |
| Authority | constituted by | Authority | Exactly one, or the root | Any |
| Manifest | a member | Domain release | Two or more | Any |
| Manifest | a crossing | An interaction atom between two members | Any | Exactly one per crossing |

## Appendix. RI-2's kind codes on the canonical vocabulary

"Same" means the concept keeps its content. Every other entry names the change.

| RI-2 code | Canonical concept | Change |
|---|---|---|
| `PPNP` | Profile, platform road | Same |
| `PPEP` | Environment profile | Same |
| `PPKV` | Kind vocabulary | The six categories move into the kind definition for kind definitions |
| `PPKC` | Kind definition | Gains link shapes, aggregate shapes and levels. One artifact is level 3 |
| `PPEC` | Evidence content rule | Renamed. Normative |
| `PPAD` | Admissibility table | Same |
| `PPPJ` | Disclosure view | Renamed. Normative |
| `PPAU` | Authority, platform road | Shares one definition with `DPAU`. States whether a constituting authority keeps each decision |
| `PPCN` | Constitution, platform road | Shares one definition with `DPCN`. Rows record every check. Conditions state their class |
| `PBPL` | Placement | Same |
| `PBSC` | Scheduling | The write order moves to storage. Takes a new suffix, since `SC` also names the service contract |
| `PBST` | Storage | Gains the write order |
| `PBRC` | Recovery | Same |
| `PBCT` | Door, pure | Merged into door |
| `PBCS` | Door | Renamed |
| `PBSW` | State operation | Renamed |
| `PBEF` | External effects | Its list of outside systems moves to outside system |
| `PBDL` | Debug log | Same |
| `PEIB` | Boundary, and identification on the platform road | Split: protocols and reach stay in boundary, how actors are identified moves to identification |
| `PBRO` | Read operation | Same |
| `PBAC` | Reader | How a reader is identified moves to identification |
| `PBEV` | Evidence store | Recoded `PBED` |
| `PBBG` | Budget | Operational |
| `PBLS` | Delivery | Gains the attempt count for queued requests |
| `PBUP` | Change and versioning | Same |
| `PERB` | Realization binding, platform road | Shares one definition with `DERB`. States its basis of fitness: the genesis's trust |
| `DBAC` | Actor | How an actor is identified, including its sign-in, moves to identification |
| `DBWF` | Atomic workflow | Its ports and links are typed, with counts and inverses |
| `DBCC` | Component contract | Exactly one realization, counting the evaluator |
| `DBCT` | Transform | Same |
| `DBCS` | Side effect | Its outside system is a typed link |
| `DBEV` | Event | Contractual |
| `DBSC` | Service contract | Every link to it is typed, including those that cross members |
| `DBTI` | Ingress | Its paths name five triggers |
| `DBTE` | Egress | Same |
| `DPNP` | Profile, domain road | Same |
| `DPCN` | Constitution, domain road | May hold structural conditions scoped to a subdomain, and obligation conditions |
| `DPAU` | Authority, domain road | Shares one definition with `PPAU` |
| `DPSD` | Subdomain | Same |
| `DPOT` | Record type | A transition's decider and a field's eraser are typed links |
| `DPLT` | Link type | Same. No artifact uses it yet |
| `DERB` | Realization binding, domain road | Shares one definition with `PERB`. States its basis of fitness: a passing check |
| `DESB` | Grant set | Binding category. Each grant is typed to its start path and its actors |
| `FPNP` | Profile, federation road | Same |
| `FPMF` | Manifest | Its crossings are typed links |

**New kinds with no RI-2 code yet:** outside system, identification on both roads, evidence
obligation on both roads, the federation's constitution, and the six level 0 kinds. The
interaction atom is an aggregate, so it needs no kind of its own.

**The count.** RI-2 has 2 language kinds and 43 kinds at level 1. The canonical vocabulary keeps
the 2 language kinds and has 40 concepts at level 1. Six concepts serve more than one road:
profile, authority, constitution, identification, realization binding and evidence obligation.
Counted once per road, the 40 concepts make 48 kinds: RI-2's 43, less the pure door merged into
door, plus the 6 new kinds. The 6 level 0 kinds come on top.
