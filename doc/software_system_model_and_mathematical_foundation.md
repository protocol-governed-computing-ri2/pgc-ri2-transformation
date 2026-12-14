# Software System Model Mathematical Foundation
## A capability-surface foundation for deterministic business specification

**Status:** Conceptual foundation for a mathematical model  
**Purpose:** Define the structural and semantic basis for an authoritative, machine-readable model of a business system, its processes, and its rules, suitable for deterministic PGC construction.

---

## 1. Purpose and central idea

We model a software system as a **governed state machine**. Its business state consists of the facts it records. An authorized request or event can trigger a workflow that changes those facts according to business rules.

A **State Atom (SA)** is one complete logical record of a business entity, including its identity and all its attributes. A **Domain Atom (DA)** expresses business behavior through a workflow. For example, when WebWallet registers a new user, it creates one User record. That record is a State Atom.

A complex business system is represented as a **bounded capability surface**. That surface is progressively decomposed into smaller, governed capability surfaces until its permitted business capabilities are represented by atomic executable workflows.

Each surface has a normative policy boundary defining what is permitted. The behavior realized within that boundary may occupy only part of the permitted surface; it must never exceed it.

The model therefore captures, in one coherent structure:

1. **Business capability** — what the system is permitted and required to do.
2. **Normative policy** — the fixed boundary within which behavior is authorized.
3. **Behavior** — the business processes and rules that realize permitted capabilities.
4. **State ownership** — which subdomain owns each entity type and which Domain Atom may perform each transition.
5. **Interaction** — how independently owned capabilities communicate through explicitly governed relationships.

The intended output is an authoritative, machine-readable **Software System Model and its Specification**. It is not merely a diagram, requirements catalogue, or collection of process descriptions. It is a closed, internally consistent specification from which PGC construction artifacts can be determined.

## 2. The capability-surface model

Let a business system be represented by a surface $S$. For example, the National Health Care Operating System (NHC-OS) is the complete system surface.

The surface is recursively partitioned into bounded subsystems, domains, subdomains, and Domain Atoms.

### 2.1 Five conceptual tiers

| Tier | Unit | Meaning |
|---|---|---|
| T1 | Business system | The complete system capability surface |
| T2 | Subsystem - business term | A bounded major business capability within the system |
| T3 | Domain - software realization of subsystem | A governed business capability area within a subsystem |
| T4 | Subdomain | A further bounded refinement of a domain |
| T5 | Domain Atom (DA) / Workflow (WF) | An atomic, executable business capability |

The tiers describe progressively finer scopes of capability ownership. They do not require every branch to have the same depth. A domain may contain several subdomain levels, while another may decompose directly into Domain Atoms.

### 2.2 Containment and refinement

A child scope can take responsibility for part or all of its parent's specified behavior. Let $B_v$ represent the behavior of parent $v$ and $B_c$ the behavior of each child $c$.

$$
B_c \subseteq B_v
$$

A decomposition is complete when the children collectively account for every capability the parent specifies.

$$
\bigcup_{c\in\operatorname{Children}(v)} B_c = B_v
$$

If the union is a strict subset, some specified behavior still needs a home. Section 5 explains why a permission the parent leaves unused creates no such gap.

## 3. Policy encloses behavior

A normative policy defines a fixed permissible capability surface for a particular admitted specification version. Behavior is the realization of capabilities within that surface.

For a policy surface $P$ and its realized behavior surface $B$:

$$
B \subseteq P
$$

Policy is fixed for the relevant normative-profile version. Behavior can evolve through governed specification changes and implementation changes, but it cannot extend beyond the applicable policy boundary.

A policy change is a change to the governing specification; it does not silently enlarge the authority of an existing admitted version.

### 3.1 Platform and Domain Policies

A Platform Normative Profile (PNP) defines the permissible computational substrate and realization capabilities. It constrains the behavior that can be realized on that platform.

Domain Normative Policy defines the permissible business capability surface at the applicable business scope. For example, a domain policy bounds the behavior that its Domain Atoms may exhibit.

These are distinct sources and scopes of normative constraint, but both follow the same containment principle:

$$
\text{Permitted behavior} \subseteq \text{Applicable policy boundary}
$$

A platform profile does not define insurance or claims business behavior. It constrains the computational realization available to the business specification.

### 3.2 Behavior is not an execution trace

The behavior surface represents the specified and authorized capability of a workflow or system. It is not the sequence of events in one particular runtime execution.

Runtime execution is a temporal manifestation of the specified behavior. It must remain within the behavior and policy boundaries already established by the admitted specification.

