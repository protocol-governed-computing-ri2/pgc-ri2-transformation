# RI-2 Architecture Discussion

This document sets out the architecture of RI-2, a reference realization of the Open PGC Standard.
Rust is its default language, and WebAssembly components are its default form for capability
implementation.

RI-2 builds the human side first. People define what the platform must do and what must hold. Only
then does RI-2 build the machines that compile and run that definition.

---

## Principles

Every part of this architecture follows six principles. A design choice that breaks one of them is
wrong, however much it buys.

**Principle 1 — Three sets, kept apart.** The architecture separates all content into three sets.
No content belongs to more than one.

| Set | Holds | Owner |
|---|---|---|
| **Authored set** | The behavior of record, for the platform and for every business domain. The policy that judges it: profiles, constitutions, invariants and domain policy. Each lane writes its part in its own family (The Spine) | People |
| **Implementation** | The code that realizes a declared capability, built as WebAssembly components by default | People, under the declarations |
| **Produced set** | The snapshot, its projections, and the evidence of every determination | No one. Machines produce it |

**Principle 2 — The authored set is readable, canonical and accepted by a person.** A person can
read and review every authored artifact. The authored set is the one canonical statement of what
the system does and what must hold. A machine may draft authored content. A person accepts it at a
declared gate before it joins the authored set. Machine-generated content carries its provenance.

**Principle 3 — The produced set has no human owner.** Construction derives the snapshot and its
projections from the authored set. Every activity that decides writes evidence. Nobody edits
produced content. A person changes the authored set, and the machines derive again. The same
authored set always yields the same determinative content.

**Principle 4 — Behavior and policy are fully separate from implementation.** An authored artifact
states what must happen and what must hold. It never contains code. It names its implementation by
the digest of the component's bytes. Implementation realizes a declared capability and decides
nothing on its own: every value or constant that can change an outcome appears in a declaration.

**Principle 5 — Rules come from the closure.** A rule and its parameters come from policy or from
governed state written by an authorized transition. A requester never supplies a rule parameter
(AI-2, SM-3).

**Principle 6 — One determination contract.** Every activity that decides returns the same record.
A consequence never travels without its record (Part III).

---

## The Spine

People decide what the system must do and what must hold. Machines compile that decision and run
it. Authoritative artifacts are the only bridge between the two sides.

```text
HUMAN SIDE — one transformation engine, four lanes, one shared semantic model

                    Behavior lane                  Policy lane
   Platform    platform artifacts           profiles, constitutions, invariants
   Domain      the nine domain families     domain policy, domain profiles
                         │                               │
                         └───────────────┬───────────────┘
                AUTHORITATIVE ARTIFACTS — Markdown with YAML machine blocks
                                         │
MACHINE SIDE — mechanized and worker-neutral
          construction  →  snapshot  →  execution  →  evidence
```

### The four lanes

| Lane | Owner | Decides | Produces |
|---|---|---|---|
| **Platform behavior** | Platform designer | How nodes are organized and federated, containers and orchestration, the failure model, performance, scalability, environments | Platform artifacts |
| **Platform policy** | Platform authority | What every platform under it must satisfy | Platform profiles (`6a`), environment profiles (`6b`), constitutions, invariants |
| **Domain behavior** | Application developer | What a business system does | The nine domain families (Part IV) |
| **Domain policy** | Business authority | The rules that constrain business behavior, such as caps and thresholds | Domain policy artifacts and domain profiles (`6c`) |

### Rules of the spine

1. **One engine, four lanes.** Each lane declares its own registers and rule sets. All four run on
   one transformation engine over one shared semantic model. The lanes are not separate
   compilers, so refusal and evidence work the same way in each.
2. **One lane, one family.** Each lane has a closed family of coded artifact kinds. Each kind
   belongs to exactly one lane. A kind that two lanes share mixes their concerns.
3. **One format.** Every lane writes Markdown files with YAML machine blocks. These files form the
   authored set, and the authored set is the only input to the machine side.
4. **Policy constrains behavior.** A behavior lane produces what is proposed, the `π` of
   `determine(S, π, C)`. A policy lane produces the closure `C` that judges it. A policy lane
   seals before the behavior it judges.
