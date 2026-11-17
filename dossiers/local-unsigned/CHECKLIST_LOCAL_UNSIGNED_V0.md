# CHECKLIST_LOCAL_UNSIGNED_V0

identity: `platform::CHECKLIST_LOCAL_UNSIGNED_V0`

This checklist defines a local unsigned platform: one machine, no signing key, evidence stored
locally. A platform designer owns it and edits it. Every
decision about the platform is one item below, and every possible answer is on the list, chosen or
not. A machine reads this checklist and generates two seeds: one for the platform policy lane and
one for the platform behavior lane. Nobody edits a seed. A person edits this checklist, and the
machine generates the seeds again.

## How to read an item

Each item has a heading, one line of facts, and its answers:

```text
### A-7 · What does a checking party accept as the trust root?
`one` · seeds `PPNP` · traces `6a` §7, EV-10
- [x] one operator key
- [ ] quorum of keys
```

| Mark | Meaning |
|---|---|
| `one` | Choose exactly one answer |
| `any` | Choose any number of answers, including none |
| `value` | Write a value after the colon |
| `open` | List a need this checklist does not offer, or write `none` |
| `[x]` | Chosen |
| `[ ]` | Not chosen. It stays on the list, so one edit can choose it |
| `[?]` | Undecided |
| seeds | The artifact kind the answer produces. A `PP` code goes to the policy seed, and a `PB` code to the behavior seed |
| configuration | A deployment setting. It never changes what the platform determines, and it stays out of the snapshot. It seeds no kind: it goes to the deployment file instead |
| requires | The items this item depends on |
| traces | Where the item comes from: a part of the standard, a requirement, or `industry` for production practice that an expert must confirm |

## Rules

1. Every item stays on the list, answered or not. Every answer stays on the list, chosen or not.
2. A `one` item has exactly one `[x]`. While it is undecided, it has only `[?]` marks.
3. The machine refuses to generate seeds when a `one` item has two `[x]`, when an item names a
   `requires` that does not exist, when one item seeds kinds of two lanes, or when a
   configuration item names a kind.
4. The same checklist always generates the same seeds.
5. A change to an item's question or to its list of answers makes a new version of this checklist.

## A. Platform policy — the profile

### A-1 · Which facilities does the platform use?

`any` · seeds `PPNP` · traces `6a` §3.2

- [ ] interaction boundary
- [x] inspection read surface
- [x] transformation
- [ ] federation

### A-2 · Which artifact kinds are admissible?

`any` · seeds `PPKV` · traces `6a` §7, KV-9

- [x] `PPNP` platform profile
- [x] `PPEP` environment profile
- [x] `PPKV` kind vocabulary
- [x] `PPEC` record field classification
- [x] `PPAD` admissibility table
- [x] `PPCN` constitution
- [x] `PPIV` invariant
- [x] `PBPL` placement
- [x] `PBSC` scheduling
- [x] `PBST` state and storage
- [x] `PBRC` recovery
- [x] `PBCT` platform capability transform
- [x] `PBCS` platform capability side effect
- [x] `PBEF` external effects
- [x] `PBBD` interaction binding
- [x] `PBRO` read operation
- [x] `PBEV` evidence
- [x] `PBBG` budget
- [x] `PBUP` change and versioning
- [x] `DBAC` actor
- [x] `DBIN` intent
- [x] `DBWF` workflow
- [x] `DBCC` capability contract
- [x] `DBCT` capability transform
- [x] `DBEV` event
- [x] `DBRB` runtime binding
- [x] `DBTI` transport ingress
- [x] `DBTE` transport egress
- [?] domain policy codes, not yet fixed

### A-3 · Which outcomes may a contract declare?

`any` · seeds `PPNP` · traces `6a` §7

- [x] succeeded
- [x] refused
- [x] not applicable
- [x] failed

### A-4 · Which result classes does the interaction boundary return?

`any` · seeds `PPNP` · traces `6a` §7, `5a`

- [ ] accepted
- [ ] refused
- [ ] invalid
- [ ] unavailable

> No interaction boundary is selected (A-1), so no result class is returned.

### A-5 · Which projections does a snapshot carry?

`any` · seeds `PPNP` · traces `6a` §7, `4b`

- [x] canonical form
- [x] kind index
- [x] identity index
- [x] store index
- [ ] execution plan
- [ ] boundary table
- [ ] read surface
- [ ] closure table

### A-6 · How are namespaces formed, and is the set closed?

`one` · seeds `PPNP` · traces `6a` §7, ID-12

- [x] `<namespace>::<IDENTITY>`, closed set
- [ ] `<namespace>::<IDENTITY>`, open set

### A-7 · What does a checking party accept as the trust root?

`one` · seeds `PPNP` · traces `6a` §7, EV-10