## 4. State ownership and authority to change state

Each governed entity type belongs to one subdomain. The subdomain defines the entity's attributes and lifecycle. **Each declared lifecycle transition belongs to exactly one Domain Atom in that subdomain.**

In WebWallet, the Identity subdomain owns the User entity type. Five workflows operate on User records.

| Workflow | Effect on a User record |
|---|---|
| `REGISTER_NEW_USER` | Creates the record in `awaiting_review`. |
| `ACCEPT_USER` | Changes `awaiting_review` to `accepted`. |
| `REJECT_USER` | Changes `awaiting_review` to `rejected`. |
| `FORGET_USER` | Changes `accepted` to `forgotten` and erases the user's names and email address. |
| `LIST_USERS` | Reads records without changing their state. |

Both `ACCEPT_USER` and `REJECT_USER` update the same two attributes, `stage` and `grounds`. Their business capabilities remain distinct. One workflow can approve a pending registration and the other can reject it. Neither may perform the other's transition.

### 4.1 Formal ownership invariant

Let $T$ be the set of declared lifecycle transitions and $D$ the set of Domain Atoms. Each transition identifies the entity type, the operation and the permitted change of state.

$$
\operatorname{Owner}: T \to D
$$

Every transition must have exactly one owner. A missing owner leaves the transition unassigned. Two owners for the same transition create a conflict. One Domain Atom may own several transitions, and a read-only workflow needs none.

### 4.2 ACID properties of a Domain Atom

The design goal is for each invocation of a Domain Atom that changes business state to execute as one **ACID transaction**. Transition ownership determines which workflow may make a particular change. The transaction determines how those changes take effect.

| Property | What the workflow must guarantee |
|---|---|
| Atomicity | All changes in the transaction take effect together, or none do. |
| Consistency | Each committed change preserves the business rules and integrity constraints that apply to the transaction. |
| Isolation | Concurrent invocations cannot see one another's unfinished changes. The specification must define which other effects of concurrency it permits. |
| Durability | Once the transaction commits, its changes survive a crash and recovery. |

WebWallet registration creates a User, an email fingerprint, an issued handle and two links. Atomicity requires all five changes to commit together. If the last link fails, none of the changes may persist.

Isolation matters when two reviewers try to accept and reject the same user at the same time. Both workflows require `awaiting_review`. Even if both initially see that state, only one may commit. Once one succeeds, the other must fail or recheck the precondition against the new state.

When one Domain Atom sends a request event to another, the receiving workflow starts a separate transaction. The sender's commit alone gives no guarantee that the receiver will succeed.

## 5. Additive decomposition and completeness

A policy can permit more than a release promises to deliver. Suppose a policy allows users to open and close accounts, but the release specifies only opening accounts. Assigning the opening capability completes the allocation for that release, provided no business requirement mandates closing accounts.

Let $P_D$ be the domain's permissible capabilities, $B_D$ its specified behavior and $R_i$ the region claimed by each canonical Domain Atom.

$$
R_i \subseteq B_D \subseteq P_D
$$

Distinct atoms must have disjoint capability regions. As the User example shows, two atoms can satisfy this rule while updating the same fields.

$$
R_i \cap R_j = \varnothing \quad \text{for } i \ne j
$$

**Behavioral completeness** means that every specified capability has an owner.

$$
\bigcup_{i=1}^{n} R_i = B_D
$$

Any capability in $B_D \setminus \bigcup_i R_i$ needs an assignment. A separate check must establish that the specification includes every required business capability.

**Full policy coverage** means that the specification uses every permission in the domain's policy.

$$
B_D = P_D
$$

A release can be behaviorally complete while leaving permissions in $P_D \setminus B_D$ unused.

For a measure $\mu$ on these sets, disjoint regions allow additive accounting.

$$
\sum_{i=1}^{n}\mu(R_i)
= \mu\left(\bigcup_{i=1}^{n}R_i\right)
\leq \mu(B_D) \leq \mu(P_D)
$$

Use set equality to check completeness. A measure can assign zero weight to a missing capability. A rule that constrains several regions adds no extra capability to the count.

## 6. Interaction between independently owned capabilities

Domain Atoms can operate on the same records while retaining exclusive authority over their respective transitions.

Business capabilities commonly depend on one another. Such interaction is represented separately from containment and ownership.

The interaction graph is

$$
G=(V_G,E_G)
$$

Each vertex in $V_G$ identifies a participant, such as an actor, a business workflow or a platform workflow. Each directed edge in $E_G$ describes a governed interaction.

