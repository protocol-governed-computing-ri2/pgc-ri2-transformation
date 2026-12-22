# PGC Mathematical Model: Architectural Dimensional Analysis

**Status:** Working research paper — proposed mathematical model; empirical dimension inventory pending.

**Scope.** This paper proposes a model of Protocol-Governed Computing (PGC) that can describe and compare different implementations. The model supplies the concepts and the tests. RI-2 is the first case study. Where useful, we reconstruct its design from declarations, bindings and execution records, then ask how well it fits the model. A feature of RI-2 becomes a candidate for the general model only when we can explain the concern it serves independently of that implementation.

## 1. Motivation

Replace the earlier two-dimensional capability-surface metaphor with an n-dimensional capability space. The Venn diagram remains a useful projection, but it is not the mathematical model itself. Give concrete meaning to n by deriving dimensions from the platform's Separation of Concerns (SoC). This connects mathematical representation, architectural separation of concerns, and machine-readable normative specification.

The foundational proposition remains: normative policy encloses behavior; canonical Domain Atoms own mutually exclusive business capability regions and governed entity-attribute state; explicit governed interactions compose independently owned capabilities; complete and consistent declarations enable deterministic PGC construction.

### 1.1 Concepts and their counterparts in software

Consider the same system at three scales. From the top down, each scale narrows the question of what the system may do. From the bottom up, governed interactions explain how individual capabilities work together.

| Scope | Meaning in the proposed model | How the parts compose |
|---|---|---|
| Platform | The universe of capabilities in which we model the system as a whole. Section 2 represents this universe as the $n$-dimensional space $\Omega$. | A platform profile narrows the capabilities available to the system. Domains realize the system's business purposes within those limits. |
| Domain and subdomain | A subsystem of the whole, viewed at the scale of a business responsibility. | A single subdomain can stand for all the business capabilities of a domain. When there are several, their capabilities and declared interactions together describe the domain. The domain retains responsibility for policy and releases. |
| Atom | A Domain Atom represents one atomic workflow encapsulating one business capability. | Atomic workflows compose within a subdomain. A workflow may use several components. Each invocation is a distinct run of that workflow. |

Composition has two aspects. **Allocation** assigns responsibility for a business capability to an Atom. **Interaction** determines how those capabilities work together. For example, approving an application and notifying the applicant are distinct decisions. A declared interaction can connect them even if the same subsystem owns both. Moving notification to another subsystem changes the interaction boundary while preserving the two business responsibilities.

### 1.2 Three models at each scale

At each scale, policy artifacts express the **Semantic Model**, behavior artifacts express the **Kinetic Model**, and binding artifacts express the proposed **Engagement Model**. The three columns answer different questions about the same capability.

| Scope | Policy · What is permitted? | Behavior · What can happen? | Binding · Who or what makes it happen, and how can we tell? |
|---|---|---|---|
| Platform | **Platform policy** defines the admissible capabilities and constraints. | **Platform behavior** defines common operations, including the state workflows. | **Platform binding** identifies the admitted implementations and execution facilities. |
| Domain | **Domain policy** narrows platform permissions and assigns ownership to subdomains. | **Domain behavior** defines business workflows and their interactions. | **Domain binding** connects declared capabilities to approved components and places of execution. |
| Atom | **Atom policy** collects the permissions and obligations applicable to one workflow. | **Atom behavior** describes its steps, branches and outcomes. | **Atom binding** identifies the applicable actor, implementation and evidence obligations for a run. |

Each cell is a view of applicable declarations. For example, an Atom can inherit policy from its domain and use a component bound by the platform. An implementation may combine several declarations in one artifact or distribute one declaration across several artifacts. The nine cells describe viewpoints. Section 5 gives the tests for counting dimensions.

## 2. Policy as an n-dimensional capability space

Let the platform have n independently defined concern dimensions $X_1, X_2, \ldots, X_n$, each with a typed value domain $D_i$.

$$
\Omega=\prod_{i=1}^{n}D_i
$$