5. **Domain policy narrows platform policy.** It never widens it.
6. **A profile change is its own governed change, accepted jointly.** The platform architect
   proposes every profile change through the platform policy lane. A domain-side party accepts it
   too: a domain architect, or the owner before any domain exists. The platform architect never
   accepts a profile change alone, and a profile change never travels in the same change as the
   platform content it judges (NP-7, SN-7). The domain side relies on the profile's guarantees, so
   its acceptance is a condition the platform architect did not author. That is what makes the
   profile external to the platform that claims it (`6a` §6). Genesis claims its profile as an
   input.
7. **Configuration is not a profile change.** Adding a node to a multi-node platform changes where
   execution happens. It does not change what execution means (`6b` §1), so the profile stays the
   same.
8. **Autonomy over reuse.** No capability crosses a lane or a domain. The platform owns its
   capabilities, and each business domain owns its own. Two copies may start identical and are
   expected to drift. A change to one never changes another's behavior. So a domain change never
   regresses the platform snapshot, and a platform change never alters a domain without that
   domain's own governed change.

### Policy and behavior

A behavior lane and its policy lane are neither peers nor parent and child. **Behavior claims
policy, and policy judges behavior.** One profile may constitute many platforms (`6a` §8), and each
platform's behavior claims exactly one profile. Policy changes rarely, and each change re-judges
every platform that claims it. Behavior changes often and never touches the policy.

So the two stay separate lanes, with separate gates. One lane with two axes would let one gate
accept a rule and the subject it judges in one change, which NP-7 forbids. The designer still works
from one list: a single checklist answers both lanes, and a machine splits it (next section).

### Dossiers, checklists and seeds

A **dossier** is the collection of documents that fully defines the requirements for designing a
system. It is authored, versioned and never admitted to a snapshot. Transformation reads a dossier
revision and produces lane artifacts from it.

A **checklist** is the dossier document a designer owns and edits. It lists every decision about the
system and every possible answer, chosen or not, in plain Markdown that reads as a list. It is
self-contained: its own legend explains every mark, so a reader needs no other document. Every item
names the lane it seeds.

A **seed** is what a machine generates from a checklist, one per lane. Nobody edits a seed. A
checklist edit regenerates the seeds and becomes up to two governed changes, in order: the policy
change first, sealed, then the behavior change judged against it.

Dossier documents belong to no lane. They are inputs to transformation, not lane artifacts, so they
carry no lane code. Each system's dossier has its own folder, `dossiers/<system>/`, holding its
checklist and the seeds generated from it. The authored set lives apart, in `lanes/<lane>/`, because
a dossier is what a person asks for and a lane artifact is what a person accepts. Slice 1's dossier
is `dossiers/local-unsigned/`. `tools/checklist_seeds.py` generates each checklist's two seeds.

### Order of sealing

1. Platform policy seals the profiles and the platform rules.
2. Platform behavior produces the platform artifacts.
3. Construction builds the genesis snapshot from those artifacts and checks it against the claimed
   profile. The genesis snapshot holds no business content.
4. Domain policy and then domain behavior arrive as governed changes against that baseline.

### The snapshot

The snapshot is a Merkle tree. Each leaf is one authored artifact, one implementation component or
one projection. The root is the snapshot's self-description, and the digest of the root is the
snapshot identity. So the identity covers every constituent and the self-description itself.

Every node carries two things:

| Field | For | Rule |
|---|---|---|
| **Name** | People | The declared identity, such as `blockchain::DBWF_CREATE_WALLET_V1`. A person reads and navigates the tree by name. A name is never derived from a path or a filename (ID-1) |
| **Digest** | Machines | The hash of the node's canonical content. A digest is computed, never written by hand. A prose edit or a reformat changes no digest |

Construction refuses two constituents with one name (ID-4). Acceptance recomputes every digest from
the bytes and trusts no recorded value. A person inspects the tree by name, and a checker verifies
it by digest.

### Implementation and naming

The capability implementer writes the code behind every capability declaration. That code belongs
to no lane. It is the implementation set of Principle 1. Construction binds each component by the
digest of its bytes and tests it against its declaration.