- [x] none: evidence is self-asserted
- [ ] one operator key
- [ ] separate builder and operator keys
- [ ] quorum of keys
- [ ] hardware-backed key

> Integrity is recomputed from constituent bytes at acceptance. A checking party that needs more than self-assertion is not served by this platform.

### A-8 · How long is evidence retained?

`value` · seeds `PPNP` · traces `6a` §7

- days: indefinite

> Evidence is written into the sealed snapshot and into per-run traces, and nothing removes either.

### A-9 · How open is the read surface?

`one` · seeds `PPNP` · traces `6a` §7, `5b` §11

- [x] operator only
- [ ] named caller classes
- [ ] all callers

> Reads are issued by an operator tool on the same host. There is no caller class to admit.

### A-10 · Are reads attributed to their caller?

`one` · seeds `PPNP` · traces `6a` §7

- [ ] yes
- [x] no

### A-11 · How is the read surface reached when no interaction boundary is selected?

`one` · seeds `PPNP` · traces `6a` §7, `5b` §2.1

- [ ] not applicable
- [ ] declared local port
- [ ] declared inspection binding
- [x] a local read tool on the same host

### A-12 · Below what sufficiency does realization refuse?

`any` · seeds `PPNP` · traces `6a` §7, `4d`

- [x] every outcome routed
- [x] every workflow reaches a terminal state
- [x] every reference closed
- [x] every side effect names its state
- [x] every effect ordering declared

> One rule underlies all five: every fact construction needs is fixed by a declaration, never supplied at build time.

### A-13 · Is each interaction-form element a governed artifact?

`one` · seeds `PPNP` · traces `6a` §7, `5a`

- [ ] yes
- [ ] no
- [x] not applicable

### A-14 · Is each external protocol binding a governed artifact?

`one` · seeds `PPNP` · traces `6a` §7, `5a`

- [ ] yes
- [ ] no
- [x] not applicable

### A-15 · What discharges the genesis claim?

`any` · seeds `PPNP` · traces `6a` §7, `7b` §9

- [ ] signed manifest verified by every node
- [ ] independent rebuild reproduces the identity
- [ ] checker re-derives the closure
- [x] integrity recomputed from constituent bytes at acceptance
- [x] composition conformance rules pass

> Externality is pending a second acceptor. A profile change needs the platform architect and a domain-side party, and today one person holds both roles.

### A-16 · Which conformance claims does the profile support?

`any` · seeds `PPNP` · traces NP-8

- [x] `SNAPSHOT_IMMUTABILITY`
- [x] `DETERMINISTIC_EXECUTION`
- [x] `COMPILED_INVOCATION_RESOLUTION`

### A-17 · Which profile does this profile derive from?

`value` · seeds `PPNP` · traces `6a` §10

- profile: none

### A-18 · Which domains are required, and which excluded?

`any` · seeds `PPNP` · traces `6a` §8

- required:
  - [x] platform
  - [x] inspection
  - [ ] transformation
  - [ ] conformance
- excluded:
  - [ ] platform
  - [ ] inspection
  - [ ] transformation
  - [ ] conformance

> Transformation is declared but not required. The conformance domain arrives in slice 2.

### A-19 · How are record fields classified?

`one` · seeds `PPEC` · traces EV-5

- [x] the determination contract's default classification
- [ ] extension

### A-20 · Which sources may supply a value in each role?

`one` · seeds `PPAD` · traces Principle 5, AI-2

- [x] the default admissibility table
- [ ] extension

### A-21 · What happens to a transition that a realization could apply partly?

`one` · seeds `PPNP` · traces SM-7a

- [x] never resumed after partial application
- [ ] resumed under declared resulting state

### A-22 · Which constitutions and invariants apply?

`any` · seeds `PPCN, PPIV` · traces `6a` §5

- [?] waits on the platform invariant library

### A-23 · Does the platform need a rule the library does not offer?

`open` · seeds `PPCN, PPIV` · traces `6a` §3, §5

- none

## B. Platform policy — the environment

### B-1 · Which environment does the profile describe?

`one` · seeds `PPEP` · traces `6b` §9

- [x] single node
- [ ] single node, multi-worker
- [ ] multi-node federated
- [ ] edge

> One machine, unsigned, locally stored.

### B-2 · What must be reachable before execution begins?

`any` · seeds `PPEP` · traces `6b` §3 availability

- [x] the snapshot
- [x] the evidence store
- [ ] the coordinator

### B-3 · What happens to work when a worker is lost?

`one` · seeds `PPEP` · traces `6b` §3 availability, SM-7a

- [x] refuse the run
- [ ] re-dispatch work not yet begun

> A single worker has no peer to take its work.

### B-4 · Which placement rules hold?

`any` · seeds `PPEP` · traces `6b` §3 placement