A point is a tuple $\mathbf{x}=(x_1,x_2,\ldots,x_n)$, where $x_i\in D_i$. Policy defines the admissible subset:

$$
P=\{\mathbf{x}\in\Omega\mid C(\mathbf{x})\}\subseteq\Omega
$$

Here C is the conjunction of applicable normative constraints.

- Dimensions define what can be expressed.
- Policy defines what is permitted.
- Behavior specifies what may be realized.
- Bindings relate declared behavior to the conditions under which a run may realize it and the evidence the run must leave.
- Execution realizes a declared path.

For the motivating two-dimensional example, behavior may be expressed as $y=f(x)$. Requiring x and y to be positive integers restricts admissible points to the positive integer lattice in the first quadrant, not the entire quadrant. Generalize to n dimensions without assuming that the dimensions are numerical, continuous, or Euclidean.

## 3. Behavior as a trajectory within policy space

A single-valued function is insufficient to represent all branching, revisiting, concurrent, or event-dependent behavior. A discrete execution trajectory can instead be represented as:

$$
\gamma=(\mathbf{x}^{(0)},\mathbf{x}^{(1)},\ldots,\mathbf{x}^{(m)})
$$

The fundamental containment invariant is:

$$
\boxed{\forall k,\quad \mathbf{x}^{(k)}\in P}
$$

Two admissible points do not necessarily imply an admissible transition. Introduce a policy-authorized transition relation $R_P\subseteq P\times P$ and require:

$$
\forall k<m,\quad (\mathbf{x}^{(k)},\mathbf{x}^{(k+1)})\in R_P
$$

Declared behavior specifies a set of permitted trajectories, rather than being identical to one observed execution. This provides a basis for distinguishing the Semantic Model from the Kinetic Model. Concurrent execution may require partial orders rather than a single total sequence.

**Open issue [GAP-01]:** Determine whether architectural capability coordinates alone distinguish successive execution states. If not, introduce an explicit operational state space and a projection from execution states to capability coordinates. Define how events, state, concurrency, and causation enter the transition relation.

**Figure placeholder [FIG-01]:** Three-dimensional projection showing ambient capability space, admissible policy subset, and execution trajectory entirely inside it. This is illustrative, not a claim of Euclidean geometry.

### 3.1 Engagement Model · Three facets of binding

Binding is the least developed part of this proposed model. Knowing that a trajectory $\gamma$ is permitted still leaves three questions about a particular run.

1. **Security binding.** Who may initiate this Atom, and on what authority? Identification names the actor. Authentication establishes what supports that identity claim. Authorization determines whether the actor may invoke the workflow in the given context. An actor may be a person or another domain. The draft's proposed five-service classification places these three services here and assigns the remaining two to platform and domain policy and behavior. Their names and precise allocation remain open. A local profile that takes a supplied name on trust illustrates why identification and authentication need separate treatment.
2. **Runtime binding.** Which implementation may carry out each step? A runtime binding connects a step's declared capability to a permitted realization. One implementation might select a component when constructing a release. Another might allow a choice among qualified components at invocation. In either case the model must say who may make that choice, what constrains it and how to identify the component actually used.
3. **Evidentiary binding (working hypothesis).** What must an observer be able to verify about this run? A candidate binding relates an obligation to the evidence that would discharge it. For example, a reviewer might need to establish which sealed release governed a decision, which workflow ran and what outcome it reached, while keeping private input values out of the evidence. The obligation exists before execution. The evidence becomes available as the run proceeds.

### 3.2 One example across the three facets

Suppose an application has been approved and a notification is due. The authority to approve the application need not include authority to disclose its contents. A security binding identifies who may send the notice and to whom. A runtime binding identifies an admissible means of delivery. An evidentiary binding states what would support a claim about the outcome.

Suppose the system cannot find a delivery address. Evidence of approval still supports the original decision. A successful check of the delivery component establishes its fitness under the conditions tested. Neither establishes that the applicant was notified. Even a record that the component accepted a message may leave receipt by the applicant unresolved. The business claim determines which evidence matters.