The word **compiler** names a machine-side component only. The human side has lanes. The word
**profile** names the constraint instrument of `6a`. The word **platform** names the system
constituted under a profile.

---

## Part I — Approach

### 1. One sentence

**Define what must be done first, in artifacts people can read, and then build the machines that
compile and run it.**

### 2. Key decisions

| # | Decision | Arrives in |
|---|---|---|
| D1 | Identity is computed over the canonical semantic object. Prose and formatting move no identity | Slice 1 |
| D2 | Resolution is by index with identity comparison. Nothing is located by path, searched for, or found by fallback (ID-14) | Slice 1 |
| D3 | One determination contract serves every activity (Part III) | Slice 1 |
| D4 | Obligations come in three classes: logical, structural and comparative | Slice 1 |
| D5 | The snapshot identity covers every constituent, as a Merkle tree (The Spine) | Slice 1 |
| D6 | Execution reads a sealed, total execution plan | Slice 2 |
| D7 | Every capability runs as an isolated WebAssembly component | Slice 1 |
| D8 | Local governed state commits whole. External effects follow a declared protocol | Slice 2 |
| D9 | Interaction, inspection and external effects pass through three separate ports | Slice 2 |
| D10 | Conformance is a product: demonstrations, fixtures and an independent checker | Slice 2 |

### 3. Requirements the slices must meet

| Requirement | Standard | Met in |
|---|---|---|
| Resolution compares identities and never searches or falls back | ID-7, ID-11, ID-14 | Slice 1 |
| Every projection carries a declared projection contract | PJ-1, PJ-3, PJ-6 | Slice 1 |
| Category and provenance are declared per element. The vocabulary authority constitutes the kind registry | GO-1, GO-2, GO-5, KV-3 | Slice 1 |
| Coverage and preservation are checked in both directions | EN-1, TR-11 | Slice 1 |
| Both sides of a governance relation agree, checked at build time | GS-2 | Slice 1 |
| An environment profile exists | `6b` | Slice 1 |
| The execution tables are verified structurally | EX-5, EX-14 | Slice 2 |
| A refusal leaves no residue, by mechanism | SM-7, AI-8 | Slice 2 |
| A domain profile exists | `6c` | Slice 2 |
| Read and query classes are declared, and read policy determines every read | IN-4, IN-12 | Later |
| Every rule is observed refusing | EN-5 | Parking lot item P2 |

### 4. Working rules

- **Human side first.** Each slice starts with the lanes and their artifacts, then builds the
  machine side that consumes them.
- **Slice before breadth.** A slice runs end to end before the next one starts.
- **Apply the standard's invariants to the code.** Fail hard. Use no fallbacks. Discover nothing by
  scanning. Prefer absolute identities over paths.

---

## Part II — Build Sequence

### 5. Slice 1 — the platform lanes to genesis

Slice 1 builds the platform from the human side to a sealed genesis snapshot. It holds no business
content and no conformance domain.

1. **Platform policy lane.** People author the platform profile, the environment profile, the
   constitutions and the invariants through transformation.
2. **Platform behavior lane.** People author the platform artifacts through transformation:
   structures, schemas, surface contracts, and the `PBCT` and `PBCS` declarations.
3. **Implementation.** The capability implementer builds the components behind `PBCT` and `PBCS`.
4. **Construction.** Construction admits the authored set, resolves every reference, evaluates
   every platform obligation, and seals the genesis snapshot.
5. **Acceptance.** Acceptance recomputes every digest and checks the snapshot against its claimed
   profile.

The first acceptance test of slice 1 is readability. A person reads and reviews the output of both
platform lanes. If a reviewer cannot read it, slice 1 is not done.

The hardest work sits in steps 1 and 2: the registers and gates of the two platform lanes. That
work is placed first on purpose.

### 6. Validation in slice 1

Slice 1 runs nothing, but it can still be validated two ways.

| Validation | What it proves |
|---|---|
| **Admission and refusal** | Construction admits the authored set and refuses a seeded corpus of bad content, with a refusal record for each |
| **Acceptance against the profile** | Genesis satisfies the profile it claims (SM-11) |

