# Domain Atom (DA): Definitions and Design Rules

## 1. Purpose

A **Domain Atom (DA)** is the smallest independently governed unit of business behavior in a domain.

A DA expresses one elemental business capability through one domain behavior workflow (`DBWF`). It provides a stable unit for defining, designing, constructing, admitting, executing, inspecting, changing, and retiring that capability.

DAs compose a subdomain's behavior. Subdomains compose a domain. Domains compose a federation. A DA owns behavior. Its subdomain owns the state it changes.

The DA model is intended to preserve business meaning and governance across the full software lifecycle. It is not a prescription for how a DA must be implemented internally.

## 2. Core definitions

### 2.1 Domain Behavior Workflow (`DBWF`)

A `DBWF` is the explicit workflow that expresses the intended business behavior of one DA.

It is the primary means by which a forward-deployed business analyst communicates an elemental business capability to the software analyst and, ultimately, to the construction process.

The workflow retains its identity through design, construction, execution, evidence, change, and retirement.

### 2.2 Domain Atom (`DA`)

A DA is the governed business capability represented by exactly one `DBWF`.

A DA is atomic in the business and governance sense: it cannot be divided into independently governed business capabilities without changing or losing the elemental intent it represents.

This does **not** prohibit internal technical decomposition, parallel execution, asynchronous processing, or implementation through multiple lower-level components. Those are implementation choices and do not create additional business atoms by themselves.

The analogy to a function in functional programming is useful only at the level of encapsulation and composability. A DA is not necessarily a pure function: it may read or change state, emit events, produce evidence, and cause governed side effects.

### 2.3 State Atom (`SA`)

An SA is one record of a record type its subdomain declares. Its identity is independent of storage.

A DA owns no SA. Its subdomain owns the record types. A DA declares the record types it reads (`reads`) and the transitions it takes (`affects`). Paper 03 specifies subdomains and SAs.

### 2.4 External Actor (`AC`)

An `AC` is an external actor that may initiate or invoke a DA when authorized.

An AC is not part of the DA. It may represent a human or a machine-based actor, subject to the identity and authorization semantics defined by PGC.

The AC that initiates an action, the DA that performs the business behavior, and the policy or authority that permits the action are distinct concepts and must remain distinguishable in execution evidence.

### 2.5 Bindings (`RB`)

Two bindings sit outside the DA:

- The component binding (`DERB`) names the component code that realizes a capability.
- The placement binding names where the DA's runs execute. It arrives with federation.

The snapshot seals both. Changing a binding never changes the DA's meaning or authority.

## 3. DA declaration

A DA is centered on one workflow and its declared business intent. Its declaration uses the PGC kinds defined by the applicable PGC specifications.

Conceptually, the DA declaration has this structure:

```text
<WF, EV | CC, CT, CS | TI, TE>
```

Where:

- `WF` — the single domain behavior workflow (`DBWF`) defining the DA. Its `intent` section holds the operation, inputs, reads and changes.
- `EV` — the event contract associated with the workflow.
- `CC`, `CT`, `CS` — capability contracts (one or more), transforms (zero or more) and side effects (zero or more). They serve this DA alone.
- `TI` — the logical input transport contract.
- `TE` — the logical output transport contract.

`AC` and `RB` are external to this tuple. They participate through explicit invocation, authorization, composition, and runtime-binding rules; they are not intrinsic parts of the DA.

This tuple is a conceptual declaration shape, not a substitute for the exact syntax and cardinality rules established by the relevant PGC standards.

## 4. Workflow identity and composition

1. Every DA has exactly one defining `DBWF`.
2. Every DA expresses one primary elemental business intent.
3. A workflow that represents multiple independently governable business capabilities must be decomposed into multiple DAs.
4. Every DA belongs to exactly one subdomain. A subdomain belongs to exactly one domain.
5. Moving a DA between subdomains changes no identity. The subdomain is a field, not part of the identity.
6. A DA is reused by copying it into another subdomain. The copy passes that domain's admission, under that domain's policy.
7. Reuse does not transfer authority from one composition to another.

A workflow may be decomposed internally for implementation or execution. Such decomposition must preserve the identity and externally observable contract of the DA. It does not automatically create new DAs.

## 5. Invocation and activation

A DA may be activated through either of two declared paths.

### 5.1 Direct invocation

An AC directly invokes a DA through a command or equivalent request.

The invocation must establish:

- the identity of the initiating AC;
- the requested DA and business action;
- the applicable authorization basis;
- the relevant composition and policy version; and
- the resulting authorization decision.

Authentication establishes who or what the AC is. Authorization determines whether that AC may request the specified action under the applicable policy.

### 5.2 Event-driven activation

A DA may also be activated when it receives an event published by another DA in the governed runtime composition.

The composition must explicitly declare and admit the relevant event publication and subscription relationship. A DA may process only the event types and sources permitted by its admitted subscription contract.

An event reports that something happened. It is not a command, does not itself grant authority, and must not be used as a disguised command.

Event-driven activation does not remove the need to authorize the resulting business action. The receiving DA must establish its own authority to perform that action under the applicable policy or an explicitly declared delegation.

## 6. Authorization and audit

The authorization model must avoid **ambient authority**: a DA must not gain permission merely because it can receive an event, can address another component, shares a runtime, or is present in a composition.

The governing composition must make the applicable authority explicit and inspectable. At execution, the system must be able to determine why the requested business action was permitted and identify the authority basis used.

Three questions must remain separate:

1. **Who initiated the action?** — the initiating AC, where there is one.
2. **Who may receive the trigger?** — the DA's admitted event-subscription permission, where activation is event-driven.
3. **What authorizes the business action?** — the applicable policy or explicitly declared delegation evaluated for that action.

For a direct invocation, authorization must cover the initiating AC and the requested action.

For event-driven activation, admission-time authorization establishes which DA may receive and process which event. Execution-time authorization establishes whether that DA may perform the resulting business action in the current circumstances. The event producer, event itself, subscription, or causal history does not independently confer that authority.

An automated action may be authorized by an explicitly bound standing policy even when no human AC initiated that particular downstream action. Where authority is delegated, the delegation must be explicit, scoped, and verifiable.

Every consequential authorization decision must produce inspectable evidence sufficient to identify:

- the executing DA and execution instance;
- the initiating AC and initiating command, if any;
- the triggering event and producer, if event-driven;
- the authority basis, including policy or delegation identifier and version;
- the governing composition or snapshot;
- the evaluated subject and business action;
- the authorization decision; and
- the causal references needed to connect the execution to its trigger.

The evidence must distinguish the initiating actor, the executing DA, and the authority that permitted the action. These roles must not be collapsed into one identity.

**Invariant:** No business action executes merely because an event arrived. Every consequential action executes under explicit authority, and the authorization basis is independently inspectable.

## 7. Events and commands

Commands and events have different semantics.

| Aspect | Command | Event |
|---|---|---|
| Meaning | Requests that an action be performed | Reports that something happened |
| Typical origin | AC or authorized external initiator | A DA that performed or observed the reported occurrence |
| Target | A particular DA or declared endpoint | One or more admitted subscribers |
| Effect | May cause the receiving DA to perform an action if authorized | May activate subscribed workflows; does not itself authorize their business actions |
| Decision | Accepted, refused, or deferred under the applicable contract | Received, rejected, or processed under the subscription and event contract |

Event envelopes may use a domain-neutral technical structure. Event types and payloads, however, carry domain-specific meaning and must be declared accordingly.

An event subscription is an authorization to receive and process a defined class of events within a composition. It is not blanket authorization to perform every business action that might follow from those events.

## 8. State ownership and access

- One subdomain owns each record type.
- One DA owns each lifecycle transition. That DA belongs to the record type's subdomain.
- A DA writes only its own subdomain's record types. A run commits inside one subdomain.
- Every read is declared. Reads across subdomains show as dependencies.
- Across domains, a DA reads only its subdomain's projections.

The evidence of a transition names the owning DA and the run.

The SA defines the state structure and semantics. `TI` and `TE` define logical input and output transport contracts. They must not be treated as substitutes for SA definitions.

The physical database, file, message broker, memory layout, or other storage and transport mechanisms are implementation details governed by the relevant platform contracts.

## 9. Concurrency and execution

A DA is a business and governance unit, not a single execution thread or a globally locked process.

The same DA declaration may support multiple concurrent execution instances. Its implementation may use parallelism, asynchronous processing, queues, workers, or GPU execution where the declared behavior and constraints permit.

Concurrency controls must preserve the DA's business invariants. Where state conflicts are possible, the applicable contracts must define the required consistency, serialization, locking, or conflict-resolution behavior.