**Open issue [GAP-08]** Define the three binding relations, identify the source and scope of the five-service classification, and determine which obligations belong to each scope and when they must be resolved. For evidentiary binding, specify the claim, required record, authorized verifier and treatment of missing evidence. Test both a completed step and a branch that never reaches it.

## 4. Giving concrete meaning to n

Define n provisionally as the number of semantically independent, normatively governable architectural concerns required to describe the platform:

$$
\boxed{n=|\operatorname{SoC}_{platform}|}
$$

Dimensions may be Boolean, categorical, enumerated, relational, or structured. The following inventory is illustrative only; it is not derived from the actual PNP.

| Candidate | Concern | Illustrative value domain |
|---|---|---|
| X1 | Identity | Admissible identities |
| X2 | Authorization | Admissible authority assignments |
| X3 | Computation | Admissible computational capabilities |
| X4 | Execution control | Admissible routing and sequencing |
| X5 | State management | Admissible state operations |
| X6 | Transformation | Admissible data transformations |
| X7 | Side effects | Admissible external effects |
| X8 | Communication | Admissible event interactions |
| X9 | Runtime binding | Admissible realization bindings |
| X10 | Evidence | Admissible evidence obligations |

**Open issue [GAP-02]:** Derive the actual inventory from the governing standard and `local_unsigned` PNP. Determine the appropriate granularity and whether structured dimensions need decomposition. Do not equate artifact count with dimension count. Actual n = TBD.

## 5. Independence: the central criterion

Distinguish architectural independence from unrestricted mathematical independence. Consider authorization and state operation as separate concerns:

- Authorization values: reader, writer.
- State operation values: read, create, update.

Their Cartesian product contains six combinations. An illustrative policy admits four:

| Authorization | Read | Create | Update |
|---|---|---|---|
| Reader | Admitted | Excluded | Excluded |
| Writer | Admitted | Admitted | Admitted |

The dimensions remain architecturally distinct even though policy constrains their joint values.

> Dimensions are independently defined; policy governs their permissible composition.

### 5.1 Dimension admission tests

| Criterion | Requirement |
|---|---|
| Semantic independence | Represents a distinct architectural concern. |
| Non-redundancy | Cannot be completely derived from other dimensions in the ambient model. |
| Independent specification | Its value domain can be defined independently. |
| Normative governability | Policy can explicitly constrain its admissible values. |
| Composability | Relationships with other dimensions can be explicitly declared and validated. |

These are candidate metamodel validation rules. Independence here is not statistical independence or linear independence. Policy may induce functional dependencies without invalidating the ambient vocabulary.

**Open issue [GAP-03]:** Formalize independence and minimality tests, distinguish derived coordinates from genuine concerns, and determine whether alternative decompositions are equivalent. Establish a reproducible counting rule before asserting a unique n.

## 6. PNP as a restriction operator

The PGC standard establishes the universal capability vocabulary. A PNP selects and restricts it:

$$
P_{\text{PNP}}\subseteq P_{\text{Standard}}\subseteq\Omega
$$

For the local profile:

$$
P_{\text{local\_unsigned}}=\{\mathbf{x}\in\Omega\mid C_{\text{local\_unsigned}}(\mathbf{x})\}
$$

A PNP cannot introduce a capability or architectural dimension not permitted by the governing standard. It may restrict admissible values, fix a dimension to one value, prohibit capabilities, establish cross-dimensional constraints, and narrow permissible transitions.

Distinguish the ambient dimension count $n_{platform}$ from the count of variable coordinates in a profile:

$$
n_{\text{PNP,variable}}=|\{i:|\pi_i(P_{\text{PNP}})|>1\}|
$$

Here $\pi_i$ projects onto coordinate i. This is not necessarily the number of independent degrees of freedom: cross-dimensional constraints can reduce freedom further. The standard establishes architectural dimensionality; the profile constrains available freedom.