### 7. Slice 2 — the conformance domain

The conformance domain is a domain like any business domain. Its purpose differs: it exercises the
platform. It passes through the domain lanes as a governed change against the genesis baseline,
executes, and writes evidence. Under rule 8 of the spine, it owns its own `DBCT` and `DBCS`.

Two limits apply:

- **It is necessary, not sufficient.** It discharges the observational class of demonstrations
  only. The structural, comparative and derivational classes (`7b`) come from checks over the
  snapshot and from an independent checker. A passing conformance domain proves that the platform
  runs that domain. It does not prove that the platform conforms.
- **It carries bad content too.** Each domain-lane rule has a violating case that construction or
  execution must refuse. A suite with only admissible cases proves only the happy path.

### 8. Slice 3 — the first business domain

The first business domain passes through all four lanes and runs on the platform from slice 1.

---

## Part III — The Determination Contract

### 9. Why one contract

The Semantic Model states that transformation, construction and execution are one schema,
`determine(S, π, C) → Δ`, applied to three subjects (`1b` §10). If each activity records its
determinations in its own shape, a checker must learn one format per activity, and an activity that
records nothing leaves nothing to check. RI-2 builds one contract before any activity exists.

### 10. The contract

The **determination contract** defines the record every activity returns and the class of every
field. It holds no policy and makes no determination.

```text
DeterminationRecord = {
    record_type:     transformation | construction | acceptance | execution | derivation,
    consequence:     ADMITTED | REFUSED(obligation) | REFUSED(closure_failure),
    governing_ref:   where the closure came from,
    subject_ref:     what was determined,
    input_ref:       what was proposed,
    closure:         [ governing element, authority ],
    rules_supplied:  [ obligation identity ],
    results:         [ obligation identity, result, violations ],
    resulting_state: what the consequence permitted, and that nothing else proceeded,
    observational:   fields the classification declares observational,
}
```

| Activity | `governing_ref` | `subject_ref` |
|---|---|---|
| Transformation | The baseline snapshot | The dossier revision at its phase |
| Construction | The baseline snapshot, or the claimed profile at genesis | The proposal digest |
| Acceptance | The claimed profile | The snapshot |
| Execution | The accepted snapshot | The interaction |
| Derivation (Part V) | The authored registers | The generated artifact field |

The contract fixes four rules:

1. **The consequence and the record are one value.** An activity cannot return a consequence
   without its record.
2. **A refusal is recorded as fully as an admission** (EV-3).
3. **A closure failure is distinct from an obligation refusal** (EN-9). The record carries which one
   occurred.
4. **Every field has one class.** A classification vocabulary in the platform policy lane declares
   each field determinative or observational, for every record type.

### 11. Demonstrating that the contract is common

A shared crate does not prove a shared schema. The conformance suite demonstrates it in two ways:

1. **One fixture set, several activities.** Where a fixture's subject fits more than one activity,
   the suite runs it through each and compares the determinative content of the records.
2. **Classification by substitution.** The suite varies every observational field across runs and
   checks that no determinative field changes. A field that fails is reclassified.

### 12. Closure at execution

Execution needs to know which closure applied. One option names the whole sealed snapshot, on the
ground of SN-10: the snapshot is the only source of governed behavior. The other option has the
snapshot seal a closure per subject, which execution reads without establishing it. Part VIII,
item 3 records the choice.

---

## Part IV — The Lane Families

### 13. The domain family

The **domain family** is the nine kinds the domain behavior lane writes. People read and review
them. Construction compiles them. Each kind is the authoritative statement of its part of a
domain's behavior.

| Code | Kind | What it states |
|---|---|---|
| `DBAC` | Actor | Who may act, and under what identity |
| `DBIN` | Intent | What an actor may ask for, and the input it must supply |
| `DBWF` | Workflow | The order of capability contracts, and how each outcome routes |
| `DBCC` | Capability contract | One capability's inputs, steps and declared outcomes |
| `DBCT` | Capability transform | A deterministic computation a contract invokes |
| `DBEV` | Event | A governed fact a workflow announces |
| `DBRB` | Runtime binding | How a workflow binds to storage and runtime resources |
| `DBTI` | Transport ingress | How a request enters through the interaction boundary |
| `DBTE` | Transport egress | How a result leaves through the interaction boundary |