A global workflow lock should not be assumed as the default. Locking must be scoped to the state and invariant that require protection. Deadlock prevention and recovery belong to the execution and platform design, subject to declared constraints.

Operational controls such as enabled, disabled, restricted rollout, or test-only execution are composition or deployment controls. They do not alter the intrinsic identity of the DA and do not replace authorization.

## 10. Cross-DA coordination

A single DA is responsible for the atomic business behavior it declares. A composition of DAs may coordinate a larger business process.

The composition must declare the coordination semantics needed across DA boundaries, including where applicable:

- event delivery guarantees;
- duplicate detection and idempotency;
- ordering requirements;
- retries and retry limits;
- timeouts;
- refusal and deferral handling;
- compensation; and
- completion or closure conditions.

Do not assume that a multi-DA composition has one global transaction. Cross-DA coordination may be eventually consistent where the business contract permits it.

Compensation is a new governed action with its own authority and evidence. It does not erase or rewrite the historical event or evidence for the action being compensated.

## 11. Snapshot and admission

The snapshot seals the admitted composition required for governed execution.

As applicable, this includes:

- the participating DAs and their identities;
- each DA's workflow and declared contracts;
- state ownership and access relationships;
- event publication and subscription relationships;
- policy and authorization bindings;
- explicit delegations;
- coordination and consistency rules;
- applicable runtime bindings (`RB`); and
- the other admission evidence required by PGC.

Admission must establish that the composition is complete and internally consistent under the governing protocol.

The snapshot carries the admitted authority. Runtime execution realizes that authority; it must not silently amend it. A change to the composition, policy, subscription, delegation, or binding requires the applicable governed change and admission process.

Global addressability does not confer global authority.

## 12. Lifecycle

The DA retains one identity across its governed lifecycle:

1. **Define** — establish the elemental business intent and workflow.
2. **Design** — specify behavior, state dependencies, events, contracts, and constraints.
3. **Construct** — create the implementation from the admitted specification.
4. **Admit** — verify that the DA and its composition satisfy the governing requirements.
5. **Execute** — perform the declared behavior under the authority sealed in the snapshot.
6. **Inspect** — examine execution, authorization, state-transition, and outcome evidence.
7. **Change** — evolve the DA through governed transformation while preserving traceability.
8. **Retire** — close the DA through an explicit lifecycle transition, preserving required historical evidence.

A DA's identity must not be silently reassigned to a materially different business capability. A change that alters its elemental intent may require a new DA identity and an explicit migration or replacement relationship.

## 13. Design invariants

The following invariants summarize the model:

- **DA-01 — One workflow:** Every DA has exactly one defining `DBWF`.
- **DA-02 — One elemental intent:** Every DA represents one independently governable business capability.
- **DA-03 — Stable identity:** The DA retains its identity across its lifecycle unless a governed replacement is declared.
- **DA-04 — Composition:** DAs compose subdomains, subdomains compose domains, domains compose federations. Each member has one parent.
- **DA-05 — External actors:** ACs are external to DAs and invoke them only under explicit authorization.
- **DA-06 — External runtime binding:** RB is external to the DA and is supplied through governed composition and placement.
- **DA-07 — Declared activation:** Direct and event-driven activation paths are explicitly declared.
- **DA-08 — Events confer no authority:** An event is a report of occurrence, not a grant of authority or a disguised command.
- **DA-09 — Explicit action authority:** Every consequential business action has an explicit, inspectable authorization basis.
- **DA-10 — No ambient authority:** Presence, reachability, subscription, or causal history alone does not grant permission.
- **DA-11 — Auditable causality:** Evidence distinguishes initiating actor, triggering event, executing DA, and authorizing policy or delegation.
- **DA-12 — State ownership:** One subdomain owns each record type. One DA owns each transition.
- **DA-13 — Declared state access:** Every read is declared and admitted.
- **DA-14 — Transport/state separation:** TI and TE are transport contracts; SA defines state.
- **DA-15 — Concurrency preserves invariants:** Parallel and asynchronous execution must preserve declared business and state invariants.
- **DA-16 — Coordination is explicit:** Cross-DA delivery, retries, ordering, deferral, compensation, and completion semantics are declared where applicable.
- **DA-17 — Snapshot seals composition:** The snapshot seals the admitted DAs, contracts, state relationships, event subscriptions, authority bindings, coordination rules, and runtime bindings.
- **DA-18 — Runtime cannot amend authority:** Runtime execution cannot silently change the authority or composition sealed in the snapshot.