### 6.1 Reading a platform profile across the three models

A profile narrows the platform in three related ways. Platform policy limits the admissible configurations. Platform behavior specifies which paths may connect them. Platform bindings constrain how those paths can be realized and what evidence must accompany them. Two profiles could permit the same notification workflow while requiring different proof of the sender's identity or different evidence of delivery.

For a profile $p$, let $\Gamma_p$ denote the trajectories its behavior admits within $P_p$. For a trajectory $\gamma\in\Gamma_p$, let $E_p(\gamma)$ be the set of compatible combinations of actor authority, runtime bindings and evidence obligations. A candidate test for a path intended to be executable is

$$
E_p(\gamma)\ne\varnothing.
$$

An empty set would flag a path that policy and behavior allow but for which no compatible engagement has been specified. A nonempty set means at least one combination satisfies the declared constraints. Verifying what happened in a particular run is the separate evidentiary question in GAP-08.

This test assumes that $\gamma$ identifies the steps relevant to binding. If two paths project onto the same capability coordinates but invoke different components, apply the test to the underlying operational paths in GAP-01. Otherwise a valid binding for one path could conceal a missing binding for the other.

**Open issue [GAP-04]:** Determine the appropriate measure of effective freedom for mixed categorical, relational, and structured dimensions. Record fixed and prohibited coordinates separately. Formalize refinement across platform, PNP, domain, and subdomain scopes without assuming all scopes use identical coordinate vocabularies.

## 7. Application to the eight State Atom workflows

The following example tests the distinction between a concern and the operations that realize it. The number eight belongs to the decomposition under study. A platform with a different set of state operations might still express the same state management concern.

The eight canonical workflows are not automatically eight independent architectural dimensions. They are eight operations within the State Management concern:

$$
D_{\text{state-op}}=\{S_C,S_R,S_U,S_D,I_C,I_R,I_U,I_D\}
$$

The platform defines and implements these workflows once. A particular invocation of S-CREATE composes multiple concerns:

| Concern | Illustrative selected value |
|---|---|
| State operation | S-CREATE |
| Identity | WebWallet User schema |
| Authorization | Authorized initialization workflow |
| Communication | Governed request event |
| Transformation | Declared schema validation |
| Side effect | Schema persistence |
| Runtime binding | Admitted persistence capability |
| Evidence | Schema creation outcome |

The same generic workflow operates on different entities without changing the fundamental architectural dimensions. Domain ownership and authorization remain contextual. Physical persistence remains distinct from logical state management.

**Open issue [GAP-05]:** Map the example to actual PGC artifact identities, TI_/TE_ contracts, event edges, authorization, and admitted bindings. Determine whether validation belongs to transformation or a separate concern. Resolve the boundary between schema initialization and immutable snapshot admission; execution must not amend sealed authority.

## 8. Empirical derivation from local_unsigned

**Question for the first case study.** Which concerns does the model predict, and how does RI-2 represent them? Start with the candidate concerns in §4. For each, look for a governing declaration, the mechanism that gives it effect and evidence of an observed result. Then work back from the implementation to find declarations the model has missed. Keep requirements, implementation choices and observations distinct.

Perform bottom-up Architectural Dimensional Analysis (ADA) of the normative profile and governing standard. Identify redundant concerns, derived variables, compound concerns, and independent dimensions.

### 8.1 Source baseline — placeholder

| Source | Revision / identity | Status |
|---|---|---|
| Governing PGC standard | TBD | Pending inspection |
| local_unsigned PNP normative artifact | TBD | Pending retrieval |
| Applicable artifact metamodel | TBD | Pending inspection |
| Reference implementation and enforcement evidence | TBD | Pending inspection |

The earlier GitHub search for `local_unsigned` returned no matches. No actual profile inventory or dimension count has been verified.