### 14. Concepts that two lanes need

Some concepts serve more than one lane. Each lane gets its own kind for such a concept, so no kind
mixes the concerns of two lanes.

| Concept | Platform | Domain |
|---|---|---|
| Structure: layers, configuration, storage layout | Platform behavior | Domain behavior, inside `DBRB` |
| Vocabulary: declared terms and outcomes | Platform behavior | Derived from declared outcomes (Part V) |
| Constitutions and invariants | Platform policy | Domain policy, where a business authority owns the rule |
| Capability transforms and side effects | `PBCT`, `PBCS` | `DBCT`, `DBCS` |

### 15. Platform capabilities and domain capabilities

A platform capability that domains also bind couples every domain to the platform: one fix to it
changes the behavior of every domain that binds it, without a domain change. RI-2 removes that
coupling under rule 8 of the spine:

- The platform behavior lane declares `PBCT` and `PBCS` for what platform workflows use and genesis
  persists.
- Each business domain declares its own `DBCT` and `DBCS`. No library is shared across domains.
- A defect common to several copies takes one governed change per owner. RI-2 accepts that cost.
  Generating code is cheap, and coupling across lanes costs more.

### 16. Family codes

Every kind code has four letters: two for the lane, then two for the kind. The code leads the
artifact's name, as in `blockchain::DBWF_CREATE_WALLET_V1`.

| Lane | Prefix | Codes |
|---|---|---|
| Platform policy | `PP` | `PPNP` platform profile, including its trust root and read policy · `PPEP` environment profile · `PPKV` kind vocabulary · `PPKC` kind contract · `PPEC` record field classification · `PPAD` admissibility table · `PPCN` constitution · `PPIV` invariant |
| Platform behavior | `PB` | `PBPL` placement · `PBSC` scheduling · `PBST` state and storage · `PBRC` recovery · `PBCT` platform capability transform · `PBCS` platform capability side effect · `PBEF` external effects · `PBBD` interaction binding · `PBRO` read operation · `PBEV` evidence · `PBBG` budget · `PBUP` change and versioning |
| Domain policy | `DP` | Not yet fixed |
| Domain behavior | `DB` | The nine of §13 |

The platform codes are closed. **A concept earns its own kind only through a separate owner, a
separate change rhythm, or reuse across artifacts.** The trust root and the read policy fail all
three: they share the profile's owner and gate, a change to either is a new profile anyway (`6a`
§9), and each profile has its own. So they are sections of `PPNP`. The kind contract passes on change rhythm: each contract changes when
its own kind changes. So `PPKC` is its own kind, separate from the vocabulary (`2d` §3). A concept that later gains its
own rhythm is split out by a governed refactoring (parking lot item P5).

The product architect sees every lane, so a uniform code that names its lane serves the reader who
sees the most. Parallel kinds in two lanes, such as `PBCT` and `DBCT`, read as parallel. They are
still separate kinds (rule 8 of the spine).

**A block names its kind by its canonical name, never by its code** (KV-4). The kind vocabulary
pairs each canonical name, such as `workflow`, with its code, such as `DBWF`. The code is a naming
convention that leads the identity. Construction may check that the two agree. It never reads a kind
from a code.

**The four letters name the kind, not its authority.** An identifier must not encode authority
alongside identity (ID-12, GO-11, MB-7). So `DBWF` is the name of a kind. The kind vocabulary
declares that kind's lane in a `lane` field. Each artifact declares its authority in its own
`authority` field. No tool reads a lane or an authority from a code. The full code set is open
(Part VIII, item 1).

---

## Part V — The Authoring Front End

### 17. What it separates

The **authoring front end** shows the author which content is human-driven and which content is
machine-generated. It writes the lane family files. It decides who writes each field.

- **Human-driven content** carries judgment. Examples: who may act (`DBAC`), workflow topology and
  outcome routing (`DBWF`), what an event means (`DBEV`), and invariants.
