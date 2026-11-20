# CHECKLIST_LOCAL_UNSIGNED_V0

identity: `platform::CHECKLIST_LOCAL_UNSIGNED_V0`

This checklist defines a local unsigned platform: one machine, no signing key, evidence kept on
the machine. The platform designer owns this checklist and edits it.
Each item below is one decision about the platform. Each item lists every possible answer, chosen or
not. A machine reads the checklist and writes two seeds: one for the platform policy lane and one
for the platform behavior lane. Nobody edits a seed. To change the platform, the designer edits this
checklist, and the machine writes the seeds again.

## How to read an item

Each item has a heading, one line of facts, and its answers:

```text
### A-7 · What does a checker trust when it verifies the platform's evidence?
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
| seeds | The artifact kind the answer feeds. A `PP` code goes to the policy seed, a `PB` code to the behavior seed |
| configuration | A deployment setting. It changes where the platform runs, never its results. The machine writes it to the deployment file, outside the snapshot, and it feeds no kind |
| requires | The items this item depends on |
| traces | Where the item comes from: a part of the standard, a requirement, or `industry` for production practice that an expert must confirm |

## Rules

1. Every item stays on the list, answered or not. Every answer stays on the list, chosen or not.
2. A `one` item has exactly one `[x]`. While it is undecided, it has only `[?]` marks.
3. The machine writes no seeds if a `one` item has two `[x]`, an item requires a missing item, one
   item feeds two lanes, or a configuration item names a kind.
4. The same checklist always gives the same seeds.
5. Changing an item's question or its list of answers makes a new version of this checklist.

## A. Platform policy — the profile

Nobody chooses the platform's constitutions and invariants. The machine selects them. A profile
cannot weaken any invariant of the standard (`6a` §4), so every invariant applies. The facilities
chosen in A-1 decide which parts of the standard apply. Every platform carries one constitution for
each of these parts: semantic model, architectural invariants, governance standard,
governance ontology, machine block, kind vocabulary, closure and authority, enforcement and refusal,
execution model, snapshot, runtime, capability, evidence, construction, projection, identity,
supersession, inspection, platform profile and environment profile. When A-1 selects the
interaction boundary or transformation, each adds one more. The first domain adds one for domain
profiles. Each constitution holds one invariant for each rule the platform enforces. A-23 records
any rule beyond the standard.

### A-1 · Which facilities does the platform use?

`any` · seeds `PPNP` · traces `6a` §3.2

- [x] interaction boundary
- [x] inspection read surface
- [x] transformation
- [ ] federation

### A-2 · Which artifact kinds does the platform admit?

`any` · seeds `PPKV` · traces `6a` §7, KV-9

- [x] `PPNP` platform profile
- [x] `PPEP` environment profile
- [x] `PPKV` kind vocabulary
- [x] `PPKC` kind contract
- [x] `PPEC` record field classification
- [x] `PPAD` admissibility table
- [x] `PPPJ` projection contract
- [x] `PPAU` authority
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
- [x] `DBCS` capability side effect
- [x] `DBEV` event
- [x] `DBRB` runtime binding
- [x] `DBTI` transport ingress
- [x] `DBTE` transport egress
- [x] `DPNP` domain profile
- [x] `DPCN` domain constitution
- [x] `DPIV` domain invariant
- [x] `DPAU` domain authority

### A-3 · Which outcomes may a contract declare?

`any` · seeds `PPNP` · traces `6a` §7

- [x] succeeded
- [x] refused
- [x] not applicable
- [x] failed

### A-4 · Which result classes does the interaction boundary return?

`any` · seeds `PPNP` · traces `6a` §7, `5a`

- [x] accepted
- [x] refused
- [ ] invalid
- [x] unavailable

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

### A-6 · What form do names take, and does the profile list every namespace?

`one` · seeds `PPNP` · traces `6a` §7, ID-12

- [x] `<namespace>::<IDENTITY>`, closed set
- [ ] `<namespace>::<IDENTITY>`, open set

### A-7 · What does a checker trust when it verifies the platform's evidence?

`one` · seeds `PPNP` · traces `6a` §7, EV-10

- [x] none: the platform vouches for its own evidence
- [ ] one operator key
- [ ] separate builder and operator keys
- [ ] quorum of keys
- [ ] hardware-backed key

> Acceptance recomputes integrity from every artifact's bytes. A checker that needs a third party's signature must use another platform.

### A-8 · How long does the platform keep evidence?

`value` · seeds `PPNP` · traces `6a` §7

- days: indefinite

> The platform writes evidence into the sealed snapshot and into each run's trace, and deletes neither.

### A-9 · Who may read the platform?

`one` · seeds `PPNP` · traces `6a` §7, `5b` §11

- [x] operator only
- [ ] named caller classes
- [ ] all callers

> The operator reads with a tool on the same machine. No other caller exists to admit.

### A-10 · Does the platform record who made each read?

`one` · seeds `PPNP` · traces `6a` §7

- [ ] yes
- [x] no

### A-11 · Without an interaction boundary, how does a reader reach the platform?

`one` · seeds `PPNP` · traces `6a` §7, `5b` §2.1

- [ ] not applicable
- [ ] declared local port
- [ ] declared inspection binding
- [x] a local read tool on the same host

### A-12 · Which conditions must hold before construction builds the platform?

`any` · seeds `PPNP` · traces `6a` §7, `4d`

- [x] every outcome routed
- [x] every workflow reaches a terminal state
- [x] every reference closed
- [x] every side effect names its state
- [x] every effect ordering declared

> One rule covers all five: a declaration supplies every fact construction needs. Nothing arrives at build time.

### A-13 · Does the platform govern each interaction form as an artifact?

`one` · seeds `PPNP` · traces `6a` §7, `5a`

- [x] yes
- [ ] no
- [ ] not applicable

### A-14 · Does the platform govern each protocol binding as an artifact?

`one` · seeds `PPNP` · traces `6a` §7, `5a`

- [x] yes
- [ ] no
- [ ] not applicable

### A-15 · What proves the genesis claim?

`any` · seeds `PPNP` · traces `6a` §7, `7b` §9

- [ ] every node verifies a signed manifest
- [ ] independent rebuild reproduces the identity
- [ ] checker re-derives the closure
- [x] acceptance recomputes integrity from every artifact's bytes
- [x] composition conformance rules pass

> A second person still has to accept profile changes. A profile change needs the platform architect and a domain-side party, and today one person holds both roles.

### A-16 · Which conformance claims does the profile make?

`any` · seeds `PPNP` · traces NP-8

- [x] `SNAPSHOT_IMMUTABILITY`
- [x] `DETERMINISTIC_EXECUTION`
- [x] `COMPILED_INVOCATION_RESOLUTION`

### A-17 · Which profile does this profile derive from?

`value` · seeds `PPNP` · traces `6a` §10

- profile: none

### A-18 · Which domains does the platform require, and which does it rule out?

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

> The platform supports transformation without requiring it. Other domains, such as
> `collatz_conjecture`, are neither required nor excluded.

### A-19 · How does the platform classify record fields?

`one` · seeds `PPEC` · traces EV-5

- [x] the determination contract's default classification
- [ ] extension

### A-20 · Which sources may supply a value in each role?

`one` · seeds `PPAD` · traces Principle 5, AI-2

- [x] the default admissibility table
- [ ] extension

### A-21 · What does the platform do when a change fails partway?

`one` · seeds `PPNP` · traces SM-7a

- [x] refuse the run, never resume
- [ ] resume from a declared state

### A-23 · Does the platform need a rule beyond the standard?

`open` · seeds `PPCN, PPIV` · traces `6a` §3, §5

- none

## B. Platform policy — the environment

### B-1 · Which environment does the profile describe?

`one` · seeds `PPEP` · traces `6b` §9

- [x] single node
- [ ] single node, multi-worker
- [ ] multi-node federated
- [ ] edge

> One machine, no signing key, evidence kept on the machine.

### B-2 · What must the platform reach before it starts a run?

`any` · seeds `PPEP` · traces `6b` §3 availability

- [x] the snapshot
- [x] the evidence store
- [ ] the coordinator

### B-3 · What does the platform do when it loses a worker?

`one` · seeds `PPEP` · traces `6b` §3 availability, SM-7a

- [x] refuse the run
- [ ] re-dispatch work not yet begun

> One worker has no partner to take over its work.

### B-4 · Which placement rules apply?

`any` · seeds `PPEP` · traces `6b` §3 placement

- [ ] no executing node holds the signing key
- [ ] only the boundary node is reachable from outside
- [ ] no executing node holds the evidence store

> The platform holds no signing key, and nothing outside the machine can reach it.

### B-5 · Which resource limits apply?

`value` · seeds `PPEP` · traces `6b` §3 resource

- bounds: none

### B-6 · Which deadlines apply?

`value` · seeds `PPEP` · traces `6b` §3 timing

- deadlines: none

### B-7 · Which kinds of isolation does the environment require?

`any` · seeds `PPEP` · traces `6b` §3 isolation

- [ ] network segmentation
- [ ] encryption at rest
- [ ] isolation between tenants

### B-8 · Which failures must the platform survive?

`one` · seeds `PPEP` · traces `6b` §3 failure mode

- [x] crash-stop
- [ ] crash-recovery
- [ ] crash-recovery with partitions

### B-9 · Which distribution rules apply?

`any` · seeds `PPEP` · traces `6b` §8.3

- [ ] replication
- [ ] reachability
- [ ] bounded staleness
- [ ] agreement on current snapshot

> One machine has nothing to distribute.

### B-10 · Which facts about the environment may affect a result?

`any` · seeds `PBCT, PBCS` · traces `6b` §6, EE-5

- [x] none
- [ ] region
- [ ] tier

> Only the platform declares such a fact. Each capability that reads one declares it as a capture.
> A clock or a random value comes from the answers that need one.

### B-11 · Which systems does the environment rule out?

`open` · seeds `PPEP` · traces `6b` §9

- none

### B-12 · Which conformance claims does the environment profile make?

`any` · seeds `PPEP` · traces `6b` §9, NP-8, AI-12, SN-11

- [x] relocation changes no determination
- [ ] equivalence across environments

> This profile describes one environment, so it cannot claim equivalence with another.

### B-13 · Which node roles may the environment host?

`any` · seeds `PPEP` · traces `6b` §3 placement, `6b` §9

- [ ] boundary
- [ ] coordinator
- [x] worker
- [x] evidence store
- [ ] signer

> One machine hosts a worker and the evidence store, and nothing else.

## C. Platform behavior

### C1. Placement and roles

#### C1-1 · Which node roles exist?

`any` · seeds `PBPL` · requires B-13 · traces `6b` §3 placement

- [ ] boundary
- [ ] coordinator
- [x] worker
- [x] evidence store
- [ ] signer

> Both roles run on the one machine.

#### C1-2 · Which nodes accept a snapshot?

`one` · seeds `PBPL` · requires C1-1 · traces SN-8

- [x] every node accepts
- [ ] the coordinator accepts

#### C1-3 · Which worker runs each execution?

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

#### C2-1 · How does the platform schedule executions?

`one` · seeds `PBSC` · requires C1-1 · traces EX-4

- [x] serial, one worker
- [ ] parallel, several workers

#### C2-2 · In what unit does the platform order writes to governed state?

`one` · seeds `PBSC` · requires C2-1 · traces P18

- [x] whole store
- [ ] conflict unit

#### C2-3 · Does the platform run independent steps of one execution at the same time?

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

#### C4-1 · Does the platform record each execution as a durable attempt?

`one` · seeds `PBRC` · requires B-8 · traces D8

- [ ] yes
- [x] no

#### C4-2 · What does the platform do with an open attempt when it restarts?

`one` · seeds `PBRC` · requires C4-1 · traces D8

- [ ] resume
- [ ] discard
- [x] not applicable

### C5. Capability hosting

Nobody chooses the platform's capabilities. Each answer in this checklist implies the capabilities
that deliver it. For example, keeping evidence for a number of days implies an evidence-expiry
capability that reads the clock. A domain declares the capabilities that write its own stores, so a
store class implies no platform capability. The shared map, `dossiers/CAPABILITY_MAP_V0.md`, turns
the answers into the set of capabilities and read operations. `tools/implied_set.py` compares that
set with what a proposal lists. Any difference is a finding.

#### C5-3 · Does the platform need a capability that no answer implies?

`open` · seeds `PBCT, PBCS` · traces `6a` §5

- none

### C6. External effects

#### C6-1 · Which external effects does the platform allow?

`any` · seeds `PBEF` · requires A-1 · traces D8

- [ ] none
- [ ] observing
- [x] mutating

#### C6-2 · How does the platform govern an effect that changes the outside world?

`one` · seeds `PBEF` · requires C6-1 · traces P11

- [ ] not allowed
- [x] intent, receipt and reconcile

### C7. Interaction boundary

#### C7-1 · Which protocols connect to the boundary?

`any` · seeds `PBBD` · requires A-1 · traces `5a`, P21

- [x] HTTP
- [ ] CLI
- [ ] MCP

#### C7-2 · How does the platform establish who an actor is?

`one` · seeds `PBBD` · requires A-1 · traces `5a`

- [x] declared by caller
- [ ] verified credential at the adapter
- [ ] not applicable

#### C7-3 · Who can reach the boundary?

`one` · seeds `PBBD` · requires A-1 · traces `5a`, `industry`

- [x] this host only
- [ ] the local network
- [ ] anyone
- [ ] not applicable

### C8. Inspection

The map selects the read operations the same way, from the facilities (A-1) and the projections
(A-5). Nobody chooses them here.

#### C8-2 · Does each read declare its class?

`one` · seeds `PBRO` · requires A-9 · traces IN-4

- [x] read or query, declared per operation

### C9. Evidence mechanics

#### C9-1 · Where does evidence live?

`one` · seeds `PBEV` · requires B-4 · traces `6b` §3 placement

- [x] per node
- [ ] a shared store that no executing node holds

#### C9-2 · What protects the evidence log from changes?

`one` · seeds `PBEV` · requires A-7 · traces P19

- [ ] none
- [x] hash chain
- [ ] hash chain with signed checkpoints

> Each evidence record carries the digest of the one before it, so any edit to the log shows. A hash
> chain needs no key, so it fits a platform with no trust root (A-7).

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

#### C11-2 · What happens to stored state when a store's schema changes?

`one` · seeds `PBUP` · requires C3-1 · traces industry

- [x] no schema changes allowed
- [ ] the transformation declares a migration

## Keeping the list complete

The list is complete when every item traces to a source, and every part of each source traces to
an item or to a ruling that puts it out of scope. Two sources feed the list:

| Source | What it supplies |
|---|---|
| The standard | The 14 decisions `6a` §7 leaves to a profile, the six limits `6b` §3 lets an environment set, and every MAY |
| Production practice | A recognized quality model, such as ISO/IEC 25010. Items marked `industry` wait for an expert to confirm them against it |

Every item must also pass these tests:

1. **One lane.** An item that sets a rule feeds a `PP` kind. An item that describes how the
   platform works feeds a `PB` kind.
2. **One decision.** No two items decide the same thing.
3. **Declared dependencies.** Items in different sections depend on each other only through
   `requires`.
4. **The disagreement test.** An item belongs in the profile only if two platforms that answer it
   differently cannot claim the same profile (`6a` §7).
5. **The artifact test.** An item exists only if its answer changes an artifact.
6. **The decision test.** An item exists only if a person decides it. When a machine can work out
   an answer from other answers, the machine writes that answer into a seed, and it is not an item.

## Glossary

| Term | Meaning |
|---|---|
| **Lane** | One of the two authorities that write platform content: platform policy (`PP`) or platform behavior (`PB`) |
| **Seed** | What the machine writes from this checklist for one lane. Transformation drafts that lane's artifacts from it |
| **Profile** | What a platform claims, and what a checker judges it against: its choices, limits and settings (`6a`) |
| **Environment profile** | The profile of where execution runs (`6b`) |
| **Snapshot** | The sealed record of everything execution may read |
| **Genesis** | A platform's first snapshot. It holds no business content |
| **Projection** | A view, such as an index, that construction builds from the declarations |
| **Trust root** | The key or keys a checker trusts without proof when it verifies a signature |
| **Read surface** | The declared read operations that anyone uses to inspect a platform |
| **Interaction boundary** | Where requests enter the platform and results leave it |
| **Capability** | A declared unit of computation. A transform computes, and a side effect touches state or the outside world |
| **Conflict unit** | The unit the platform orders writes by. It applies writes to one conflict unit one at a time |
| **Durable attempt** | A record of an execution in progress that survives a crash, so recovery can resume or discard it |
| **Failure model** | The failures the platform must survive |
| **Wasm** | WebAssembly. RI-2 runs every capability as an isolated WebAssembly component |