**Local source update.** The table records the initial search status. The profile has since been located in the sibling repository at `pgc-ri2-platforms/platforms/local_unsigned/registry/platform-policy/PLATFORM_PROFILE/PPNP_LOCAL_UNSIGNED.yaml`. Its declaration cites standard revision `06749db`. The platform examples in §8.5 come from the same registry. Pin the source revisions and complete the declaration accounting before reporting a dimension count.

### 8.2 Architectural Dimension Register — template

| Dimension ID | Concern | Normative source | Value domain | PNP restriction | Independence justification | Cross-dimensional constraints | Enforcement mechanism |
|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

### 8.3 Normative declaration accounting — placeholder

For every normative declaration, record its source and classify it as a dimension definition, value-domain definition, unary restriction, cross-dimensional constraint, transition constraint, derived declaration, or unresolved item. Preserve provenance and do not silently discard unmapped declarations.

| Declaration ID | Source | Classification | Dimension(s) | Formal expression | Resolution |
|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD |

### 8.4 Results — placeholder

- Ambient platform dimension count: TBD.
- Variable coordinates in local_unsigned: TBD.
- Fixed coordinates: TBD.
- Cross-dimensional constraints: TBD.
- Derived or redundant coordinates: TBD.
- Unmapped normative declarations: TBD.
- Independence and completeness findings: TBD.

**Open issue [GAP-06]:** Complete the empirical inventory, validate it against the normative sources, and establish whether the resulting decomposition is sufficient and non-redundant.

### 8.5 Preliminary mapping to RI-2