- **Machine-generated content** follows from that judgment. Candidates: transport contracts derived
  from intents and workflows (`DBTI`, `DBTE`), runtime bindings (`DBRB`), vocabulary entries
  collected from declared outcomes, capability contract binding boilerplate, and the capabilities
  and read operations a platform checklist implies.

Each lane family declares its split, kind by kind (Part VIII, item 4).

### 18. The three rules

1. **Every generated field carries its provenance** (EV-12): the generator and the registers it read.
2. **Construction re-derives every generated field and compares.** A field that drifted from its
   generator refuses the build.
3. **A human edit turns a generated field into an authored field.** The front end marks the field
   as authored. Generated content never becomes authored content silently.

Each derivation is a determination under Part III. The front end writes a `derivation` record for
it.

---

## Part VI — The Platform Policy Lane

### 19. Its roles

1. **It is the closure of record for every activity.** Construction, execution and transformation
   each read their rules from it. Parking lot item P17 declares the transformation phases here too.
2. **It holds the determination contract's rules.** The classification vocabulary and the
   admissibility table of Principle 5 live here.
3. **It keeps meaning and mechanism apart.** An artifact here owns a rule's meaning. Code evaluates
   it. Invariants come in three classes: transformation-time, compile-time and runtime.
4. **It requires evidence that each invariant can refuse.** Each invariant declares its obligation
   class and ships the evidence of parking lot item P2.

---

## Part VII — Repositories

### 20. One role per repository

Each repository has one role. A lane's authored set lives in its own repository once the lane has
content of its own, because a lane is an authority and an authority boundary is a repository
boundary. Every name carries the `pgc-ri2-` prefix.

| Repository | Role | Holds |
|---|---|---|
| `pgc-ri2-transformation` | Human side and development documents | This architecture and the session handoff (`doc/`), the dossiers (`dossiers/`), the authored set until the lane repositories exist (`lanes/`), the seed tool, and the transformation engine |
| `pgc-ri2-platform-policy` | Behavior, platform policy lane | Profiles, constitutions, invariants, the classification vocabulary and the admissibility table |
| `pgc-ri2-platform-behavior` | Behavior, platform behavior lane | Structures, schemas, surface contracts, reserved vocabulary, `PBCT` and `PBCS` declarations |
| `pgc-ri2-foundation` | Implementation, shared | Canonical form, identity hashing, the determination contract, and the written specifications of those formats |
| `pgc-ri2-construction` | Implementation, machine side | Admission, resolution, obligation evaluation, sealing and acceptance |
| `pgc-ri2-platform-capabilities` | Implementation | The source of the WebAssembly components behind `PBCT` and `PBCS` |
| `pgc-ri2-conformance` | Conformance | The seeded bad corpus and the acceptance checks |
| `.github` | Workspace | Only what applies to every repository |

A repository is created when a slice first needs it. `pgc-ri2-execution` arrives with slice 2,
together with the conformance domain's lane and capability repositories.

---

## Part VIII — Open Decisions

1. **The domain policy codes.** The platform codes and the domain behavior codes are fixed. The
   domain policy lane's codes are fixed with the first domain.
2. **The predicate language.** Logical obligations need an expression form that a person can read
   in an authored artifact and a machine can evaluate totally.
3. **Closure at execution.** Execution either names the whole snapshot as its closure, or reads a
   closure the snapshot seals per subject (Part III §12).
4. **The human/machine split.** Each lane family declares which fields of each kind are
   human-driven and which are machine-generated.
5. **The object store.** Construction resolves by index in slice 1. Whether governed content also
   lives in a content-addressed store is decided before slice 2.
6. **The independent checker.** The checker is built from the written formats only. Its language
   and its slice are open.

---

## Part IX — Parking Lot

The parking lot holds ideas the team takes up when the work reaches them. Each item is then kept,
adapted, deferred or dropped, and the disposition column records which.

### 21. High value, direct fit