$$
e=(\text{source},\text{target},\text{event},\text{authorization},\text{contract})
$$

An interaction must identify its authorized participants and its applicable contract. When a Domain Atom needs a transition owned by another atom, it sends a governed request event to that atom. The receiving atom checks authorization and the transition's preconditions.

Actor invocation and event-driven invocation must likewise be governed by explicit authorization. The interaction graph does not grant ambient authority merely because two units are connected.

Thus:

- The hierarchy and capability regions describe **containment and ownership**.
- The interaction graph describes **communication and dependency**.

### 6.1 Validating an interaction

Before construction, the checker must establish that each interaction meets the following conditions.

1. The source and target resolve to declared participants in the admitted specification.
2. The source can produce the event and the target can accept it under compatible contract versions.
3. The applicable policy identifies who may initiate the interaction and under what conditions.
4. The target owns any requested business transition. Every state access has a declared basis.
5. If a response is required, a separate edge defines its contract. The contracts specify how to associate the response with its request, identify the event that caused it and record the required evidence.

At execution, the platform must evaluate conditions that depend on the caller or current state. The recorded evidence must let a reviewer trace the request to its outcome, including a refusal.

## 7. Recursive normative refinement

Each applicable scope has a normative boundary. A child specification refines its parent's permissible surface; it cannot widen it.

For a child policy surface $P_C$ and parent policy surface $P_P$:

$$
P_C \subseteq P_P
$$

The child's behavior must remain within its own policy boundary:

$$
B_C \subseteq P_C
$$

This rule applies recursively through subsystem, domain, subdomain, and Domain Atom scopes, subject also to the applicable platform normative constraints.

Refinement adds precision and assigns responsibility. It does not create authority absent from the parent specification.

## 8. Deterministic specification by progressive refinement

The business problem is transformed into a construction-ready model through explicit, governed refinement operations.

Conceptually:

$$
B_0 \xrightarrow{R_1} B_1
\xrightarrow{R_2} B_2
\xrightarrow{R_3} \cdots
\xrightarrow{R_n} M
$$

where:

- $B_0$ is the admitted business problem.
- $R_i$ is a defined refinement operation.
- $B_i$ is the resulting progressively precise specification state.
- $M$ is the complete Software System Model and its Specification.

Refinement proceeds through questions such as:

| Refinement | Determination |
|---|---|
| System to subsystems | How to affnitize business capabilities into partitions for multiple stakeholders and providers? |
| Subsystem as a domain | What governed domain constitutes subsystem for a single provider? |
| Domains to subdomains | How is each domain capability surface partitioned for strict separation of concerns? |
| Subdomains to Domain Atoms | Which workflows realize the subdomain’s capabilities, and which transitions may each perform? |
| Across all levels | What policies, rules, state ownership, contracts, authorization, and interactions apply? |

### 8.1 Closure without invention

A refinement operation must preserve the meaning and constraints of its parent specification while adding explicit precision.

It must not silently:

- Invent a business requirement.
- Infer an unstated policy or rule.
- Default an unspecified decision.
- Assign authority without an explicit basis.
- Repair, complete, or reinterpret an incomplete declaration as though it were approved.

If required information is missing, ambiguous, inconsistent, or contradictory, the model must expose that condition and identify what must be resolved. It must not manufacture a valid-looking result.

### 8.2 Checking specification closure

Before construction, the checker must answer each question from the declarations and their governing rules.

| Check | Question |
|---|---|
| Scope | Does every scope have a valid place in the hierarchy, with one root and no cycles? |
| Policy | Does each child stay within its parent's permissions, and does each workflow satisfy the applicable platform constraints? |
| Coverage | Does the specification include every required capability and assign each specified capability exactly once? |
| Ownership | Does each entity type have one owning subdomain and each transition one responsible Domain Atom in that subdomain? |
| Interactions | Do all invocations, events and responses pass the checks in Section 6.1? |
| References | Does every required reference resolve to the intended declaration and version in the snapshot or its declared dependencies? |

A missing or contradictory answer blocks construction. The checker must identify the affected declarations so the designer can resolve the issue. Closure establishes what the model specifies. Runtime tests must still establish how the implementation behaves.

## 9. Authoritative machine-readable model

The model is authoritative: it is the governed source from which the system's construction artifacts are determined.

At minimum, it must represent:

1. **System identity and scope** — the business-system boundary and its declared purpose.
2. **Capability hierarchy** — parent/child containment and canonical capability allocation.
3. **Normative boundaries** — applicable platform and business policies, their scope, and their versions.
4. **Business behavior** — workflows, business rules, conditions, transitions, and permitted outcomes.
5. **Domain Atoms** — atomic workflow identity and its bounded capability region.
6. **State Atoms** — complete logical records, each with an entity identity and all its attributes.
7. **State ownership** — the subdomain that owns each entity type and the Domain Atom responsible for each permitted transition.
8. **Contracts** — declared inputs, outputs, events, and interaction contracts.
9. **Authorization** — actors, invocation authority, and authorization of event-driven interactions.
10. **Dependencies and interactions** — explicit relationships between independently owned capability units.
11. **Completeness and conformance evidence** — unresolved declarations, invariant checks, and evidence of closure.
12. **Version and snapshot identity** — the exact admitted specification state and its manifest.

The model must distinguish declarations from derived results. Derived artifacts and validation results must be traceable to the declarations and refinement rules that produced them.

## 10. Snapshot and construction boundary

The complete admitted specification is captured as a versioned snapshot with an authoritative manifest.

The snapshot defines the logical governance boundary for the set of workflows, actors, contracts, and interactions admitted together. Individual Domain Atom workloads remain identifiable within that boundary.

The model and its construction process must preserve the distinction between:

- The **logical governance boundary** established by the admitted snapshot.
- The **Domain Atom workload boundary** used to identify executable business capabilities.
- The **physical deployment boundary**, which may distribute workloads across infrastructure without changing their logical ownership or authority.

A snapshot is the unit of governed specification versioning. Its constituent declarations and derived artifacts are accounted for by the snapshot manifest.

## 11. Core invariants

The following invariants form the initial mathematical and conformance foundation.

| ID | Invariant | Requirement |
|---|---|---|
| I-01 | Parent containment | Every child capability surface is contained within its parent. |
| I-02 | Policy containment | Realized behavior never exceeds its applicable normative policy surface. |
| I-03 | Recursive refinement | A child policy cannot widen its parent policy boundary. |
| I-04 | Exclusive capability ownership | Distinct canonical Domain Atoms have disjoint capability ownership. |
| I-05 | State and transition ownership | Each entity type belongs to one subdomain. Each declared transition has exactly one owning Domain Atom in that subdomain. |
| I-06 | Additive accounting | Disjoint capability regions can be accounted for without double-counting. |
| I-07 | Explicit interaction | Cross-boundary communication is represented by governed contracts and relationships. |
| I-08 | No ambient authority | Invocation and event participation require explicit applicable authorization. |
| I-09 | Closure without invention | Missing or ambiguous declarations are exposed, not silently inferred or repaired. |
| I-10 | Snapshot integrity | The admitted model, its version, and its manifest identify one complete governed specification state. |
| I-11 | ACID transaction | Each state-changing Domain Atom invocation preserves atomicity, consistency, isolation and durability. |

These are foundational invariants. Their precise predicates, validation algorithms, and conformance consequences must be formalized in the subsequent mathematical model.

## 12. Foundational proposition

The model rests on the following proposition:

> A software system can be specified as a recursively decomposable, bounded capability surface. Normative policy defines the permissible surface at each applicable scope. Canonical Domain Atoms claim mutually exclusive regions of that surface, perform only the transitions they own, and realize business behavior only within their authorized regions. Explicitly governed interactions connect these independently owned capabilities. When the hierarchy, policies, behavior, ownership, interactions, and required declarations are complete and consistent, the resulting machine-readable model constitutes an authoritative specification from which deterministic PGC construction can proceed.

This proposition is the starting point for defining the mathematical structures, refinement operators, validation rules, and authoring tool that will produce the Software System Model and its Specification.

**1. The Software System Model**

The model has six related mathematical structures.

1. Scope hierarchy

A recursively decomposable tree of system, subsystem, domain, subdomain and Domain Atom scopes.

2. Policy surfaces

The permissible capability regions at each scope.

3. Behavior surfaces

The capabilities actually specified and realized within policy boundaries.

4. Ownership partition

Subdomains own entity types. Domain Atoms own capability regions and the transitions assigned to them.

5. Interaction graph

The governed relationships connecting independently owned capabilities.

6. Specification closure

The completeness and consistency conditions required for authoritative construction.

These six aspects of one model need not correspond to six separate PGC artifact types.

**2. The mathematical model**

Let the system hierarchy be a rooted tree:

$$
H=(V_H,E_H)
$$

where each node $v\in V_H$ represents a scope, such as a domain or subdomain.

For every scope $v$, define:
- $P_v$: its normative policy surface.
- $B_v$: its specified behavior surface.
- $A_v$: the capability region owned by that scope's canonical atoms.