The mapping distinguishes a **view of the system** from **ownership of its parts**. In [RI-2's two views of composition](2a_design_systems_subsystems_and_federations.md#2-two-views-one-set-of-domains), stakeholders group domains into subsystems. Governance assigns each atomic workflow to one subdomain and each subdomain to one domain. A federation governs interactions among peer domains. The platform supplies the common capabilities and constraints under which they interact.

This paper uses *Atom* as shorthand. The [RI-2 vocabulary](1b_design_terms.md) calls a Domain Atom an *atomic workflow* and the eight operations in §7 *state workflows*. The [subdomain](2b_design_domains_and_subdomains.md) owns record types and bounds a transaction. An [atomic workflow](3a_design_atomic_workflows.md) owns the business decision to make a particular change. Two workflows may therefore act on the same record while owning distinct decisions.

The platform profile (`PPNP` in RI-2) selects the conditions under which the platform operates. To describe the resulting platform, read the profile together with the behavior and binding declarations it governs. For example, the `local_unsigned` profile specifies evidence retention. The platform behavior artifact `PBEV_LOCAL_UNSIGNED` describes the event envelope, including references to the snapshot, workflow and run. A platform binding such as `PERB_MUTATE_EXTERNAL` identifies the component that realizes a declared external effect.

**A binding example.** Consider the Mail domain's `web_mail_client::DBWF_SEND_NOTICE` workflow. Its ingress, `DBTI_SEND_NOTICE`, restricts the command path to `web_contacts` and names the governing authority for the service path. The send step calls the contract `DBCC_SEND_NOTICE`. The capability `DBCS_SEND_NOTICE` realizes that contract, and its binding `DERB_SEND_NOTICE` identifies the component, its check record and the mailbox placement.

The distinction becomes visible when the workflow cannot obtain an address. The component's check record still exists, yet the run can end with `no_address` before the send step. A reviewer needs evidence of the path actually taken to distinguish that outcome from `notice_sent`. This gives the Engagement Model a concrete test case.

### 8.6 Interpreting a mismatch

| Finding | Question to resolve before revising the model |
|---|---|
| The model distinguishes two concerns that RI-2 combines. | Could another valid design vary one while holding the other fixed? |
| RI-2 contains a declaration with no counterpart in the model. | Does it express a missing concern, a restriction on an existing concern, or a local implementation choice? |
| The model requires a relationship that the inventory does not show. | Is the relationship implicit, outside the inspected scope, absent from RI-2, or unnecessary under the stated assumptions? |

For example, a single profile might always use the same identity mechanism. That observation alone cannot establish whether the platform permits a choice. Compare the governing standard with a second profile that varies the mechanism, then check whether the same distinction survives a different implementation.

## 9. Implications for broader PGC research

| Research area | Potential consequence |
|---|---|
| Architecture | Formal basis for Separation of Concerns |
| Specification | Typed n-dimensional representation of business requirements |
| Governance | Constraint evaluation over capability combinations |
| Construction | Deterministic validation of specification admissibility |
| Transformation | Governed changes to admissible capability space |
| Conformance | Systematic testing of prohibited combinations |
| Scalability | Analysis of independent capabilities and interactions |
| SLM training | Structured, dimension-aligned representations of PGC artifacts |

The earlier capability matrix may acquire a rigorous interpretation: columns represent independently defined architectural dimensions or typed encodings; rows represent declared capability configurations. Execution trajectories may be represented by sequences of such configurations, subject to the operational-state distinction in GAP-01. This gives a PGC-specific SLM a semantically structured representation rather than merely serialized JSON. The SLM proposes; deterministic governance and construction retain authority.

**Open issue [GAP-07]:** Define typed matrix encodings, relational constraints, and trace representations. Evaluate whether these representations improve modeling and learning; do not assume empirical benefits before testing.

## 10. Revised foundational proposition

> A software system can be modeled as an n-dimensional capability space whose dimensions represent semantically independent architectural concerns. Normative policy defines the admissible subspace through constraints on individual dimensions and their permissible compositions. Behavior specifies authorized execution paths within that subspace. Canonical Domain Atoms own mutually exclusive business capability regions and governed entity-attribute state. Explicitly authorized interactions compose these independently owned capabilities. Construction establishes the admissibility and closure of the specification; execution realizes its declared behavior without departing from its normative boundaries.

**Proposed extension.** The Semantic Model defines the permissions a capability inherits. The Kinetic Model describes the paths it may take. The Engagement Model connects those paths to actors, implementations and evidence obligations. Together they let a reviewer ask three distinct questions about a run. Was it authorized? How was it carried out? What evidence supports those answers?

## 11. Next research step

Separate the general question from its first measurement. For the general model, seek a reproducible way to derive the independent concerns of any stated platform scope. For the first measurement, use the following plan.

Do not assign n theoretically. Derive it empirically from local_unsigned and its governing standard. The immediate deliverable is the Architectural Dimension Register, supported by complete normative declaration accounting and independence tests.

If every normative declaration can be accounted for as a dimension, a restriction, a composition or transition constraint, or an explicitly justified derived declaration, the model will have a concrete basis for further formalization. This is a research objective, not an established result.

Report the resulting count with its scope, source revisions and assumptions. A dimension fixed or absent in `local_unsigned` may still be present in the governing vocabulary. Repeat the analysis on a contrasting profile and, when available, an independently designed implementation. Record which distinctions survive and which depend on the chosen platform. A universal value of $n$ remains an open question.

**Open issue [GAP-09]** Apply the same admission tests to contrasting designs. Determine whether apparently different dimensions express independent concerns, alternative decompositions or implementation choices.

## Appendix A. Outstanding work register

| Gap | Required work | Status |
|---|---|---|
| GAP-01 | Capability coordinates versus operational state and trajectories | Open |
| GAP-02 | Empirical dimension inventory and granularity | Open |
| GAP-03 | Independence, minimality and equivalence tests | Open |
| GAP-04 | Profile freedom and hierarchical refinement | Open |
| GAP-05 | State Atom mapping and snapshot authority boundary | Open |
| GAP-06 | Normative accounting and empirical validation | Open |
| GAP-07 | Matrix encoding and SLM evaluation | Open |
| GAP-08 | Define security, runtime and evidentiary bindings and test them against an actual workflow | Open |
| GAP-09 | Separate general PGC concerns from profile and implementation choices through comparative tests | Open |
| FIG-01 | Illustrative capability-space projection | Pending |