| # | Idea | What it gives RI-2 | Disposition |
|---|---|---|---|
| P1 | **Separating closure from proposal for deciding values.** Each input to a deciding step declares its position in `determine(S, π, C)`: closure, proposal or state. Only the closure carries rule parameters, bound from sealed content or governed state. Construction refuses a closure value bound from the payload, and refuses an undeclared outcome-changing constant in code. The determination record shows each deciding value, its position and its source (AI-2, SM-3, SM-8) | A requester never co-authors the rule that judges it, and every rule appears in a declaration | Open |
| P2 | **Evidence that an obligation can refuse.** Each obligation ships an admissible fixture, a violating fixture, a mutation demonstration and an attribution check | Every rule is shown able to refuse, for the right reason | Open |
| P3 | **Act view.** Inspection returns a whole act on one page: the workflow, its intent, contracts, events and transport contracts | The readability of a cohesive act, while the domain family stays authoritative | Open |
| P4 | **Impact queries.** Declared inspection queries such as "who uses this contract?" and "what writes this store?" | Reviewers see the reach of a change before they make it | Open |
| P5 | **Refactoring as transformation.** Rename, promote and split rewrite every reference and declare the supersession | Renames never happen by hand | Open |
| P6 | **Measured derivable fields.** Envelope fields, runtime bindings and an intent's workflow follow from other content | Evidence for the human/machine split of Part V | Open |
| P7 | **Prose and formatting move no identity.** A prose edit or a reformat leaves every digest unchanged | A test the canonical form must pass | Open |
| P23 | **A shared catalog with coherence rules.** A catalog holds the items, the answers to choose from, and coherence rules over the answers, such as "if C4-1 is yes then B-8 is crash-recovery". Each checklist names the catalog version it answers and keeps the full list, so it stays self-contained to read. The seed tool refuses a checklist whose items differ from its catalog, and refuses one that breaks a rule, quoting the rule. A coherence rule that restates a policy invariant cites it rather than copying it. A rule change is a new catalog version | Every new checklist starts coherent, and rules change in one place | Open |

### 22. Valuable, more work

| # | Idea | What it gives RI-2 | Disposition |
|---|---|---|---|
| P8 | **Composition checks:** effect transitivity, write authority, identity continuity against the predecessor snapshot, effect placement | Whole-composition properties checked at build | Open |
| P9 | **Acceptance as a determination.** Snapshot acceptance writes a determination record, admitted or refused | Already in Part III; the item tracks its demonstration | Open |
| P10 | **Three acceptance checks kept apart:** snapshot integrity, runtime identity, execution trust | An intact snapshot is no longer read as a trusted run | Open |
| P11 | **Intent, receipt, reconcile** for mutating external effects, with a sealed effect authorization | External effects are never repeated and never lost on restart | Open |
| P12 | **Port classes** declared on capabilities: state read, captured input, observing effect, mutating effect | The effect distinction becomes structural through component imports | Open |
| P13 | **Deterministic budget** as a declared, routable `BUDGET_EXHAUSTED` outcome, separate from the wall-clock deadline | Resource limits become governed outcomes | Open |
| P14 | **Proof by scenario.** Each business-declared refusal has a scenario that triggers it (TR-23) | Every declared refusal is shown to happen | Open |
| P15 | **Declared gate acceptors.** Each gate names who may accept it: a human role, an independent worker or a quorum | No universal human bottleneck, and no unnamed acceptor | Open |
| P16 | **Demonstrations as artifacts.** The harness derives the applicable set from the snapshot. Every demonstration proves it can fail | Conformance becomes a product, not a script set | Open |

### 23. Later or optional

| # | Idea | What it gives RI-2 | Disposition |
|---|---|---|---|
| P17 | **Transformation phases declared** in a sealed transformation constitution | The pipeline governs its own repository (AI-17) | Open |
| P18 | **Read and write sets per operation**, conflict units, chained state roots | Safe parallel execution and a checkable order | Open |
| P19 | **Hash-chained evidence log** and an attestation that names its party | Evidence and attestation a third party can check | Open |
| P20 | **Profile completeness**, with environment and domain profiles | Every profile decides what its claims depend on | Open |
| P21 | **Secret inputs and an MCP binding.** `class: secret` on inputs; MCP as a binding at the interaction boundary | Sensitive data marked at the boundary; a second interaction protocol | Open |
| P22 | **Extensions:** erasure under an append-only record, a narrowing-only emergency path, separation of duties for governance change | Capabilities the standard does not yet require | Open |