- [ ] signing key held by no executing node
- [ ] only the boundary node reachable from outside
- [ ] evidence store held by no executing node

> No signing key exists, and nothing is reachable from outside.

### B-5 · Which resource bounds apply?

`value` · seeds `PPEP` · traces `6b` §3 resource

- bounds: none

### B-6 · Which deadlines apply?

`value` · seeds `PPEP` · traces `6b` §3 timing

- deadlines: none

### B-7 · Which isolation mechanisms are required?

`any` · seeds `PPEP` · traces `6b` §3 isolation

- [ ] network segmentation
- [ ] encryption at rest
- [ ] isolation between tenants

### B-8 · Which failure model does the platform survive?

`one` · seeds `PPEP` · traces `6b` §3 failure mode

- [x] crash-stop
- [ ] crash-recovery
- [ ] crash-recovery with partitions

### B-9 · Which distribution constraints hold?

`any` · seeds `PPEP` · traces `6b` §8.3

- [ ] replication
- [ ] reachability
- [ ] bounded staleness
- [ ] agreement on current snapshot

> A single node has no distribution.

### B-10 · Which environmental facts does the platform declare as governed inputs?

`any` · seeds `PPEP` · traces `6b` §6

- [x] none
- [ ] region
- [ ] tier

### B-11 · Which systems does the environment exclude?

`open` · seeds `PPEP` · traces `6b` §9

- none

### B-12 · Which conformance claims does the environment profile support?

`any` · seeds `PPEP` · traces `6b` §9, NP-8, AI-12, SN-11

- [x] relocation changes no determination
- [ ] equivalence across environments

> Equivalence needs a second environment to compare against, so this profile does not claim it.

## C. Platform behavior

### C1. Placement and roles

#### C1-1 · Which node roles exist?

`any` · seeds `PBPL` · requires B-1 · traces `6b` §3 placement

- [ ] boundary
- [ ] coordinator
- [x] worker
- [x] evidence store
- [ ] signer

> Both roles run on the one machine.

#### C1-2 · Where does snapshot acceptance happen?

`one` · seeds `PBPL` · requires C1-1 · traces SN-8

- [x] every node accepts
- [ ] the coordinator accepts

#### C1-3 · How are executions assigned to workers?

`one` · seeds `PBPL` · requires C1-1 · traces industry

- [x] any worker
- [ ] pinned by domain
- [ ] pinned by conflict unit

#### C1-4 · What isolates one execution from another?

`one` · seeds `PBPL` · traces D7

- [ ] process
- [ ] container
- [x] Wasm instance per execution

#### C1-5 · Which substrate runs the nodes?

`one` · configuration · traces `6b` §10

- [x] none
- [ ] containers
- [ ] orchestrated cluster

#### C1-6 · How many nodes run each role?

`value` · configuration · traces Spine rule 7

- boundary: 0
- coordinator: 0
- worker: 1

### C2. Scheduling and concurrency

#### C2-1 · How are executions scheduled?

`one` · seeds `PBSC` · requires C1-1 · traces EX-4

- [x] serial, one worker
- [ ] parallel, several workers

#### C2-2 · What is the unit of ordering for governed state?

`one` · seeds `PBSC` · requires C2-1 · traces P18

- [x] whole store
- [ ] conflict unit

#### C2-3 · Are independent steps of one execution run concurrently?

`one` · seeds `PBSC` · traces `3a`

- [x] never
- [ ] where the workflow declares independence

### C3. State and storage

#### C3-1 · Which store classes does the platform offer?

`any` · seeds `PBST` · traces industry

- [x] mutable record
- [ ] append only log
- [x] registry

#### C3-2 · How many writers may a store have?

`one` · seeds `PBST` · requires C2-2 · traces industry

- [x] one writer
- [ ] one writer per partition
- [ ] one writer per conflict unit

#### C3-3 · How does one execution commit its writes?

`one` · seeds `PBST` · traces D8, SM-7a

- [ ] step by step
- [x] one transaction per execution

### C4. Recovery and durability

#### C4-1 · Is every execution recorded as a durable attempt?

`one` · seeds `PBRC` · requires B-8 · traces D8

- [ ] yes
- [x] no

#### C4-2 · What happens to an open attempt on restart?

`one` · seeds `PBRC` · requires C4-1 · traces D8

- [ ] resume
- [ ] discard
- [x] not applicable

### C5. Capability hosting

The capabilities a platform carries are derived, not chosen. Each answer in this checklist implies
the capabilities that deliver it: retaining evidence for a number of days implies an evidence-expiry
capability and a clock, and a store class implies its side effect. A declared mapping from answer to
capability, authored in the platform behavior lane, turns the answers into the capability set and
the reach of each capability. That set goes into the behavior seed as derived content, with its
provenance. After genesis, an inspection query compares the snapshot's capabilities with what this
checklist implies, and any difference is a finding.