The first invariant limits behavior to the policy surface.

$$
B_v\subseteq P_v
$$

For a child scope $c$ of parent $v$:

$$
P_c\subseteq P_v
$$

This expresses progressive policy refinement.

Let the canonical workflows in this scope claim the following capability regions.

$$
A_1,A_2,\ldots,A_n
$$

Their ownership must be mutually exclusive:

$$
A_i\cap A_j=\varnothing
\quad \text{for }i\neq j
$$

Together, the regions account for the following portion of specified behavior.

$$
A_v=\bigcup_{i=1}^{n}A_i\subseteq B_v
$$

Allocation is complete when every specified capability has an owner.

$$
\bigcup_{i=1}^{n}A_i=B_v
$$

**3. The eight State Atom workflows**

The proposed platform workflows create, read, update and delete schemas ($S$) and record instances ($I$). The subscripts $C,R,U,D$ identify those four operations in order.

$$
C_{SA}=
\{
S_C,S_R,S_U,S_D,
I_C,I_R,I_U,I_D
\}
$$

In this design, the platform implements these workflows once. They occupy a region of the platform behavior surface.

$$
C_{SA}\subseteq B_{platform}
$$

The PNP constrains the permissible use of this platform behavior:

$$
P_{PNP}\subseteq P_{platform}
$$

For this comparison, each policy surface below contains permissions to invoke the same family of platform operations. Domain and subdomain policies can narrow those permissions further.

$$
P_{subdomain}\subseteq P_{domain}
\subseteq P_{PNP}
$$

A subdomain does not acquire ownership of the eight State Atom workflows merely because it invokes them.

The platform owns their implementation and capability identity. The subdomain retains ownership of the entity type, and each Domain Atom retains authority over its assigned transitions.

**WebWallet example**

The platform provides S-CREATE, a generic workflow for creating schemas. WebWallet’s Identity subdomain owns the User state schema and its domain-specific constraints.

Suppose an initialization workflow in the Identity subdomain sends a request event under a `TI_` contract. The domain policy determines whether the request is authorized. The platform executes S-CREATE, so the domain and subdomain need no separate copies.

**4. Is a separate State Atom Usage Profile needed?**

A separate profile is unnecessary if the following declarations express availability, authorization and invocation unambiguously.

- Policy surface declarations.
- Capability references.
- State ownership assignments.
- Authorization declarations.
- Governed interaction edges.

| Relationship | What it means |
|---|---|
| Capability availability | The platform provides the eight workflows. |
| Policy authorization | The domain permits a specific use under stated conditions. |
| Behavioral invocation | A subdomain workflow requests an operation. |

The model must make all three relationships explicit. They can share an artifact.

**5. The interaction graph**

In the proposed WebWallet initialization example, the source is the Identity initialization workflow and the target is the platform's `S-CREATE` workflow. The request identifies the User schema and version. The checker must resolve the authorization for schema creation and verify that both participants support the request contract.

The response travels along a separate edge. A request identifier connects the result to the original request. The evidence must show which schema version the platform created or why it refused the request.

**6. First validation case — the WebWallet User lifecycle**

Use the five business workflows in Section 4 to test the model. Trace registration through two possible paths. One user proceeds from review to acceptance and then to erasure of personal details. Another proceeds from review to rejection. Use separate trials for failures and competing requests.

The schema and instance operations below describe a proposed platform design. The table gives expected results for validation.

| Case | Expected result |
|---|---|
| Initialize the User schema | The admitted platform profile permits `S-CREATE`. An authorized request produces a result tied to the requested schema version. An unauthorized request leaves the schema unchanged. |
| Register a user | Trace the first User instance creation through `I-CREATE`. The User, email fingerprint, issued handle and two links commit together. A failure on the last link leaves none of them behind. |
| Accept or reject | Each workflow can take only its declared transition from `awaiting_review`. The recorded stage and grounds agree with the decision. |
| Accept and reject concurrently | For two otherwise valid requests on the same pending User, at most one decision commits. The losing request cannot overwrite the winning decision or its grounds. |
| Forget an accepted user | The change to `forgotten` and erasure of names and email commit together. A failure during erasure leaves the prior record intact. |
| List users | An authorized read returns the permitted records without changing them. An unauthorized request discloses no records. |
| Recover after a crash | Committed changes survive recovery. No partial registration or decision becomes visible. |

For each case, trace the outcome to the workflow, contract and policy versions identified by the admitted snapshot. If the existing declarations cannot express a requirement, identify the missing information before introducing a new artifact.