## 14. Validation sequence

The model should be tested before changing the PGC-RI2 implementation or normative standards.

A practical sequence is:

1. **`crypto_wallet`** — cut into an identity subdomain and a wallet subdomain, to test subdomain ownership, declared reads and references.
2. **`web_mail` or `book_library`** — test event activation: one DA's event starts another DA.
3. **Cross-domain reuse** — reuse a DA in more than one composition and verify that policy, authorization, state access, event subscriptions, and runtime bindings remain composition-specific.
4. **NHCOS newborn slice** — test whether the model handles real multi-domain dependencies, actor authorization, policy-authorized automation, event-driven activation, and auditable consequences.

The experiment should preserve existing PGC-RI2 guarantees, including lifecycle discipline, relationship and cardinality constraints, uniqueness, all-or-nothing changes where required, identity, and evidence.

### Acceptance criteria

The model is ready for implementation consideration only when:

- all cross-workflow dependencies are declared;
- cross-DA state access is limited and explicit;
- every consequential action has an inspectable authority basis;
- event subscription is not confused with action authorization;
- policy binding is explicit for each composition;
- snapshot admission seals the complete composition and its authority;
- execution evidence supports deterministic reconstruction of authorization and causality; and
- no existing PGC-RI2 invariant or guarantee is weakened.

RI-2 implements the DA model in slices (the roadmap (`../doc/ROADMAP.md`, §5)). The standard changes once the declarations settle.

## 15. Nuances for resolution

### 15.1 WF_ absorbs IN_

Each IN_ pairs with exactly one WF_. Both come from the same ledger answer, and each repeats the
other's envelope, governance and provenance. The WF_ adds only a reference to its IN_. The IN_
therefore carries no identity or lifecycle of its own, and the WF_ absorbs it as a section.

**Design rule:** Every Domain Atom has exactly one WF_. The WF_ holds the atom's intent and its
behavior, and no separate IN_ artifact exists.

The WF_ is the artifact, and `intent` is a required section inside it. The Domain Atom keeps its
identity, construction, execution, evidence, change and retirement anchored in the WF_. The EV_
stays a separate artifact and declares the event contract through which the workflow announces
its outcomes.

### 15.2 The merged WF_

The `intent` section holds exactly the fields the IN_ declared today:

| Field | Required | What it holds |
|---|---|---|
| `operation` | Yes | The operation's name, as a word |
| `inputs` | Yes | Each input the caller supplies, in the field language. An optional input states `when_empty`, the value a run takes when the entry is empty |
| `affects` | No | Each object type or link type the operation changes. An object type names its change of state by `to`. A link type says whether the operation `adds` or `ends` it. The runtime grants a run exactly these changes, and commits the whole set as one atomic change |
| `works_out` | No | The computation the operation runs before it changes anything: `from`, the inputs it reads, and `gives`, the fields it works out |

The WF_ also names its `ingress` and `egress`. The behavior fields stay as they are: `outcomes`,
`steps` and `announces`. One `provenance`
block lists every ledger answer behind the intent and the behavior. In the example below, the
IN_ cited O-1 and C-2 and the WF_ cited only O-1, so the merged block cites both.

Example, the merged WF_ of a crypto wallet's create-wallet atom:

```yaml
envelope:
  identity: crypto_wallet::DBWF_CREATE_WALLET
  kind: workflow
  governance:
    authority: platform::PPAU_DOMAINS
    governed_by:
      - crypto_wallet::DPNP_CRYPTO_WALLET
    proposed_by: domain_designer
    accepted_by: [crypto_wallet_domain_owner]
declaration:
  intent:
    operation: create_wallet
    inputs:
      participant: {required: true, holds: text}
      public_key: {required: true, holds: text}
      classification: {required: false, holds: text, when_empty: "DEFAULT"}
    affects:
      - {target: crypto_wallet::DPOT_WALLET, change: "created", to: active}
      - {target: crypto_wallet::DPLT_HOLDS, change: "gives the wallet to its participant", link: adds}
    works_out: {from: [public_key], gives: [address]}
  ingress: crypto_wallet::DBTI_CREATE_WALLET
  egress: crypto_wallet::DBTE_CREATE_WALLET
  outcomes: [wallet_created, refused_participant_not_recorded, refused_participant_not_accepted,
             refused_not_a_public_key, refused_address_already_used,
             refused_already_holds_a_wallet, refused]
  steps:
    - contract: crypto_wallet::DBCC_CHECK_CREATE_WALLET
      inputs:
        - {input: participant, from: request, field: participant}
        - {input: public_key, from: request, field: public_key}
        - {input: classification, from: request, field: classification}
      on:
        - {outcome: passed, next: crypto_wallet::DBCC_DERIVE_THE_ADDRESS}
        - {outcome: refused, next: {end: refused}}
    - contract: crypto_wallet::DBCC_DERIVE_THE_ADDRESS
      inputs:
        - {input: public_key, from: crypto_wallet::DBCC_CHECK_CREATE_WALLET, field: public_key}
      on:
        - {outcome: derived, next: crypto_wallet::DBCC_CREATE_WALLET}
        - {outcome: not_a_public_key, next: {end: refused_not_a_public_key}}
    - contract: crypto_wallet::DBCC_CREATE_WALLET
      inputs:
        - {input: participant, from: request, field: participant}
        - {input: public_key, from: request, field: public_key}
        - {input: classification, from: request, field: classification}
        - {input: address, from: crypto_wallet::DBCC_DERIVE_THE_ADDRESS, field: address}
      on:
        - {outcome: wallet_created, next: {end: wallet_created}}
        - {outcome: refused_participant_not_recorded, next: {end: refused_participant_not_recorded}}
        - {outcome: refused_participant_not_accepted, next: {end: refused_participant_not_accepted}}
        - {outcome: refused_address_already_used, next: {end: refused_address_already_used}}
        - {outcome: refused_already_holds_a_wallet, next: {end: refused_already_holds_a_wallet}}
  announces: [crypto_wallet::DBEV_WALLET_CREATED]
  provenance:
    ledger: crypto_wallet::DOMAIN_LEDGER_CRYPTO_WALLET
    answers:
      - {question: O-1, digest: 1e3a645412e64dc16e85338d0a065c493ac04da6adcab53d47badbb135449693}
      - {question: C-2, digest: 3396f049895b9dbf2d8863be385ba6496ddc29c54e5a9f56922c540fda05cc84}
```

### 15.3 What changes with the merge

- **The workflow kind contract takes over the intent rules.** It keeps them under their names:
  - **K1:** an intent that changes something takes only what it changes.
  - **K2:** every change of state is a declared transition.
  - **K4:** an optional input states its value when empty.
- **A step input from `request` names a field of the workflow's own `intent.inputs`** (EX-7).
- **The naming rule moves into the WF_.** `DBWF_<NAME>` names `DBTI_<NAME>` and `DBTE_<NAME>`,
  and first steps through `DBCC_CHECK_<NAME>`.
- **The WF_ names its TI_ and its TE_.** Today each TI_ and TE_ names the IN_. After the merge,
  the reference runs from the WF_, because an operational artifact may refer to a contractual one
  and a contractual one may not refer back. A reader then finds a whole atom from its WF_.
- **The runtime reads `affects` from the WF_** to grant a run its changes.
- **The platform drops the intent kind:** its kind contract, its vocabulary entry and its `DBIN`
  code.

### 15.4 Open points

1. **Where `inputs` lives.** Settled: the WF_ intent holds the input schema once. TI_ maps each
   activation path onto it (paper 05).
2. **A business statement.** The intent holds no plain-language statement of purpose, because
   the ledger asks for none today. Adding a `statement` field needs a ledger question to answer
   it.
3. **One name for one thing.** The runtime also uses "intent" for its side-effect journal,
   `intents_and_receipts`. The journal takes a new name, so "intent" names only the WF_ section.

## 16. Resolved definition of Domain Atom

A Domain Atom (DA) is one independently governed business capability. One workflow (`WF_`) defines it. The workflow's identity is the DA's identity.

The workflow names every member:

| Member | How many |
|---|---|
| `TI_` transport ingress | 1 |
| `TE_` transport egress | 1 |
| `EV_` event contract | 1. Each successful run emits exactly one instance (D-77) |
| `CC_` capability contract | 1 or more |
| `CT_` capability transform | 0 or more |
| `CS_` capability side effect | 0 or more |

The members serve this DA alone.

An Actor's command or another DA's event activates the DA. Its `TI_` declares each path and who authorizes the action. The DA owns behavior, not state. It changes only its subdomain's record types, through the transitions it owns.

Actors (`AC_`) and bindings (`RB_`) sit outside the DA.