#### C5-3 · Does the platform need a capability that no answer implies?

`open` · seeds `PBCT, PBCS` · traces `6a` §5

- none

### C6. External effects

#### C6-1 · Which external effects are allowed?

`any` · seeds `PBEF` · requires A-1 · traces D8

- [x] none
- [ ] observing
- [ ] mutating

#### C6-2 · How is a mutating effect governed?

`one` · seeds `PBEF` · requires C6-1 · traces P11

- [x] not allowed
- [ ] intent, receipt and reconcile

### C7. Interaction boundary

#### C7-1 · Which protocols bind to the boundary?

`any` · seeds `PBBD` · requires A-1 · traces `5a`, P21

- [ ] HTTP
- [ ] CLI
- [ ] MCP

> No interaction boundary is selected (A-1).

#### C7-2 · How are actor claims established?

`one` · seeds `PBBD` · requires A-1 · traces `5a`

- [ ] declared by caller
- [ ] verified credential at the adapter
- [x] not applicable

### C8. Inspection

The read operations a platform offers are derived the same way, from the read surface (A-9), the
projections (A-5) and the declared mapping. They are not chosen here.

#### C8-2 · Does each read declare its class?

`one` · seeds `PBRO` · requires A-9 · traces IN-4

- [x] read or query, declared per operation

### C9. Evidence mechanics

#### C9-1 · Where does evidence live?

`one` · seeds `PBEV` · requires B-4 · traces `6b` §3 placement

- [x] per node
- [ ] a shared store held by no executing node

#### C9-2 · How is the evidence log protected against alteration?

`one` · seeds `PBEV` · requires A-7 · traces P19

- [x] none
- [ ] hash chain
- [ ] hash chain with signed checkpoints

### C10. Budgets

#### C10-1 · Does each capability carry a deterministic budget?

`one` · seeds `PBBG` · requires C1-4 · traces P13

- [x] no
- [ ] yes, with a routable `BUDGET_EXHAUSTED` outcome

### C11. Change and versioning

#### C11-1 · How does a platform move to a new snapshot?

`one` · seeds `PBUP` · requires C1-2 · traces industry

- [x] stop and switch
- [ ] each node accepts and switches on its own

#### C11-2 · How does stored state follow a store schema change?

`one` · seeds `PBUP` · requires C3-1 · traces industry

- [x] no schema change admitted
- [ ] a migration declared in the transformation

## Keeping the list complete

The list is complete when every item traces to a source, and every source element traces to an
item or to a ruling that puts it out of scope. Two sources feed it:

| Source | What it supplies |
|---|---|
| The standard | The 14 decisions `6a` §7 defers to a profile; the six constraints `6b` §3 lets an environment impose; every MAY |
| Production practice | A recognized quality model, such as ISO/IEC 25010. Items marked `industry` wait on it |

Every item also passes these tests:

1. **One lane.** An item that constrains seeds a `PP` kind. An item that describes how the platform
   works seeds a `PB` kind.
2. **One decision.** No two items decide the same thing.
3. **Declared dependencies.** Items in different sections depend on each other only through
   `requires`.
4. **The disagreement test.** An item is decided only if two platforms that disagree on it could
   not both claim the same profile (`6a` §7).
5. **The artifact test.** An item exists only if its answer changes an artifact.
6. **The decision test.** An item exists only if a person decides it. An answer a machine can
   derive from other answers is derived content in a seed, not an item.

## Glossary

| Term | Meaning |
|---|---|
| **Lane** | One of the authorities that author platform content: platform policy (`PP`) or platform behavior (`PB`) |
| **Seed** | What the machine generates from this checklist for one lane. Transformation drafts that lane's artifacts from it |
| **Profile** | What a platform claims and is judged against: its selections, constraints and parameters (`6a`) |
| **Environment profile** | The profile of where execution happens (`6b`) |
| **Snapshot** | The sealed record of everything execution may read |
| **Genesis** | A platform's first snapshot. It holds no business content |
| **Projection** | A view construction derives from the declarations, such as an index |
| **Trust root** | What a checking party accepts as an axiom when it verifies a signature |
| **Read surface** | The declared read operations through which anyone inspects a platform |
| **Interaction boundary** | Where requests enter the platform and results leave it |
| **Capability** | A declared unit of computation. A transform computes, and a side effect touches state or the outside world |
| **Conflict unit** | The unit of ordering for governed state. Writes to one conflict unit happen one at a time |
| **Durable attempt** | A record of an execution in progress that survives a crash, so recovery can resume or discard it |
| **Failure model** | The failures the platform is built to survive |
| **Wasm** | WebAssembly. RI-2 runs every capability as an isolated WebAssembly component |
