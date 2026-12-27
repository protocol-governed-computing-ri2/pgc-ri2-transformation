# RI-2 design

This document sets out the design of RI-2, a reference realization of the Open PGC Standard, with
every decision and its reason.
RI-2 writes its code in Rust by default, and realizes each component contract as a WebAssembly
component by default (D22). The numbered design documents beside this one state the design part by
part, and design 1b fixes every term. This document keeps the principles, the spine, the
determination contract, the lanes, and every decision with its reason.

The decisions in §2 and §2a and the build sequence in Part II keep the words of their time. Design 1b §9
maps each retired name to the name that replaces it.

RI-2 builds the human side first. People write down what the platform must do and what must hold.
Only then does RI-2 build the machines that compile and run what they wrote.

---

## Principles

Six principles govern this architecture. A design choice that breaks one of them is
wrong, whatever it gains.

**Principle 1 — Three sets, kept apart.** All content falls into exactly one of three sets.

| Set | Holds | Owner |
|---|---|---|
| **Authored set** | The recorded behavior for the platform and each business domain, plus the policy that judges it: profiles, constitutions and domain policy. Each lane writes its part in its own family (The Spine) | People |
| **Implementation** | The code behind each declared capability, built as components by default (D22) | People, following the declarations |
| **Produced set** | The snapshot, its projections, and the evidence of every decision | Machines. Nobody edits it |

**Principle 2 — People can read the authored set, and a person accepts it.** Every authored
artifact is readable and reviewable. The authored set is the official statement of what the system
does and what it must enforce. A machine may draft authored content, but a person must accept it at
a declared gate before it enters the set. Machine-drafted content records its source.

**Principle 3 — Nobody owns the produced set.** Construction builds the snapshot and its projections
from the authored set. Every activity that makes a decision writes evidence. Nobody edits produced
content. To change it, a person changes the authored set and the machines rebuild it. The same
authored set always gives the same results.

**Principle 4 — Behavior and policy stay fully apart from implementation.** An authored artifact
states what must happen and what must hold, but contains no code. It identifies the implementation
by the digest of the component's bytes. The implementation carries out a declared capability and
makes no decision by itself: each declaration holds every value or constant that can change an
outcome.

**Principle 5 — Rules come from the closure.** Policy, or governed state that an authorized
transition wrote, supplies every rule and every rule parameter. A requester never supplies one
(AI-2, SM-3).

**Principle 6 — One determination contract.** Every activity that decides returns the same record.
No consequence travels without its record (Part III).

---

## The Spine

People decide what the system must do and what must hold. Machines compile that decision and run
it. Authoritative artifacts are the only bridge between the two sides.

```text
HUMAN SIDE — one transformation engine, three lanes per system, one shared semantic model

                Policy lane               Behavior lane               Binding lane
   Platform    profiles, constitutions   platform mechanisms         boundary, realizations
   Domain      profile, constitution     workflows, contracts        grants, realizations
                      │                         │                           │
                      └─────────────────────────┼───────────────────────────┘
                AUTHORITATIVE ARTIFACTS — Markdown with YAML machine blocks
                                         │
MACHINE SIDE — mechanized and worker-neutral
          construction  →  snapshot  →  execution  →  evidence
```

### The lanes

The platform and each domain have three lanes: policy, behavior and binding. Federation policy is a
lane of its own, and holds what a federation composes (D152).

| Lane | Owner | Decides | Produces |
|---|---|---|---|
| **Platform policy** | Platform authority | What every platform under it must satisfy | Platform profiles (`6a`), environment profiles (`6b`), constitutions |
| **Platform behavior** | Platform designer | How nodes are organized and federated, containers and orchestration, the failure model, performance, scaling, environments | Platform artifacts |
| **Platform binding** | Platform architect | Which protocols reach the platform, how it knows a reader, and which component realizes each door | `PEIB`, `PEID`, `PERB`, `PEEO` |
| **Domain policy** | Business authority | The rules that limit business behavior, such as caps and thresholds | Domain policy artifacts and domain profiles (`6c`) |
| **Domain behavior** | Application developer | What a domain does | The domain behavior kinds (Part IV) |
| **Domain binding** | Business authority, through the domain's ledger | How the platform knows each actor, who may start each workflow, and which component realizes each transform and side effect | `DEID`, `DEGS`, `DERB`, `DEEO` |
| **Federation policy** | Federation steward | Which member releases compose, what each may ask of another, and the duties that bind them | `FPNP`, `FPMF`, `FPCN` |

**A lane is one track of one road** (design 1a §2.6). **The three tracks express three models of one
system.** Policy expresses the semantic model: the
states a record may hold, the transitions between them that the rules permit, and the limits that
always hold. Behavior expresses the kinetic model: the workflows that make those transitions happen,
and the order of their steps. Binding expresses the binding model: who may start each workflow and
in which role, the component that realizes each step, and the place that serves it. A transition's
permission is semantic, and its occurrence is kinetic.

### Rules of the spine

1. **One engine, every lane.** Each lane declares its own registers and rule sets. Every lane uses
   one transformation engine and one shared semantic model. The lanes are not separate compilers,
   so they handle refusal and evidence the same way.
2. **One lane, one family.** Each lane has a closed family of artifact kinds. Each kind belongs
   to exactly one lane. A kind shared by two lanes would mix their concerns.
3. **One format.** Every lane writes Markdown files with YAML machine blocks. These files form the
   authored set. The machine side reads nothing else.
4. **Policy judges behavior.** A behavior lane produces proposal `π` of
   `determine(S, π, C)`. A policy lane produces the closure `C` that judges it. The policy lane
   seals before the behavior it judges, and the binding lane seals after the behavior it binds.
5. **Domain policy narrows platform policy.** It never widens it.
6. **Two parties accept a profile change, as a change of its own.** The platform architect proposes
   every profile change through the platform policy lane. A domain-side party also accepts it: a
   domain architect, or the owner before any domain exists. The platform architect never accepts a
   profile change alone. A profile change never travels with the platform content it judges (NP-7,
   SN-7). The domain side relies on the profile's guarantees, so its acceptance is a condition the
   platform architect did not write. That makes the profile external to the platform that claims it
   (`6a` §6). Genesis takes its profile as an input.
7. **Configuration is not a profile change.** Adding a node to a multi-node platform changes where
   execution runs, not what it means (`6b` §1). The profile stays the same.
8. **One shared platform, autonomous domains.** The platform owns the eight state operations, and
   every domain uses them as the platform release it sealed on defines them (D104). Every other
   component stays with its owner: the platform owns its components, and each domain owns its own.
   A change to one domain's component leaves every other domain as it was. A platform change
   reaches a domain when the domain seals on the new platform release, through its own governed
   change, which needs no domain code.

### Policy and behavior

A behavior lane and its policy lane are neither peers nor parent and child. **Behavior claims
policy, and policy judges behavior.** One profile may govern many platforms (`6a` §8), and each
platform's behavior claims exactly one profile. Policy changes rarely, and each change re-judges
every platform that claims it. Behavior changes often and never touches the policy.

So the two stay separate lanes, with separate gates. One lane with two axes would let a single gate
accept a rule and the thing it judges in one change, and NP-7 forbids that. The designer still works
from one list: one platform ledger answers both lanes, and a machine splits it (next section).

### Dossiers, ledgers and seeds

A **dossier** is the set of documents that fully defines what a governed unit requires. People write it and
version it, and no snapshot ever admits it. Transformation reads one revision of a dossier and
produces lane artifacts from it.

A **ledger** is the dossier document a designer answers, through a worker. Every platform, domain and
federation answers one, through one process (design 4a, D28). A ledger starts as a
copy of its template, and lists every question with its answer. A platform ledger also lists every
option of each choice, chosen or not. Each question names the lane it feeds. A decision log beside
the ledger records each confirmed answer in the designer's own words. A change after the first
ledger is a change request, a diff against it.

A **seed** is what a machine writes from a platform ledger, one per lane. Only the machine writes seeds. When
a platform ledger changes, the machine writes the seeds again, and the platform reseals its policy, its
behavior and its binding, in that order. A domain ledger needs no seed: a machine generates the domain's
lanes from it (D13).

Dossier documents belong to no lane. They feed transformation and are not lane artifacts, so they
carry no lane code. Each governed unit's dossier has its own folder, `dossier/`. The authored set lives
apart, in `registry/<lane>/<KIND>/`, because a dossier is what a person asks for and a lane
artifact is what a person accepts. A platform's dossier sits in
`pgc-ri2-platforms/platforms/<platform>/dossier/`.
`tools/ledger/ledger_to_seeds.py` writes each platform ledger's seeds into `dossier/seeds/`.

### Order of sealing

**Each platform and each domain seals its three parts in order: policy, behavior, binding** (D41).
A federation seals one part, its manifest.

1. Construction judges the genesis proposal once, against the claimed profile. It then seals the
   platform's policy, its behavior on that, and its binding on that: three snapshots, each built on
   the one before. The last is the genesis, and it holds no business content.
2. Domain policy, then domain behavior, then the domain's binding arrive as three governed changes,
   each sealed on the snapshot before it.
3. Each snapshot before the last of a chain is partial: some member lacks a part. Only a complete
   snapshot runs.

### The snapshot

The snapshot is a Merkle tree. The root lists one member per governed unit. Each member lists its policy,
behavior and binding parts with separate digests. Each leaf holds one authored artifact, one
projection or one component. The projections sit beside the members. A realization binding
(`PERB` or `DERB`, D41) names its component's digest. Construction keeps that component as a
leaf, so the snapshot holds everything that runs (D25, RP1). The root describes the snapshot itself, and
the root digest is the snapshot's identity. So the identity covers every part of the snapshot, including its self-description.

Every node in the tree carries two things:

| Field | For | Rule |
|---|---|---|
| **Name** | People | The declared identity, such as `web_shop::DBWF_PLACE_ORDER`. People read and navigate the tree by name. No path or file name ever supplies a name (ID-1) |
| **Digest** | Machines | The hash of the node's canonical content. A machine computes it, and nobody writes one by hand. Editing prose or reformatting changes no digest |

Construction refuses two parts with one name (ID-4). Acceptance recomputes every digest from the
bytes and trusts no recorded value. People inspect the tree by name, and a checker verifies it by
digest. `pgc-ri2-snapshot/SPECIFICATION.md` fixes the bytes: canonical JSON (RFC 8785) for
every leaf and the root, SHA-256 for every digest, and the folder each snapshot's name gives.

**The produced set lives outside every repository.** Construction writes each snapshot to
`snapshots/` at the workspace's top, in the folder its name gives, and evidence to `evidence/` beside it. Git
keeps the recipe, the lanes and the proposal, and never the output. Sealing the same proposal again
gives the same identity, so a proposal names its baseline by identity and anyone can rebuild it.
One snapshot covers the whole platform composition: every lane and every domain composed into it.
Each governed change seals a successor, which names its predecessor as its baseline, and the
parts it changed.

**Construction tokenizes the snapshot at sealing (D21).** The `addresses` projection gives each
name an integer address. The `execution_plan` projection holds everything execution needs in those
addresses alone. Machines dispatch by address, and people still read by name. Both projections are leaves,
so the snapshot's identity covers them.

### Implementation and naming

The capability implementer writes the code behind every capability declaration. That code belongs
to no lane. It is the implementation set of Principle 1. The component checks in
`pgc-ri2-execution` test each component against its declaration, and the generator writes its realization
binding by digest from a passing check. Construction never runs a component and never reads a
record (D20).

The word **compiler** names a machine-side component only. The human side has lanes. The word
**profile** names the instrument of `6a` that sets limits. The word **platform** names the governed unit
that runs domains, which a platform profile governs.

---

## Part I — Approach

### 1. One sentence

**First write down what must be done, in artifacts people can read. Then build the machines that
compile and run it.**

### 2. Key decisions

| # | Decision | Arrives in |
|---|---|---|
| D1 | A machine computes identity over the canonical content. Prose and formatting change no identity | Slice 1 |
| D2 | Construction resolves each reference by looking its identity up in an index. It never locates by path, searches or falls back (ID-14) | Slice 1 |
| D3 | One determination contract serves every activity (Part III) | Slice 1 |
| D4 | Each rule names how conformance proves it, using the standard's four discharge classes: observational, structural, comparative and derivational (`7a` §7) | Slice 1 |
| D5 | The snapshot identity covers every part of the snapshot, as a Merkle tree (The Spine) | Slice 1 |
| D6 | Execution reads a sealed, complete execution plan | Slice 3 |
| D7 | Every capability runs as an isolated component (D22) | Slice 1 |
| D8 | Local governed state commits whole. External effects follow a declared protocol | Slice 3 |
| D9 | Interaction, inspection and external effects each pass through their own port | Slice 3 |
| D10 | Conformance is a purpose that a set of domains serves, with fixtures and an independent checker. The set can change, and there can be several | Later |
| D11 | A tool generates each invariant from one row of its constitution's decision table. Replaced by D16 | Slice 1 |
| D12 | Constitutions state every rule that spans artifacts as data, in a subset of CEL. Each reader holds one evaluator and no rule (`design/4c_design_condition_language.md`) | Slice 1 |
| D13 | A domain owner answers one ledger, copied from one template, and a machine generates both domain lanes from it. Nobody edits a generated element (Part VIII) | Slice 2 |
| D14 | A domain changes by a delta against a pinned predecessor ledger. Once sealed, a chain of deltas may be consolidated into one ledger that regenerates identical bytes | Slice 3 |
| D15 | A domain arrives policy first. Its policy is a change judged by the platform's policy, and its behavior a later change judged by its sealed policy. A change never carries platform policy, nor domain policy beside the behavior it judges. The domains authority, which the owner constitutes, governs every domain kind | Slice 2 |
| D16 | Each rule is one row of its constitution: the requirement is the obligation, and the row's condition is its assertion (`2f` §3, §4.1). No invariant artifact exists. A refusal names the row as `<constitution>#<requirement>` (§19a) | Slice 2 |
| D17 | Repositories follow the people who do the work. `pgc-ri2-platforms` holds every platform and `pgc-ri2-domains` every domain, each in its own folder. `pgc-ri2-transformation` holds the neutral tools, the shared catalogs and the documents. A content repository reads another only through a sealed snapshot (Part VII) | Slice 3 |
| D18 | Support staff's operational log is one platform facility. The platform's ledger declares what it keeps and for how long, and a domain only says what it contributes. The log is observational and never evidence (`3e` §2) | Slice 3 |
| D19 | Platform changes arrive in batches, each sealed in one genesis reseal, because every reseal makes each domain redraft its proposals. Slice 3's batch holds the operational log, the external-effect support (`PBEF`, `PBCS_MUTATE_EXTERNAL`, the intent and receipt store) and the record types `component_check` and `run_cases`. Standard conformance waits for a declared set of domains (D10, D20) | Slice 3 |
| D20 | Component checks run in `pgc-ri2-execution`, in the WebAssembly host that runs components, never in construction, which never runs a component. They run each component against its contract and the domain's run cases, and write a record named by its digest. Amended (step 8): construction never reads a record, because evidence is never an input to a determination (AI-15, EV-4). The generator writes a `DBRB` only from a passing record, and the `DBRB` names that record as provenance. The derivation measure, which decides nothing, proves each binding's digest matches a passing record that checked the same declaration. Amended: component checks are part of running any domain, and are not standard conformance. Standard conformance waits for a declared set of domains (D10), and no domain gets a design of its own for it | Slice 3 |
| D21 | Construction tokenizes each snapshot at sealing, as RI-1 did. It seals two more projections. `PPPJ_ADDRESSES` gives each identity in force an address from 1 and each word the plan uses an address from 100001, both in sorted order. `PPPJ_EXECUTION_PLAN` holds the operations and workflows: each step's inputs, handler and routing, written in addresses only, with each component named by its digest. Execution reads the plan and dispatches by integer. The interaction boundary, the evidence and the debug log translate through the addresses. This realizes D6 and the profile's claim `COMPILED_INVOCATION_RESOLUTION`, and keeps execution from planning structure (`3a` §3.1, EX-2, EX-7). Sealed in genesis `f31bd77c…` (step 9b). The runtime refuses a snapshot without them | Slice 3 |
| D22 | Components are core WebAssembly modules, run in the `wasmi` interpreter with fuel metering. Each component exports `memory`, `alloc(len)` and `run(ptr, len)`, and takes and returns canonical JSON. A transform imports nothing. A side effect imports only the host functions its contract names, such as `pgc.mutate_external`. Rust builds each component for `wasm32-unknown-unknown` with a pinned toolchain. RI-2 keeps execution simple and leaves the component model and other hosts to later work | Slice 3 |
| D23 | A side effect reaches the world only through the platform. The host offers two plain primitives: append to the platform's `intents_and_receipts` log, and append to the place a `DBRB` binds. It links them only into `PBCS_MUTATE_EXTERNAL`, a component that writes the intent, performs the effect and writes the receipt. A domain side effect imports only `pgc.mutate_external`. Each entry carries its intent id, the intent's position in the log, so no clock is read. The runtime reconciles an intent without a receipt when it starts (step 9). Machine-written state lives in a top-level `data/<domain>/` folder, beside `snapshots/` and `evidence/` | Slice 3 |
| D24 | Each workflow step declares its inputs (EX-7). For each input it names `request.<field>` or `<contract>.<output>`. Construction refuses a reference that resolves to nothing or to a value of another type. A transform outputs every value a later step needs, so Collatz's transform also outputs the start and the step budget it used (ledger C-2). `PPKC_WORKFLOW` gains the field, and `platform::PPCN_EXECUTION_MODEL#EX-7` refuses under `step_input_unresolved`. First sealed in genesis `1d4cf3df…`, and kept in every genesis since | Slice 3 |
| D25 | The runtime runs a request by name through the sealed workflow: the ingress's authorization, the check step's domain rules, then each component by the component its binding names, routed by outcome to an end. Construction and the runtime share one evaluator, `pgc-ri2-conditions` in `pgc-ri2-snapshot`. Each component is a component leaf of the snapshot, and the runtime refuses bytes whose digest differs. A request is written in canonical form without the YAML refusals of SPECIFICATION.md §1.3, because it never passes through YAML (§1.5). Step 9b moved the runtime onto the execution plan (D21) | Slice 3 |
| D26 | Every platform and domain folder groups its files by who writes them, in five folders: `dossier/`, `registry/`, `implementation/`, `construction_proposals/` and `verification/` (§21 rule 3). System folders use snake_case. No tool records a folder, so a move changes no identity, digest or record. The artifacts every platform shares sit once, in `pgc-ri2-platforms/registry/` | Slice 3.1 |
| D27 | Every run leaves a full record (EV-3). The runtime checks the execution plan when it opens a snapshot (EX-5, EX-14), and reads the plan with no defaults. A run that cannot go on stops with a closure failure (EN-9) and still writes its record: fuel run out with no `budget_exhausted` route, a trap, an unrouted outcome, a step with no component, or a rule that faults. The runtime refuses a request field the intent never declares. The execution record fits the shape `PPCN_EVIDENCE_ATTESTATION_PROVENANCE` defines, and `tools/evidence/check_records.py` checks it. A side effect's import links to the platform capability that declares it `serves` that import. The plan names the debug log and each operation's actors. The web edge answers only its own pages | Slice 3.2 |
| D28 | One process for every dossier, `design/4a_design_dossier_process.md`. Every platform and every domain answers one ledger, `CR_0_FULL_<TYPE>_LEDGER_<SYSTEM>.md`, copied from its template, `PLATFORM_LEDGER_TEMPLATE` or `DOMAIN_LEDGER_TEMPLATE`. The platform ledger replaces the checklist and keeps its closed options, `requires` and configuration items. A decision log records each answer as `explicit` or `carried`. X-3 holds what no question can hold yet, and keeps a ledger incomplete until the template steward resolves it. The platform designer stewards the templates, and a domain designer co-signs when a second voice is needed. A change is a diff, `CR_<n>_DIFF_<NAME>.md`, and a mechanical merge writes `CR_<n>_FULL_…`. The ledger's identity carries no version, so a merge changes no generated byte. The conversion changed no platform artifact: the genesis kept its identity | Slice 3.3 |
| D29 | Two folders take names that say what they hold and who reads them. `tools/` splits into four role folders: `ledger/`, `generator/`, `checker/` and `tests/`. Each system's `proposals/` becomes `construction_proposals/`, since construction is its only reader. Tool paths appear only in provenance prose and records, never in a sealed leaf, so every snapshot identity stays | Slice 3.3 |
| D30 | A sealed artifact names a record by the digest of its determinative part, never by the digest of the whole record. Each evidence file keeps its whole-record name, so every run keeps its own time and duration. A runtime binding, the derivation record and a `run_cases` record's `captured_inputs` all use the determinative digest. A `run_cases` record lists its execution files in its observational part, because those names hold the run's time. The time of a run therefore stays out of every snapshot identity (EV-5, EV-6), and a clean rebuild reproduces every file. Amends D20 | Slice 3.3 |
| D31 | A file's extension says who writes it. A person writes `.md`: one YAML machine block, and any prose that helps a reader, which no reader keeps. A tool writes `.yaml`: the machine block alone, under one comment line that names the tool and its source, and nobody edits it. Both are authoritative inputs to construction. The snapshot holds each artifact in its canonical JSON form, the one byte form a digest can name, and the inspector shows it to people. A platform's own folder sits under `pgc-ri2-platforms/platforms/`, beside the shared registry | CR_0 |
| D32 | A side effect may reach an outside system, a mail server first (platform ledger C6-3 to C6-6, domain ledger C-6). The platform has two doors: `PBCS_OBSERVE_EXTERNAL` serves `observe_external` and answers a question, and `PBCS_MUTATE_EXTERNAL` serves `mutate_external` and runs a change under intent, receipt and reconcile. A change ends `mutated`, `unchanged`, `not_mutated` or `unknown`; an `unknown` change gets no receipt, and the runtime reconciles it at the next start. A domain side effect declares what its place `reaches` and what it `asks`. The runtime opens a mail server from `data/<domain>/<place>.secrets`, which no snapshot, ledger, request or record holds. `pgc-ri2-mail` holds the IMAP and SMTP client, over TLS, and a stand-in server that run cases and component checks reach in place of Gmail. A plan lists an intent's inputs in sorted order, so acceptance derives the same plan from the canonical leaves | Webmail CR_0 |
| D33 | A domain release is one folder, the release package. Its root lists each member by digest: the chain of seals with every component as a component leaf, the dossier at the release's change request, the run cases, the derivation record and the records. The inspector verifies it, and renders each artifact's reading view on demand (D63), and the run cases run from it with nothing else. The package attests each runtime that ran its cases (`design/4d_design_release_package.md`) | P1 to P6 |
| D34 | A change request builds on its predecessor release. The build applies the diff, writes the next full ledger, seals each lane against the snapshot before it, and lists only the artifacts that changed. The release names its predecessor, and the verifier checks the whole chain. Construction keeps one successor of each snapshot in a system's chain, and refuses a second head (RP7). Each domain keeps its own chain, and every chain starts from one platform release | P5 |
| D35 | A change may remove an artifact. A proposal against a baseline lists `removes`, and construction judges the whole package again without it. Construction refuses a removal the baseline lacks, a platform artifact, one the change also proposes, and one that something still names. The build removes each artifact the ledger no longer implies | Instance 3 |
| D36 | No artifact carries a version. An artifact keeps its identity when its meaning changes, and the change arrives in a new snapshot. Construction admits an amendment against a baseline, then judges the whole resulting package again. RI-2 runs ahead of the standard here (`doc/PROPOSED_STANDARD_REVISION.md`, Changes 1 to 3) | Instance 3 |
| D37 | The runtime checks every commit against the declared identities and links: no two records share an identity, compared as `same_when` says, and no link breaks its cardinality. The generated component enforces both too, so the runtime is a backstop | Instance 3 |
| D38 | Five owner decisions take the simplest option. Policy and behavior seal separately, because a refused policy should stop the build before any behavior is drafted. A domain's package carries no platform prose: it names the platform release it stands on. The case requests, the input sets and the planted defects stay authored. A signed tag the owner makes publishes each release's identity (RP11, `tools/release/package_to_tag.py`) | Instance 3 |
| D39 | A profile whose genesis discharge names a signed manifest (A-7, A-15) has the operator sign every snapshot that claims it, and every node verify it before running anything. Construction signs at sealing with `--sign`, and acceptance, construction's baseline check and every runtime binary verify with `--trust`. The Ed25519 signature covers the snapshot identity, so it sits beside the snapshot, in `<store>/signatures/<identity>.json`, and changes no identity. The verifier names the key it trusts, as a reader names a certificate, so a new key needs no new profile. D199 gives each key its place (`pgc-ri2-snapshot/SPECIFICATION.md` §5) | Signed federated |
| D40 | A domain promotes to another platform by building its unchanged dossier on that platform's genesis. Its components keep their digests, and every generated artifact stays byte for byte the same except the domain profile, which names the profile it claims, and each runtime binding, which names its check record. Construction refuses a domain that needs a capability the target lacks, before anything runs | Signed federated |
| D41 | **Every system has three parts: policy, behavior and binding.** The binding part ties behavior to implementation and to the platform. It holds the component digest, the check record and the place on this platform, and it holds no business decision. It is not a lane: the four lanes stay, and the kind vocabulary declares each binding kind with `part: binding` and no lane. The domain's binding kind is `DERB`, execution runtime binding: `DBRB` becomes `DERB` with its contents unchanged. The platform gains `PERB`: the `binding: component:` field moves out of each `PBCS` into its own `PERB`. The place belongs in the binding because it names the platform resource that serves a declared effect, and ledger question M-1 already files it as binding. A new coherence law requires a binding's place to equal its capability's `effect.store` when the capability declares one. **One snapshot holds both systems as members.** The root lists a platform member and a domain member. Each member lists its three parts, and each part lists its leaves and has its own digest. The projections cover the whole snapshot. Each system seals its parts in order, policy, then behavior, then binding, and each seal records the part's digest and the digests of the parts that judged it. A refused part stops the build, as D38 requires. Each seal still writes a snapshot, which holds the parts sealed so far: a snapshot before the last seal of a chain is partial, and only a complete snapshot runs. The genesis seals its three parts as three snapshots, so a platform's chain and a domain's both take three seals. Promotion changes the domain's binding part and the profile claim in its policy part, and leaves its behavior part byte for byte the same. Amends D33, D34, D38 and D40, §16, "The snapshot" and `pgc-ri2-snapshot/SPECIFICATION.md` | Instance 4 |
| D42 | **A snapshot carries a name for people and its digest for machines.** The root declares the name, and the identity stays the digest of the root. A release is named `<platform>.<n>` for a platform, such as `local_unsigned.0`, and `<domain>.<m>@<platform>.<n>` for a domain on a platform, such as `collatz_conjecture.1@local_unsigned.0`. Each seal adds the part it sealed first: `local_unsigned.0:binding`. A proposal declares its release name, and construction names the seal. The platform release `n` stays `0` while the platform is in development. The domain release `m` is the number of the change request it builds: `0` for the full ledger `CR_0`, and `n` for `CR_n`, whose predecessor must be release `n − 1`. Packaging leaves the number alone, and promotion and rebase keep it. A name on a platform at release `0` is development, and rebuilding it replaces it. A name on a released platform binds one digest forever, and construction refuses a second digest under it, as ID-4 and RP7 refuse duplicates; a change then takes a new change request. A stable numbering for released platforms waits on idea P24. The layout follows the names (D61): `<store>/<platform>.<n>/genesis/releases/<n>/<part>/` holds a genesis seal, and `<store>/<platform>.<n>/<domain>/releases/<m>/<part>/` a domain seal. Each child of a platform release's folder holds one system, so no domain may be named `genesis`. `<store>/names.json` binds each name to its identity, and a release package carries its own. Acceptance check 1 finds the store from the folder the root's name gives, and compares the root's digest with the identity the index records. A proposal still names its baseline by identity, and the root records the baseline's name beside it. Signatures stay at `signatures/<identity>.json` (D39), a component is already named by its capability, and check records stay named by digest, since evidence holds no names. A release root carries the head's name without its part. Amends D34's baseline reference and acceptance check 1 in `pgc-ri2-snapshot/SPECIFICATION.md` | Instance 4 |
| D43 | **A store holds each artifact and component once.** A release has one folder, `<platform>.<n>/genesis/` or `<platform>.<n>/<domain>.<m>/`. It stores the artifacts and components its seals sealed, in `artifacts/` and `components/`, and each seal is a folder in it, `<part>/`, holding only its `root.json` and its projections, which differ from seal to seal. A seal stores a leaf only when no release folder down its baseline chain holds the same bytes, so a domain folder holds no platform leaf, and a change request stores only the leaves it changes. Acceptance finds each leaf in the seal's release folder first, then down the baseline chain through the names index, and checks its digest as before. Totality covers the seal folder and the release folder: a release folder holds only leaves a seal of it lists. The root's bytes do not change, so no identity changes. A seal folder now needs its store, and a release package carries its chain, so it still stands alone. A domain promoted to another platform stores its own copy, since its chain starts at that platform's genesis. Amends D41's self-contained seals and `pgc-ri2-snapshot/SPECIFICATION.md` §3.4 and checks 2 and 3. D61 moves every release of a system into one folder | Instance 4 |
| D44 | **A name mirrors the reference it rests on (law N1), and inspection shows each operation whole.** A workflow `DBWF_<NAME>` names its ingress `DBTI_<NAME>` and its egress `DBTE_<NAME>` (D60). A capability carries the name of the contract it realizes, a binding its capability's, and the check contract a workflow steps through is `DBCC_CHECK_<NAME>` of that workflow. Events and capabilities keep their own names, since one capability may serve several operations and an event names what happened. The law lives in the workflow, transport, capability and binding kind contracts, and construction refuses a breach. No null or placeholder artifact stands for an absence: the ledger decides it, and the operations view shows it. `platform::PBRO_OPERATIONS` answers, for one system, a row per workflow with every artifact it reaches by reference, the artifacts no workflow reaches, and for each column the ledger questions that decide it. The inspector's `/operations` page shows it as one table per system, a dash marking each absence. Settles idea P3 | Instance 4 |
| D45 | **Only a reader with standing reads, and only a declared proposer proposes (SM-13, AI-18, CA-13).** Three platform ledger questions set standing in the profile. A-24 says how the inspector identifies a reader: by an operator token, a file of 64 hex characters that only its owner can read, owned by the account that owns the snapshot. A-26 lists the reader classes that may read, `read_surface.readers`. A-25 lists who may propose a platform change and who may propose a domain change, `proposers`. The inspector determines every read against `readers` before it answers, whatever the reader connects from, and writes a `read` record of the read or the refusal into the evidence folder. A read record carries the reader's class as `principal` and the field that gave standing as `standing_ref`, and the answer about what was determined leaves read records out. The web page starts only with the token, prints one address that carries it, and keeps it in a cookie. A release check needs no token, since a stranger checks a release (AI-16). The condition `proposer_without_standing` in `PPCN_SEMANTIC_MODEL` refuses every candidate of a proposal whose `proposed_by` the profile leaves out, and conditions read the proposer as `proposer`. `signed_federated` declares readers operator, client and checker, and the token identifies only the operator, so it refuses clients and checkers until the platform can identify them. Closes the authorization leak, in which any local process read the genesis through `127.0.0.1`. Idea P25 holds the next step | Instance 4 |
| D46 | **A reader is a declared platform actor (idea P25, option B).** The platform admits a new kind, `platform_actor`, code `PBAC`, in platform behavior. The lane map writes one actor for each reader class A-26 chooses. Each actor names itself and says how the inspector identifies it: `operator_token`, `declared_name`, `verified_credential` or `not_identified`. A-24 sets the operator's method. A client or checker takes `declared_name` when A-24 chooses the name a caller gives, and `verified_credential` otherwise. `every_caller` takes `not_identified`. The profile keeps standing: `read_surface.readers` names actors by their word, and `read_surface.identified_by` goes. The profile names an actor by word, never by reference, because a normative artifact may not refer to a participatory one. A domain ingress names its actors the same way. The condition `reader_not_a_declared_actor` (CA-13) refuses a profile whose readers name a word no actor declares. The inspector identifies the reader as an actor first, then checks the profile's readers. A read record's `principal` is the actor's identity, such as `platform::PBAC_OPERATOR`. This inspector verifies no credential, so `signed_federated` still refuses clients and checkers. Per-read rules stay out (idea P26). The profile is where `6a` §7 keeps read policy, so a later rule per read may only narrow what the profile allows | Instance 4 |
| D47 | **A domain hashes a value with its secret through a third door, `keyed_hash` (C14).** A domain may keep a value it must compare but must not reveal, such as an email address another account may not reuse. Platform ledger C14-1 asks whether the platform offers keyed hashing, and C14-2 where it keeps each domain's secret. The capability map makes C14-1 `yes` imply `platform::PBCS_KEYED_HASH`, which serves `keyed_hash`. A domain side effect imports `pgc.keyed_hash` and hands the door `{"values": {<name>: <text>}}`; the door replies `hashed`, with each name and its hash. The hash is HMAC-SHA-256 of the value's UTF-8 bytes, keyed with the domain's secret, in lowercase hex. The host computes it, through one primitive, `pgc.secret_hash`, which it links into the door's component alone, so no component ever holds the secret. A transform imports nothing, so it never reaches the secret (D22). The secret lives in `data/platform/secrets/<domain>.secret`, 64 hex characters only its owner can read, outside every snapshot, ledger, request, record and evidence. The platform keeps it in its own folder, apart from the domain's places in `data/<domain>/`, so no place can share its name. The build writes it once for each domain on a platform that offers the door, as it writes the operator token, and the runtime hands it to the host. A replay that holds the secret gives the same hashes, so the door is `deterministic`. Component checks and run cases use a stand-in secret, `STAND_IN_SECRET` in `pgc-ri2-host`, so a case states the exact hash. Both platforms offer the door. Asked by PGSpec-RI1's take-2 for `web_wallet`'s email and handle fingerprints (its R-1) | Instance 4 |
| D48 | **A computation that uses the domain's secret is a side effect, not a transform.** D47 gave the platform's half of keyed hashing; this gives the domain's. A C-2 computation says what it reads in `reads_only`, one of two closed phrases: `its inputs`, the default, or `its inputs and the domain's secret`. The ledger check refuses any other words. The generator writes a computation that reads the secret as `DBCS_<NAME>`, realizing the same `DBCC_<NAME>` a transform would, with `effect: {reads: domain_secret}`, `determinism: deterministic`, `idempotent: true` and `imports: [keyed_hash]`; its workflow step is the same. The side-effect kind contract gains that effect, and a law in both directions: a side effect that reads the domain's secret imports exactly `keyed_hash` and is deterministic, and one that imports `keyed_hash` reads the domain's secret. The generator refuses, at stage 2, a computation that reads the secret on a baseline whose platform serves no `keyed_hash`, so the refusal D40 asks for comes before anything runs. Its binding's place is `domain_secret`. A developer writes its component and its `INPUT_SETS.json`, as for a transform; `check-component` runs it with `STAND_IN_SECRET`. A side effect links one door, so a computation that reads the secret reads no record: what it needs from the store reaches it from an earlier step (D24). A domain that keeps no state cannot use the secret yet. Amends D22 and D47. The kind contract changes, so genesis is resealed | Instance 4 |
| D49 | **A record type may be identified by a keyed address.** A C-1 `identity` that reads `the service assigns, as a keyed address` gives the object type `identified_by: keyed_address`. The store makes each identifier from its counter for the type: HMAC-SHA-256 of the counter, as decimal text, with the domain's secret (D47); the last 40 hex digits; and the letters in Ethereum's mixed-case check (EIP-55, Keccak-256), so the identifier is an Ethereum-form address. It leaves out Ethereum's `0x`, as `web_wallet`'s Ethereum account address does, because a record refuses a word that a YAML reader takes as a hexadecimal number (`pgc-ri2-snapshot` SPECIFICATION §1.3); a reader writes `0x` in front where it shows the address. The runtime gives the store the domain's secret from the platform's secrets folder; checks and run cases give it `STAND_IN_SECRET`. A store without the secret cannot assign one. A replay that holds the same secret assigns the same addresses, so EX-17 holds for a replay with the secret. The generator refuses a keyed address on a baseline whose platform serves no `keyed_hash`. Amends EX-17's identifier and D47 | Instance 4 |
| D50 | **The store numbers a field within a key.** A C-1 field may give `numbered_within`, other fields of its record. The object type carries it, and law S7 requires a whole number, within other fields of its type. On create, the store gives the field the next whole number, from 1, among the records of the type that hold the same values in the key fields; a component that writes the field is refused. A type whose records are never removed never gives a number twice. An identity may hold a whole number, and two identities compare its value as text. Amends D24: a value that needs both the store and the domain's secret is split, the secret's part to a computation and the count to the store | Instance 4 |
| D51 | **A created record may take fixed values.** An O-1 `affects` entry for a record the operation creates may give `sets`, each a field of that record and its value. The ledger check refuses `sets` on a record the operation does not create, or a field the record lacks. The store component writes the values with the record | Instance 4 |
| D52 | **A domain's execution records form a chain.** Each execution record names the domain's execution record before it, by digest, in its observational part, `previous`; the domain's first record leaves the field out, since a word such as `none` could be a request's own value, which no record may hold. The record field classification lists it. The platform keeps the head of each domain's chain in `data/platform/heads/<domain>.head`, beside the secrets and apart from the domain's places, and the runtime moves it once the record is written. `previous` is observational: it depends on what ran before, so a replay's determination stays the same (EV-6). `tools/evidence/check_chain.py` walks the chain from the head, and refuses a record that is missing, that does not hash to its name, that is no execution record, or that appears twice. Removing a record unseen is no longer possible without rewriting every record after it. D157 gives each subdomain a chain of its own. Amends EV-18's evidence | Instance 4 |
| D53 | **An event that carries nothing announces only on its own outcome.** An event that carries records announces when the run changed a record of each state it carries, as before. An event that carries nothing has no such gate, so it announces only when the run ends in the outcome of its own name: `DBEV_INBOX_LISTED` on `inbox_listed`. PGSpec-RI1 names each workflow's success outcome for its event (its D-33) and gives every workflow one event (its D-77). Before, a mail server's `no_such_page` or Collatz's `stopped_by_the_step_budget` also announced | Instance 4 |
| D54 | **A page past the last message is no such page.** The mail client's list answers `not_found` for any page after the first that starts past the last message, so the person sees "No such page." rather than an empty page. Page 1 of an empty inbox still lists nothing. The runtime already removes spaces at either end of a page, and takes an empty page as 1 | Instance 4 |
| D55 | **The mail page offers what the domain declares, as its declared actor.** `serve`'s mail page needs only a list operation. It links each message only when the domain can open one, offers the marks only when it can mark, and the send form only when it can send; the message page answers 404 without an open operation. Each mail operation runs as the actor the list operation declares, such as `mailbox owner`, and the name in the secrets file stays the person's name on the page and on the mail they send. `webmail` declares `mailbox owner` and admits any name, so it runs as before | Instance 4 |
| D56 | **A tool's folder names its stage, and its file name names its kind.** `tools/` holds `build.py` and one folder per stage: `change_request/`, `ledger/`, `lanes/`, `proposal/`, `evidence/` and `release/`, with `lib/` for what tools import and `tests/`. A transformation is `<from>_to_<to>.py`, a check `check_<what>.py`, a view `draw_<what>.py`. Shared code is a noun in `lib/`, such as `lib/ledger.py`, and each component is used under its own name. D29's role folders spread one stage across three folders, and their names mixed verbs and nouns. D56 replaces D29's folders | Instance 4 |
| D57 | **A later CR holds only what it changes, and the tools work out the whole.** The owner signs `CR_<n>_REQUEST_<DOMAIN>.md`, for `n` above 0, with only its new and changed elements. An element with a new id adds it. An element with an earlier id replaces that element's whole value and keeps its `since`, the change that added it. An element a CR leaves out stays as it was. Retiring an element takes an explicit mark, which the format adds when a change first needs one. An element's `from` names lines of the statement that holds it, and the tools qualify each line of a later CR with its CR, such as `CR_1:Q4.2`. `cr_to_package.py` composes the statements of `CR_0` to `CR_n` in order, by id, into the full package, `cr_<n>/package.yaml`. Nobody edits or signs the full package. It shows a newcomer the whole service, and the owner reviews the change beside it. `package_to_ledger.py` projects the full package, compares the projection with the previous full ledger, and writes `CR_<n>_DIFF_<DOMAIN>.md`. Nobody edits the diff. RI-2's build then runs as §32 says, and the full ledger `diff_to_ledger.py` writes must equal the projection. The build also seals the full ledger from scratch, in a store of its own, and compares each of its roots with the change's root. The two roots differ only in `name` and `provenance`, which hold the chain. The build refuses the release on any other difference, so every release equals a build from scratch, and no drift carries into the next change. The owner signs exactly the change, so a copied line cannot drift unseen. It amends PGSpec-RI1 D-17: each change gives a full package, which the tools compose | Instance 4 |
| D58 | **The lane map writes only what the kind contracts admit, and a check proves it.** People keep writing the kind contracts. A contract says what any platform may declare, and the lane map says what the template's answers give. Generating one from the other would loosen or tighten a rule the standard set, so both stay, and a check holds them together. `tools/lanes/check_lane_map.py` starts from a platform's seeds and changes one closed answer at a time. It skips a change the template's rules refuse, unless one more change to a question that requires it makes a pair the template allows. For each answer set it runs the generator's own rules and judges each artifact with the checker's field check. It reports an answer the template allows and the map refuses, and an artifact its contract refuses. Its first run found five gaps that no platform had met yet. The debug log lacked a rule for `no` (C12-1), and recovery for `yes` (C4-1). The interaction binding could write `not_applicable` (C7-2, C7-3). A request log could name a store class the platform did not offer (C13-2). The map gained the two rules and writes the interaction binding only with an interaction boundary (A-1). C4-2, C7-2, C7-3 and C13-2 gained template rules. No generated artifact changed | Instance 4 |
| D59 | **The author of a shared policy artifact writes only what its block cannot say.** This covers the platform's shared registry: the kind contracts, constitutions, projection contracts, authorities, kind vocabulary, admissibility table and record field classification. The block gives the rest, in the words every artifact of its kind shares. These are the header rows for kind, lane, authority and acceptance, and the rows each kind adds, such as a contract's kind, a constitution's standard revision and the lanes it applies to, or a projection's carried and omitted fields. They are also the sections the block decides: a contract's identity, governance, references, changes and projection, and a constitution's paragraph on how each requirement is enforced. `tools/lanes/draw_reading_views.py` writes each such artifact's reading view as the whole artifact, with each part the author left out in its place. With `--compare` it reports each part an author wrote that says only what the block gives. A part the author writes, such as a change that needs joint acceptance, replaces the shared words. Each view equals its file before the change, apart from line wrapping and, in eight kind contracts, wording: four claimed reference fields their block lacks, and four named two profiles where one judges. The 74 shared files drop 1,261 prose lines: 819 from the kind contracts and 442 from the rest. No leaf identity changes, since a leaf holds only its envelope and declaration | Instance 4 |
| D60 | **A workflow carries its intent.** Each intent paired with exactly one workflow, and both came from the same O-1 answer, so the two artifacts repeated one envelope, governance and provenance. The workflow now holds a required `intent` section with the fields the intent kind held: `operation`, `inputs`, `affects` and `works_out`. The platform no longer admits the intent kind or its code `DBIN`. The workflow kind contract keeps rules K1, K2 and K4. The workflow names its ingress and its egress, because an operational artifact may refer to a contractual one and a contractual one may not refer back (GO-5). A reader finds a whole operation from its workflow, and the execution plan finds an operation's workflow by the ingress it names. The runtime reads the inputs, their empty values and the changes it grants from the workflow. A run case names its workflow. The intent-and-receipt protocol of a side effect keeps its name | Instance 4 |
| D61 | **A store keeps one folder per system, and one folder per artifact.** Each child of a platform release's folder holds one system: `genesis/` or `<domain>/`, with no release number. The system's folder holds `artifacts/<namespace>/<KIND>/<NAME>/<m>.json`, `components/<namespace>/<NAME>/<m>.wasm` and `releases/<m>/<part>/`. Each artifact gets its own folder, named after it, and each version in it is named by the release `<m>` that first sealed those bytes. A release folder holds only its seals: each seal's `root.json` and projections. A person opens one folder to see a domain, and one artifact folder to see every version of the artifact. A domain with fifty change requests keeps one folder, not fifty. The rules of D43 stay: a leaf is stored once, acceptance finds it under the seal's release and then down the baseline chain, and it trusts only the digest it recomputes. Totality reads the system's folder: under a release's number, it keeps only bytes a seal of that release lists, and a file named by no release number belongs to none. A root lists names and digests, never paths, so no identity changes. The owner prefix of a federated domain (slice 3) renames the domain's folder and changes nothing inside it. `pgc-ri2-transformation/tools/lib/store.py` holds the same rules for every Python tool. Amends D42's layout, D43 and `pgc-ri2-snapshot/SPECIFICATION.md` §3.4 and §3.5 | Instance 4 |
| D62 | **Each dossier lists its files in one manifest.** `dossier/MANIFEST_<SYSTEM>.yaml` names the system, its decision log, the other files a release carries, and every change request in order, 0, 1, 2 and on, each with its full ledger, its diff from 1 on, and its signed request when it has one. The tools read a system's requirement files only through `tools/lib/manifest.py`: the build takes each ledger, each diff and whether a change is signed from it, `package_to_ledger.py` finds each earlier request and ledger in it, and packaging carries exactly the files it lists up to the release's change request, with the manifest cut there. A file's name decides nothing, so a change request may name its diff for its change, such as `CR_1_DIFF_WALLET.md`. `package_to_ledger.py` writes the entry of each change request it projects, and `check_cr.py` refuses a committed entry that differs from the projection. A system whose ledger a worker keeps by hand writes its manifest once, by hand. `manifest.py check` refuses a listed file that is missing, change requests out of order, and a dossier file the manifest does not list; it passes over what a machine writes from the listed files: `carry/`, `diagrams/`, `package.yaml` and `seeds/`. The manifest names files, and the evidence keeps their digests, in the derivation record and the release package. Amends D57's file discovery and the release package's requirements | Instance 4 |
| D63 | **Three layers, each with one job.** The snapshot holds what runs: its leaves, its components, its addresses, its execution plan and its indexes. The release package adds what proves it: the signed requirements, the run cases, the derivation record, the records and the attestations. The inspector renders what people read, on demand, and seals nothing: `inspect --view <identity>` on a snapshot and `inspect --release <package> --view <identity>...` on a release print each artifact's reading view from its leaf. The package holds no `views/`, so a rebuild cannot make two packages differ in a view. The authoring tool, `draw_reading_views.py`, writes the same view from the same block, and `tools/tests/view_cases.py` proves the two match byte for byte. It still writes the reading views of shared policy artifacts, which join each block with its author's prose (D59). Amends D33 | Instance 4 |
| D64 | **Each workflow announces exactly one event (law E1).** An atom tells one fact, on success (PGSpec-RI1 D-77). When several events always happen together, the atom tells one fact once per record type: one event replaces them and carries every record the fact touched, as `book_library`'s `book registered` carries the work, the book and the copy. When one could happen without another, the atom does two jobs and splits. An event that carries nothing takes the name of one of its workflow's outcomes, the only outcome it announces on (D53); an event that carries records announces when its records change, so its name is free. The ledger checker refuses a breach in O-4 (`catalogs/DOMAIN_LEDGER_LAWS.md`), and construction refuses one through two conditions of `PPKC_WORKFLOW` | Instance 4 |
| D65 | **RI-2's unit of capability code is the component.** A component is one core WebAssembly module that realizes one capability, the leaf the snapshot keeps under `components/`, and the digest a binding's `component` field names. Every tool, flag, folder and message says component: `ledger_to_components.py` writes the generated ones, `plant_component.py` plants a defect in one, construction reads them from `--components`, and the build keeps them in `component_cache/`. A planted defect names the crate it edits in `edit.crate`. "Module" names only WebAssembly's own core module, the Rust and Python language term, and the `module` key that sealed plans and records already hold, so no identity changes. Slice 4's larger unit, built with the WebAssembly Component Model, is the atom package | Instance 4 |
| D66 | **The inspector shows atoms by subdomain, and each stored record carries its record envelope.** Each row of `PBRO_OPERATIONS` is one atom: its workflow, ingress, egress, steps, capabilities, bindings and event, its `subdomain`, the record types it `reads`, and `reads_across`, those of another subdomain. The inspector's Atoms page groups the rows by subdomain and marks each read across one (design 2b §5). The record store keeps each record's envelope in `envelopes`, beside its fields: `revision`, `state`, `written_by`, the workflow and the run's interaction digest, and `snapshot` (design 3b §2.3). The runtime stamps it before it commits, and a component reaches only the fields, so no component or identity changes. `tools/evidence/check_envelopes.py` holds every stored record to it | Instance 4 |
| D67 | **Each check step runs at least one rule (law K9).** A check contract has no component. The runtime runs the request rules that the domain constitution states for the workflow's operation. With no such rule, the step would pass every request, so construction refuses it through a condition of `PPKC_WORKFLOW`. The rule guards the computing-domain generator, which writes a check contract for every operation, and any hand-edited workflow. Construction admits a contract that no workflow reaches, and the operations view shows it | Instance 5 |
| D68 | **One writer lays out every generated artifact from its kind contract.** `tools/lib/writer.py` renders the fields in the order each field definition's `position` gives, and refuses a field the contract does not declare or a required field left out. Each kind contract numbers its fields 1 to n at every level (law O1), and both readers check the numbering. The four generators hand the writer values, never text | Instance 5 |
| D69 | **An event states its meaning and subject, and types what it carries.** Each carried record is a reference to its object type, with the fields it brings along. An event that carries a record names its subject (V1). It carries only records its workflow changes (V2), and only fields their types declare (V3). An event carries no version: its shape changes in a new snapshot, and construction judges each listener against the snapshot it composes with (D36) | Instance 5 |
| D70 | **A workflow types each input that names a record, and names the record it changes.** An input named after a C-1 state holds a reference to that state's object type (I1). A workflow that moves a record from a state names that input in `intent.key` (K10). Both readers of the model, the ledger check and the generator, take the rule from `model_view.py` | Instance 5 |
| D71 | **Each binding gave its component a measured budget of fuel**: the most fuel any checked run used, times a margin of 64 the platform's `BUDGET` declared. The margin guessed how much larger real use is than a test. D88 replaces it | Instance 5 |
| D72 | **The platform declares one envelope for every logged event.** `PLATFORM_EVIDENCE` declares `event_envelope`. The runtime fills it on each event a log entry announces: `event_id`, the event, its time, the workflow, run and snapshot, the trigger, cause, actor and correlation, and the digest of what it carries. The run's identity is the digest of its request, the domain's chain head before it and the snapshot, so a replay gives the same identity. Each carried record keeps its declared fields as they stand at commit. `check_envelopes.py` holds every logged event to the declaration | Instance 5 |
| D73 | **An ingress holds the paths that start its workflow.** Each path is one `command` or one `event` (T1), and an ingress holds at most one command path. The command path holds what the ingress held before: the public name, the authorization and the normalization. An event path names its event and maps each input from a record the event carries, or a field it carries with that record (T2). Each path fills every required input of the intent and names no input the intent lacks (T1). Construction, the run-case tool and the runtime read the command path. Each execution record names its `trigger`, `command` until slice 2b starts runs from events | Instance 5 |
| D74 | **The inspector reports each component's fuel against its budget.** `PBRO_PROFILE`, which a platform lists when its capabilities carry deterministic budgets (C10-1), answers one row per runtime binding: the workflow and step its component serves, its budget, and the runs, median, 95th percentile and maximum fuel the execution records under the snapshot show. Fuel counts the same on every machine, so the same evidence gives the same answer. The inspector's Profile page shows the rows. `draw_meta_model.py` draws the meta-model from the sealed kind contracts alone: each kind a class, each reference an association, each law a constraint | Instance 5 |
| D75 | **A standing policy authorizes each run an event starts.** An event grants no authority. The ingress's event path names in `authorized_by` a domain constitution and the requirement of one of its rows. That row's `authorizes` names the operation and the event, by their names in the domain, since policy seals before the behavior it governs. A row may hold a condition `over: event`, which the runtime evaluates on each delivery. Law T3, a condition in `PPKC_WORKFLOW`, holds the path and the row together | Instance 5 |
| D76 | **Ledger question O-6 states which operation an event starts.** It names the operation, the event, each input from a record the event carries or one of its fields, an optional `holds` over the event with its `refuses_with`, and a `reason`. The ledger checker refuses a gap, an input the event does not carry, an operation that starts on its own event, and an operation that finds the caller's account, since a run an event starts acts for no caller. `ledger_to_policy.py` writes the constitution row, after O-2's rules, and `ledger_to_behavior.py` writes the event path. A change request states it as an `LS` element, and each event's `heard_by` names the workflows its `LS` elements start | Instance 5 |
| D77 | **The platform declares how it delivers events.** Section C15 of the platform ledger asks for the number of partitions, the attempts a delivery gets before it parks, and who releases a parked event. Its answers seed `PBLS`, the listener. Both platforms answer one partition, one attempt and the operator | Instance 5 |
| D78 | **The runtime's listener delivers a domain's events.** The runtime reads each event path from the sealed ingress, as it reads the command path, so the execution plan keeps its shape. After each request, the platform scheduler drains the domain's trail: one cursor per listening workflow and partition, partitioned by each event's subject. A run an event starts commits its records, its log entry, its delivery record and its cursor in one store write. A delivery record's key, the workflow and the `event_id`, drops a repeat. The `deliver` binary delivers on demand, releases a parked event, and proves a repeat drops | Instance 5 |
| D79 | **A declared outcome settles a delivery, and a stop counts as a failed attempt.** A refusal, by a rule or by the standing policy, completes the delivery. A run that stops is tried again within the platform's bound, then parked. A parked event holds the later events about its own record, and the others flow on. The operator's release delivers it and the events it holds, in order | Instance 5 |
| D80 | **Each run records what started it.** An execution record names its `trigger`, and a run an event started names its `cause`, the event's `event_id`. The standing policy's decision is among its rules. The run's own event names the first event as its cause, and keeps its initiating actor and correlation | Instance 5 |
| D81 | **A generated component writes a field of an optional input only when the request holds it.** The runtime fills every empty input, so a run always holds each field. A component check's input sets name only what they name, so one set of input sets serves every change request's version of a component | Instance 5 |
| D82 | **The key is the correlation.** An event path into a workflow that changes an existing record fills the workflow's `key` from a record the event carries, of the key's type, never from a field (law C1). RI-2 adds no `correlate` field, since `intent.key` already names the record the run advances. A missing record ends in the workflow's own `finds` outcome | Instance 5 |
| D83 | **A join is `when: {carried, in}` on an event path.** The listener reads the carried record's state from the store at delivery, and starts the run only in a listed state. Any other state settles the delivery as `not_taken`, with a delivery record and no run. Law W1 holds the record to one the event carries and the workflow reads or changes, and the states to its lifecycle. Each event a join waits on names the waiting record as its `subject`, so they share a partition | Instance 5 |
| D84 | **A deadline path lets time start a run.** It names the record type, a state it can leave, `after` in whole seconds, the standing policy, and inputs `from: record` (law D1). The constitution's row authorizes the operation `on_deadline` with the record and state, and law T3 covers both kinds of path. Ledger question O-7 asks for it, and the change request's `DL` element answers it | Instance 5 |
| D85 | **The platform scheduler raises time events, and it alone reads the clock.** After each request it raises each time event that has come due, in a trail entry of its own. A time event's identity is the digest of the record type, the record, the state, the time the record entered it and the seconds, so raising it again adds nothing. The listener delivers it like any event. A record that has moved on settles it as `not_taken`. A run it starts records `trigger: deadline` and the time event as its `cause`. `deliver --now` gives the scheduler a time | Instance 5 |
| D86 | **A run case and a scenario step name what their events start.** A run case's `delivers` lists, in order, the outcome of each run its own events start, or none when a join takes no step. The runner checks them, and a transition that only a listener takes counts as run when a case delivers it. A scenario step may name `delivers` too, and a step that names `time` lets time pass | Instance 5 |
| D87 | **`web_shop` proves waiting.** A unit carries its order's stage. Shipping joins on the pick, and an order left unpaid for an hour cancels itself and puts its unit back on the shelf. It pays before it picks, since an operation moves a record from one state; it keeps units, since a generated component does no arithmetic; and it prices in pence, since the canonical form refuses text that reads as a decimal | Instance 5 |
| D88 | **A run earns its fuel from the data it is handed.** Each binding declares `base`, `per_record` and `per_byte`. A run starts with `base` plus `per_byte` for each byte of its request. Each store reply adds `per_record` for each record and `per_byte` for each byte it hands back. The node's ceiling caps the total. A loop that calls no host function stops at what it started with (B1) | Instance 5 |
| D89 | **The component check measures the costs, and the build works them out.** The check runs each input set again three times: handed each listed record eight times; with each text input and each list eight times as long; and with each text the store hands back eight times as long. A text grows by its first character repeated before it, so names, addresses and numbers stay valid. The build takes each rate as the steepest rise over the runs that keep their set's outcome, as though that rate alone paid for it. A real record holds more structure than a test record, so a list's rise counts toward both rates. The base is the dearest run the check measured, and at least what any measuring run used beyond the rates. The run cases then run on these costs. A run that exhausts its credit is a defect, so the platform's `BUDGET` declares no margin | Instance 5 |
| D90 | **A federation is a fifth lane, federation policy (`FP`).** Two kinds hold it: `FPNP`, the profile, which names the federation, its steward and the platform whose policy judges it; and `FPMF`, the manifest, which names each member by its domain, its release and the identity of its sealed binding. Their contracts sit in the shared policy registry and seal in each genesis. A new authority, `PPAU_FEDERATIONS`, governs both. The federation owns only what composes, so it holds no domain policy, no behavior and no code | Instance 6 |
| D91 | **A manifest points to its members and copies nothing (laws F1 and F2).** Construction looks up each member's binding in the store, as it reads a baseline. The store must hold that identity under the member's release name, the seal must pass acceptance, and its release must stand on the platform release the manifest seals against (F1). Each domain appears once per version (F2) | Instance 6 |
| D92 | **A federation seals a fourth part, `manifest`, outside every platform.** `regression_suite.0@local_unsigned.0:manifest` names the federation's release and the platform whose policy judged it, and sits in `snapshots/federations/regression_suite/releases/0/manifest/`. A snapshot is complete, and runs, only when each member holds exactly the three runnable parts, so a manifest never runs | Instance 6 |
| D93 | **A federation has a dossier of its own, in `pgc-ri2-federations`.** Its ledger answers `FEDERATION_LEDGER_TEMPLATE`: F-1 names the federation, and F-2 lists each member by release. `ledger_to_federation.py` looks up each release's binding in the store, so nobody copies a digest. `build.py federation` checks, generates, seals and accepts, on members the store already holds. The inspector's Members page lists each member. The first federation, `regression_suite`, composes RI-2's six domains | Instance 6 |
| D94 | **A member hears another member's event only through the manifest (laws F3 and F4).** A domain marks an O-4 event `published` when other members may subscribe to it. A subscriber answers O-6 with `from`, the publisher's domain. The machine writes a `member_event` path in its ingress and a row of its own constitution that names `from`. The manifest lists each subscription as publisher, event and subscriber. Construction reads both sealed bindings from the store: the publisher must publish the event, a member event path of the subscriber must take it, and each field the path takes must be one the event carries (F3). Each member event path must be listed (F4). An input of a member event path may take a fixed text, `value`, in place of a carried field | Instance 6 |
| D95 | **The relay copies a subscribed event into the subscriber's trail, and the subscriber's listener does the rest.** `relay <manifest snapshot> --data <dir>` reads the manifest only from its sealed, accepted snapshot. For each subscription it appends each event the publisher's trail holds to the subscriber's trail, as `relayed_event` in an entry of its own, as the scheduler adds a time event (D85). It skips an event the trail holds already, by its `event_id`. The listener then delivers it like any event, and the subscriber's own constitution authorizes the run. The relayed event keeps the fields it carries, so the subscriber's trail holds them (KISS: no consent step yet) | Instance 6 |
| D96 | **Each question numbers its own constitution rows.** Rules of O-2 take requirements 1 to 100, standing policies of O-6 start at 101, and those of O-7 at 201. A change request that adds a rule, a listener or a deadline then leaves every other row's requirement as it was. Sealed behavior names each row by requirement, so a row that moved would break a behavior the change does not touch | Instance 6 |
| D97 | **A member joins or leaves through a manifest version.** A member joins when a version lists it, and leaves when a later one does not. Each version passes F1 to F6 on its own, and the earlier versions stay in the store, accepted. The generator refuses a version whose subscription names a member it no longer lists. D99 says how each version is numbered and what it seals on | Instance 6 |
| D98 | **A federation's scenario tells one story across its members.** `SCENARIO_<FEDERATION>.json` sits in the federation's `verification/`, and its people come from the cast, `CAST.json`. `run-federation-scenario`, in `pgc-ri2-execution`, runs each step on the binding the manifest names, in one process, then relays and delivers to each subscriber until nothing more crosses. Each step names its outcome and each delivery the relay causes. The runner writes `SCENARIO_REPORT.md` into `data/federations/<federation>/`, which must start empty | Instance 6 |
| D99 | **The federation's change number is its manifest version, and each version seals on the one before it (law F5).** `CR_<n>` of the federation's ledger seals `<federation>.<n>@<platform>.0:manifest`, as a domain's `CR_<n>` seals its release `n`. Version 0 seals on the genesis. Version `n` seals on version `n-1`'s manifest, which its diff names as its baseline, so the seal's root names the version it replaces. Construction refuses any other baseline. `build.py federation` builds each change in order, and `--version` is gone | Instance 6 |
| D100 | **Each member accepts the federation (law F6).** The domain ledger asks B-8: which federations may compose the domain. The profile carries the answer in `federations`, each by its word, so the domain seals before any manifest that lists it. Construction refuses a manifest whose member's sealed profile does not name the manifest's federation | Instance 6 |
| D101 | **A domain may be an authority of its own.** B-2 `authority`, with its basis, generates the domain authority, `DPAU`. The domains authority constitutes it, and the platform profile governs it, so it stands before anything that answers to it. Every other artifact the ledger generates names it as its authority. The envelope's `authority` may name an `authority` or a `domain_authority`. `web_wallet` and `web_shop` are authorities | Instance 6 |
| D102 | **Construction counts a manifest's authorities.** Each member answers to its own domain authority, or to the authority it is a concern of. Members under one authority make a composition. Members under two or more, each of which accepts, make a federation. `regression_suite` answers to three: the domains authority, `web_wallet`'s and `web_shop`'s | Instance 6 |
| D103 | **An erasable value never crosses (laws P1 and V4).** O-1 `affects` names in `erases` the fields a change erases from its record, each an optional attribute. The object type marks each such field `erased_by` its operation. No event may carry one. The trail keeps every event, and the relay copies events into other members' trails, so a value that can be erased stays in its record. The store's `erase` command drops the fields, and the runtime grants it as an update. `web_wallet`'s `forget user` erases a user's names and email address, and publishes `user forgotten`. The public key stays, since the wallet's account keeps it and derives its address from it | Instance 6 |
| D104 | **Eight platform state workflows alone read and change records, and rules leave code.** `CREATE_RECORD`, `READ_RECORD`, `UPDATE_RECORD` and `DELETE_RECORD` serve runs, and `CREATE_RECORD_TYPE` to `DELETE_RECORD_TYPE` serve the release process. The platform defines them once (`PBSW`), and every platform profile references the same eight. An atomic workflow's step is a component contract or a state workflow call, and a guard decides between its outcomes. The record type declares uniqueness, links and lifecycle, and the platform enforces them at commit. Instance 6 gave each workflow its own side-effect component, with its own contract, binding and crate, and each crate repeated about 240 lines of store glue around a few lines of rule: 43 side-effect components and about 11,900 lines of Rust across six domains. Most of those go, with their contracts, bindings and checks, and the rules they held move into declarations, as Principle 4 requires. The burden of correct storage moves upstream: one platform code base, verified once and hardened over time by the conformance suite's deepest cases, takes the place of a hand-written copy in every workflow. A new domain then adds declarations, and adds no storage code. A fix to a state workflow reaches every domain as each seals on the fixed platform release, through its own governed change and with no domain code to touch. Component transforms and true outside effects stay components (design 3a, design 3b) | Instance 7 |
| D105 | **A workflow step calls a state workflow by name.** A state step names its `state` workflow, its `record_type`, a `guard` of alternatives, the fields it `erases`, and for a read the fields it shows, `visible`, and for a selection `at_most`. Its outcomes route through the same `on` list a component step uses. The workflow kind contract checks each step against rules S1 to S9. An atomic workflow may have no component, and a domain with no component binds nothing: its behavior seal runs | Slice 1 |
| D106 | **A commit takes the store's lock and checks the store's revision.** A run that loses runs again from its inputs, up to three attempts in all, and then ends `unavailable`. The check covers the whole store, which is stricter than one check per record read. Uniqueness at commit compares text ignoring letter case and the spaces at either end | Slice 1 |
| D107 | **A request identity binds the caller, the operation and the input to the committed outcome.** `run --request <id>` stores the binding in the same commit. A retry returns the committed outcome and changes nothing. Other input under the same identity is refused. A closure failure binds nothing, so a retry runs again | Slice 1 |
| D108 | **The release brings the store's record types in line with the snapshot.** `ready` calls `CREATE_RECORD_TYPE`, `UPDATE_RECORD_TYPE` with the platform's migration, or `DELETE_RECORD_TYPE`. The platform migrates only safe changes: a new optional field takes its empty value, and a removed field leaves every record. A run refuses a store that a release has not readied | Slice 1 |
| D109 | **A record type may name its `key`, and the platform writes a view keyed by it.** After each commit, the runtime writes one view per subdomain that owns a keyed type, such as `data/web_contacts/contacts.json`. The record store stays the truth | Slice 1 |
| D110 | **No component reaches a record.** The host provides neither `pgc.record` nor `pgc.store_records`, so the platform's state workflows alone read and change records | Slice 1 |
| D111 | **`pgc-ri2-conformance` holds the regression.** Its `conform.sh` builds RI-2 from what people write, runs every case, applies the suite's test change request as a release, and reports the four measures. `.github/process/regression.sh` retires | Slice 1 |
| D112 | **Ingress checks each entry's type, and the platform normalizes declared fields.** A yes or no entry that is neither is refused before any rule runs. A field that declares `normalize: lower_case_trimmed` is stored and compared in that form, by uniqueness, guards and views alike. The store checks each stored value against its sealed type at commit | Slice 1 hardening |
| D113 | **A record type may declare one reservation across fields** (`reserves`). A value held in any reserved field is unavailable to every other record in any of them, at staging and again at commit | Slice 1 hardening |
| D114 | **A query enforces its filter policy, and may answer only yes or no.** `when_none: lists_nothing` returns nothing for an empty filter, `states` limits the selection, and `answers` returns only whether a record matches | Slice 1 hardening |
| D115 | **Each run returns one public response, built from its egress.** The CLI, the web edge, the scenario and replay show only that response. A request binding keeps its plain values and never a record's content | Slice 1 hardening |
| D116 | **A guard with no record tests only the caller** (rule S10). A create or a selection names only `caller_is` alternatives, and the runtime applies them | Slice 1 hardening |
| D117 | **The commit is the truth.** An attempt opens its store once for readiness, the request identity and every step. A run that does not commit shows nothing it staged. Views are written under the store's lock, a failed view is written again by the next run, and the evidence folder is checked before a run starts | Slice 1 hardening |
| D118 | **Run and event identities come from committed state.** A run's identity hashes its interaction, the snapshot and the store's commit sequence. No clock enters it | Slice 1 hardening |
| D119 | **Only a successor release changes a record type.** Readiness refuses a release whose chain of seals does not hold the release that established the type, and refuses a migration that drops a field until a change request declares one | Slice 1 hardening |
| D120 | **A domain build reprojects its signed CR first.** It refuses a ledger, decision log or case requests that differ from what the CR projects now | Slice 1 hardening |
| D121 | **The measures report only what ran, and both readers share fixtures.** Law coverage counts only a defect's explicit `law`. Controls are reported apart. Mutation detection says it is predicted. The checker and construction read the same YAML fixtures and condition cases | Slice 1 hardening |
| D122 | **One web interface serves the whole system, drawn from the declarations.** `serve` takes every domain release, readies each store, and routes each request to the domain whose operation it names; each domain keeps its own snapshot, store and authority. A person signs in by name, taken on trust until login. Their page offers each operation whose authorization admits that name, with one typed control per declared entry, and shows the egress's message and public response. A name that may list a domain's records reads its views. The server holds no code for any one domain, and the hand-built mail page retires | Slice 1 |
| D123 | **An interactive request is a step of the caller's run, and its reply stays there.** A workflow step may `ask` another member's interactive service contract, naming the reply fields it uses in `gives` (S1, S11). The platform runs the provider's service path at once, under a permit and the provider's own constitution, and the step ends in the reply's outcome, or in `no_reply` past `reply_within`. The reply's fields reach later steps of the run and nothing else: no trail, binding, public response, event, log or evidence record keeps them (design 2a §7.4) | Slice 2 |
| D124 | **The first service a domain builds fixes four gaps stage 1 left.** The domain template asks for O-1 `asks`, the interactive request an operation makes before it acts, and keeps `requests` and `asks` in the sentence a projection reads. A service contract is contractual, so it may name the constitution row that states its rule. A constitution row names a request by its contract's service word, as it names an event by its word, so policy seals before behavior. Ingress rule T1, and the workflow rule that holds each path to its intent, count `service` and `reply` paths | Slice 2 |
| D125 | **web_contacts' `CR_1` fixes five gaps a lifecycle change and a reference exposed.** A change that alters the policy may refuse the predecessor's behavior, which its head still holds. So the build's policy proposal removes every behavior and binding artifact of the domain, and the behavior proposal lists them all again. The chain stays one line, as RP7 requires. A workflow's `requests.takes` is a list of `field` and `from`, since the field language holds no open mapping. A read of one record may name `states`, and finds the record only in one of them (S9). The provider of an interactive or queued request resolves a `reference` input to its own record, and a read gives each visible field beside the record, so a reply can give one field. The run-case checker counts a request's provider in the log as vocabulary, not as a caller's content | Slice 2 |
| D126 | **The federation manifest permits each request between members, and feeds the asker.** The federation ledger asks F-4: each caller, provider and service the federation lets one member ask of another. The manifest lists each as a `caller` and a service `contract`. Construction checks both ends: F7 joins each permitted request to a caller whose workflow requests or asks the contract and to a provider that holds the contract and a service path for it; F8 refuses a member whose workflow requests or asks a contract the manifest does not permit it. Each member names the identity of its executable `seal`: its binding, or its behavior when it binds no component (D104). `run`, `deliver` and `serve` take `--federation`, the sealed manifest. The runtime then builds the asker from it, refuses a release the manifest does not pin, and opens each provider from the manifest's own store by its seal. web_contacts in its `CR_1` and web_mail_client in its `CR_0` each become an authority (decision 8) and accept the federation `web`, so construction reports the pair as a federation | Slice 2 |
| D127 | **The pair's recovery and privacy cases run on one platform, each on a store of its own.** `run_federation_cases.py` gives each case an empty store, the members' secrets and a stand-in mail server, and each case states its expected outcomes, deliveries, stages and send count before it runs. Four platform changes came with them. The caller takes a relayed reply only from the contract's provider, and only when it answers the latest request the trail made about the record; a forged reply settles as `not_taken` and runs nothing. `PGC_STOP_AT=<point>@<operation>` stops a process before a side effect, after it, or after the commit, as a crash would; only the cases set it. The stand-in mail server can take a message and lose its acknowledgement, so a send is uncertain. `serve` refuses a person who signs in with a domain's name. A case that the platform cannot carry yet names `open` and its reason: the runner reports what it observed and counts no failure | Slice 2 |
| D128 | **`pgc-ri2-domains` and `pgc-ri2-federations` retire before sweep 4** (the owner's decision, ahead of decision 10). Every live system lives in `pgc-ri2-conformance`. `template_to_schema.py` draws its worked examples from the conformance domains, so `CR_SCHEMA.md` names their digests. The examples for a computation's `ends` and `value` wait for a conformance domain that computes. The originals of web_shop and web_wallet stay in the archived GitHub repositories, for sweeps 3 and 4 to fetch. `ledger_to_components.py` writes a component only for an operation that reaches an outside system: the platform's state workflows alone reach records (D104), so its storage code generated components no host provides an import for | Slice 2 |
| D129 | **Every artifact names a role from design 2c.** The forward-deployed business architect, `forward_deployed_business_architect`, proposes each generated domain artifact in place of the domain designer, and platform ledger A-25 names it as the domain's proposer. The domain owner accepts each one as `<domain>_domain_owner`: the generators write that word whatever words B-1 uses, so no signed CR changes. The platform architect and the federation steward keep their words. Design 2c defines the roles: the governance, delivery and runtime kinds; one person may hold many roles; one platform per QoS class, which its platform architect signs off under the system architect; and the change request's parts, each led by one role | Slice 2 |
| D130 | **Construction checks each domain artifact's acceptor** (CA-13). CA-13's condition, renamed `principal_without_standing`, keeps its check on the profile's readers and adds one: a domain artifact's `accepted_by` must name `<domain>_domain_owner`. Platform and federation artifacts keep their own acceptors. The condition language gains `identity_namespace`, the part of an identity before `::`, in both readers, with shared cases. web_contacts plants a build defect whose generator names another acceptor, and the policy seal refuses it | Slice 2 |
| D131 | **The run's cause keys each side effect, and the log keeps a digest in place of the entry** (SF-03, SF-06, SF-19). The runtime works out a run's effect key from its cause or request identity, and the host keys the run's n-th entry with SHA-256 of `<key>:<n>`, so a run that runs again after a stop gives each entry the key it had. `PBCS_MUTATE_EXTERNAL` replays a key whose receipt says `mutated` or `unchanged`, hands an entry whose intent has no receipt to the place again, and opens an intent only for a new key. Each place checks the key first: a mail server looks for the key's message id in its sent folder, and a local place for a line with the key. The intent keeps the entry's digest, its key and its `asks`, and never the entry, so no address enters the log. The host gains the primitive `pgc.log_find`. A commit that writes also carries its execution record's determinative part as the store's `owed` part, and names the run. Every process runs `recover` when it starts: it reconciles each open intent, then publishes each owed record the domain's chain does not hold, marked `restored`. A mark keeps no message in its intent, so it stays open until its run asks again | Slice 2, close the pair |
| D132 | **One change may leave several states** (SF-07, SF-17). An O-1 `affects` entry lists in `from` every state a change leaves, and C-1 declares a transition from each. `PPKC_WORKFLOW` lets `from` hold a word or a list of two or more, and K2 checks a transition for each state in it, in both readers. The runtime grants the change as before and finds a record out of state when it stands in none of them. `check_cr.py` checks each `from` against the lifecycle. A single `from` keeps its form, so no existing artifact changes | Slice 2, close the pair |
| D133 | **web_contacts forgets a person at every stage, and asks no other member to forget yet** (`CR_1`, SF-07, SF-17). `forget contact` leaves registered, awaiting notice, notice failed and notice uncertain for deleted (D132). A notice that waits for a forgotten person gets no address, and its late reply finds no record and runs nothing. web_mail_client keeps nothing about a person (D131), and its trail holds only web_contacts' reference, which nobody can resolve once the contact is deleted. So the forget request a member acknowledges waits for the first member that keeps something about a person: web_wallet's identity, in web_contacts' `CR_2`, which also adds KYC. Version 0 of the federation `web` pins web_contacts release 1 | Slice 2, close the pair |
| D134 | **web_mail_client's release 1 changes only the notice's words, and a store never goes back to an earlier release** (`CR_1`, SF-08, SF-09). The notice's subject welcomes the person, and its text says that the email completes their registration. The notice contract stays as it was, so a request that waits when release 1 takes effect completes under it. Version 1 of `web` pins web_mail_client release 1 and seals on version 0. Activation keeps the release that activated a store, and refuses a release whose chain does not hold it, also for a domain that keeps no record type. The federation case runner starts a case on `--earlier`'s manifest, and an `upgrade` step moves it to the head manifest | Slice 2, close the pair |
| D135 | **Two platforms join over an HTTP link, under the manifest and a link key** (stage 6, SF-13, SF-18). `serve --federation <manifest> --peers <member>=<port>,...` serves one member from its own data folder. Each peer posts to `/federation/inbox` one item of its outbox, and to `/federation/ask` one interactive request. The runtime's `outbox` gives what a member offers: each event a subscription lists, each permitted request without its record, and each reply. Its `inbox` takes an item as the relay takes it on one platform: once, naming its sender, under the manifest, and it refuses a reused request identity with other content. A link key in each member's own `platform/links/<peer>.key` signs every post and every answer with HMAC-SHA-256, and a member refuses a post with no valid signature, from no peer, for another recipient, under no permit, or in another sender's name. Between requests each server raises its due time events, delivers its trail and pushes its outbox. `relay_with` keeps the one-platform transport unchanged. `run_federation_link.py` runs each case whose `transports` lists `link`, each member in its own process, and SF-01 to SF-04 hold on both transports. The link carries no TLS, so it stays on one host | Slice 2, close the pair |
| D136 | **web_wallet joins the federation: KYC acceptance enrolls an opaque user, and enrollment opens one ETH, one BTC and one USD wallet** (SF-20). web_wallet's `CR_0` claims its own authority. Its identity subdomain keeps the users: each User_ID, a keyed address the store assigns, holds web_contacts' reference for the person as a unique field, so a second enrollment is refused. No other record ties a User_ID to a person, and only web_contacts can work out which contact a reference names. The wallet subdomain hears `user enrolled` through three listeners, each starting its own operation (open ETH, BTC or USD wallet), because one workflow takes one delivery per event. Each operation takes `kind` as an optional entry whose `when_empty` is its own kind, and a rule refuses any other kind. A state step writes no fixed values yet, so `sets` waits. A wallet's address is an opaque account number until key handling arrives. web_contacts' `CR_2` adds `accept KYC`: the contacts administrator moves a registered contact to KYC accepted, records the KYC grounds, and in the same commit asks web_wallet to enroll the person under web_contacts' reference. Forget, list and verify take the new stage. Forgetting the contact makes its reference impossible to work out again, so no forget request goes to web_wallet. A forget inside web_wallet and a check that the operator's User_ID exists wait for state steps that find a record by a unique field and check a reference. Version 1 of `web` composes the three members under three authorities and permits web_contacts → web_wallet `enroll` | Slice 2, web_wallet |
| D137 | **A keyed address hashes its record type with the counter, and people drive the federation in their browser** (the drive). The store made each keyed address from the type's counter alone, so a domain's first user and first wallet shared one address, and a wallet showed its user's User_ID. The store now hashes `<type>:<counter>` with the domain's secret, so two types never share an address; D49 holds otherwise. web_wallet's wallet list shows each wallet's kind. `pgc-ri2-conformance/testdrive.sh` serves the releases of `web` version 1 over the link, each member in its own serve process on 127.0.0.1:7879 to 7881, with a stand-in mail server, on stores in `data/drive/`. One serve process that takes every member shows every page, and relays and delivers nothing, so the drive uses the link | Slice 2, web_wallet |
| D138 | **A person signs in once, and another member sees them only under its own reference**. A B-4 actor may name `signs_in_through`, another member and its service, and the actor artifact carries that service contract's identity (`PPKC_ACTOR`). When a person opens such a member's pages, the web edge asks that service with the person's sign-in name, on the member's behalf and under the manifest's permit, and the member sees the person only under the reference the reply gives. A person the service does not know reaches the member with no name, and a name an actor declares, such as `wallet operator`, reaches it unchanged. An interactive reply that declares `reference` gives the asker its own reference for the one record the run found, never the record's identity. Law F7 counts such an actor as asking the service, so the manifest must permit it and F8 refuses it unpermitted. web_contacts' `give pseudonym` finds a contact at KYC accepted by current email. web_wallet's `list my wallets` names `account: true` in B-5, a new template field: the platform finds the caller's account, the user whose contact reference is the caller's name, and the list reaches only the wallets that account owns, through the wallet's `object_owner: user`. Only an operation that names `account` looks up an account. An operation that names none, such as a run an event starts, names an owned record's owner itself and reaches every record its authorization admits. The wallet workflow never reads a reference; the platform resolves the person | Slice 2, web_wallet |
| D139 | **One server runs the whole federation** (plan decision 9). Under `--federation` with no `--peers`, `serve` relays what the manifest permits between the members it serves, raises each member's due time events and delivers each member's trail between requests, as a link server does for its one member. `testdrive.sh` serves the three members on 127.0.0.1:7879, and conform's front-door check drives registration, KYC and a person's own wallets through it | Slice 2, web_wallet |
| D140 | **KYC has two decisions.** web_contacts' `CR_2` adds `reject KYC`: the contacts administrator moves a registered contact to KYC rejected and records the KYC grounds, and web_wallet hears nothing. Verify answers yes after either decision, and forget and list take the new stage. SF-21 shows a rejected applicant gets no enrollment and no wallet | Slice 2, web_wallet |
| D141 | **An input may find its record by a field unique within the service** (law I2, `PPKC_WORKFLOW`). An O-1 input named after a C-1 state may name `by`, a field of that state unique within the service. Before the operation runs, the platform replaces the value given with the identifier of the one record whose field holds it. A value no record holds stays as given, so the run finds nothing. The execution record keeps the value as sent. web_wallet's `CR_0` uses it: `forget user` finds the user by the contact reference web_contacts sends, deletes the user, and leaves the wallets under the User_ID alone. A case that deletes the account's record removes that account, in check_cr and in the run-case generator | Slice 2, web_wallet |
| D142 | **A request listener may fill an input with a fixed value** (`PPKC_TRANSPORT_INGRESS`, law T2). A service path's input names a field the request takes, or a fixed `value` the serving domain chooses, never both. web_mail_client's `CR_0` serves `wallet notice`, which takes only web_contacts' reference, and its listener gives the subject and text. The words stay with the mailbox owner, and law K1 keeps web_contacts' change operation free of inputs it never stores | Slice 2, web_wallet |
| D143 | **The wallet notice, and a forget that reaches web_wallet.** web_contacts' `CR_2` listens for web_wallet's reply `user enrolled`: `request wallet notice` moves the contact from KYC accepted to wallet notice pending, and asks web_mail_client for the wallet notice. The reply `notice sent` moves the contact to wallet holder. Every other reply leaves it pending. `forget contact` asks web_wallet's `forget` in the same commit, and web_wallet refuses a reference that names no user. Version 1 of `web` pins web_contacts release 2, web_mail_client release 1 and web_wallet release 0, and adds both permits. SF-20 ends at wallet holder, and SF-22 forgets a wallet holder at both members | Slice 2, web_wallet |
| D144 | **An operation may find a second record it does not change.** For each record `finds` names beside the one the operation changes, the generator adds one read step before the change. The step shows nothing, and ends the run in the outcome `missing` names when no record has the identifier, or when the record stands in no state `in` lists. The runtime picks each step's record by the step's record type. web_shop's `CR_0` uses it twice: `add unit` finds the item, and `place order` finds the customer by wallet address (I2). The store itself checks no reference, so an operation that takes one names it in `finds` | Slice 2, web_shop |
| D145 | **A record may stay in its final state.** A change deletes its record only when it says `deleted` and moves the record to a final state. Any other change to a final state keeps the record. A shipped unit stays shipped, and a forgotten contact or user is gone | Slice 2, web_shop |
| D146 | **web_shop rehosts instance 6's shop, and every customer holds a wallet.** Its `CR_0` states the whole of instance 6's shop. The shopkeeper records a customer by a wallet address, which web_wallet shows the person, and the shop refuses an order from anyone else. Payment moves no money. A shopper is the person who signs in, and a customer is a shopper the shop recorded. The shop runs alone until web_contacts signs its shoppers in | Slice 2, web_shop |
| D147 | **A wallet holder signs in to web_shop, and owns their orders.** web_contacts' `CR_3` serves `shopper`: it gives web_shop its own reference for a person at wallet holder, and nothing for anyone else. web_shop's `CR_1` signs a shopper in through it. A person joins the shop once, and the platform makes them the owner of each order they place, so they pay for, cancel and list only their own. An order is its own record, unique on its unit, so a unit sells once. Time or the shopkeeper expires an unpaid order. In the ledger a case may name another person under a reference, when an actor who signs in through a member may call the operation. Version 2 of `web` pins web_contacts release 3, web_wallet release 0 and web_shop release 1, under four authorities | Slice 2, web_shop |
| D148 | **A wallet opens only under a user web_wallet knows.** The store checks no reference, so web_wallet's `CR_0` guards it: all four operations that open a wallet find the user first (D144), and the wallet operator cannot open a wallet under a User_ID nobody holds | Slice 2, web_wallet |
| D149 | **A security binding grants each way a workflow starts.** Each workflow has one `DESB_<WORKFLOW>` in the domain binding lane, outside the atom's membership. It holds one grant per trigger: the command, with the actors it admits by their words, its condition, refusal, account and owned records; and each event, request, reply or deadline, with the owner's reason. The ingress keeps only the mechanics of each path, and the constitution's rows drop `authorizes`. Construction matches each path to one grant (law T3, now in `PPKC_DOMAIN_SECURITY_BINDING`), and the plan names each operation's binding. The runtime starts a run only through a grant, so every domain seals its binding part. It supersedes the grant parts of D75 and D84 | Slice 2, step 3.3 |
| D150 | **A published release's change requests never fold.** An owner may fold a later change into an earlier one in place only while no instance has published a release built from either. Slice 2 folded web_mail_client's notice and wallet notice, and web_wallet's three later changes, into their `CR_0`, and grouped web_contacts' six into one change per federation path, since no store had run those releases. From instance 8 on, every new requirement goes into a later change, so a store that ran a release upgrades along the chain that built it | Slice 2, step 3.4 |
| D151 | **Every subdomain has a view, and only a full listing opens it.** After each commit, the runtime writes one view per subdomain that owns a record type, such as `data/web_wallet/wallet.json`. A type with a `key` keys its records by it (D109), and any other type by the record's identifier. The web interface offers a view only to a caller admitted to an operation that lists that subdomain's records without finding the caller's account, so a person who lists their own wallets never reads everyone's. The federation scenario writes its members' stores and views to `data/federations/web/` (D98) | Instance 9 |
| D152 | **Binding is a lane.** The platform and each domain have three lanes: policy, behavior and binding, and federation policy is a lane of its own. The kind vocabulary names each kind's `lane`, and the field `part` goes: `PERB` sits in `platform_binding`, and `DERB` and `DESB` in `domain_binding`. D41 kept binding out of the lanes because it held no business decision. Since D149 the security binding grants each way a workflow starts, with the actors and roles it admits and their condition, so the binding lane carries governed decisions of its own. Policy, behavior and binding express the semantic, kinetic and binding models of one system. Codes, folders and the order of sealing stay as D41 set them, and each snapshot keeps its three parts. Amends D41 | dev/9 |
| D153 | **A person signs in by link.** The web interface takes a person's email address alone, and mails a one-time link to it through the mailbox `--signin-mail` names. Only opening the link starts a session: the link works once, within fifteen minutes, and the browser's cookie holds only the session's random identifier. The session lasts until the person signs out or the server stops. A server with no sign-in mailbox signs no one in, and serves only what members send it. On a test drive, the stand-in that carries the links writes each letter it sent, and the server's outbox page shows it, so a cast address with no mailbox still reaches its link; a real deployment has no outbox. A principal is then proven, not merely named, and a cookie that names a person names no one. Amends D122 and D138 | dev/9 |
| D154 | **A domain's owner manages its role holdings on one page.** The web interface gives each person who owns a domain it serves a People and roles page: one grid per domain, a row per person and a column per role the domain declares, with each role's separations named. Each cell says whether the person holds the role, and its button assigns or revokes it through the same call as `roles assign` and `roles revoke`, so the platform checks the owner, the role and every separation, and writes a `role_change` record either way. The store keeps each holding under the domain's own reference for the person, so the page cannot list holders by name: its rows are the owner, each person who signed in since the server started, and each address the owner adds. A person who owns no domain sees no grid and changes no holding | dev/9 |
| D155 | **A workflow finds a contact by its current email, and the drive starts on a seed.** Since web_contacts' release 5, each workflow that names an existing contact takes the contact's current email address as its input (`by: current email`), and the runtime finds the one record that holds it. A person types an address they know, never a record number. `run --signed-in <address>` runs a request for the person who signed in with that address, through the same lookup as the web interface. The federation's scenario registers the ten people of the cast, decides their KYC, opens wallets, stocks the shop and leaves orders at each stage, and `testdrive.sh` starts each new drive on the stores it leaves. A drive keeps every change people make until `--fresh` reseeds it or `--empty` clears it, so a demonstration and slice 3's database both start from data that tells a story | dev/9 |
| D156 | **The interaction binding is a binding.** The interaction binding names the protocols that reach the platform's boundary, how the platform knows who an actor is, and who can reach it, so it ties behavior to the outside world. It moves to the platform binding lane as `PEIB`, and its answers, C7-1 to C7-3, fill a third seed, `SEED_BINDING_<platform>`. The transports stay in domain behavior: they carry what a workflow takes in and gives out, and the boundary constitution keeps each one free of any protocol and of any executable target (IB-1, IB-2). One test sets a kind's lane: a kind whose ends both lie inside the system's own motion is behavior, and a kind with one end outside it, a protocol, a person, a component or a place, is binding. No kind is evidential: a run produces what occurred, and nobody authors or seals it. Amends D152 | dev/9 |
| D157 | **Each subdomain keeps what its runs write, and its own chain.** Each subdomain that keeps record types has a SQLite database of its own: its types' records, envelopes and counters, and its own trail, commit sequence, request bindings, listener part and `owed`. `domain.db` keeps the readiness types, the release marker, the role holdings and the domain's own trail, where the platform writes time events and relayed entries. A run commits in its workflow's subdomain, so it writes one database under that database's lock, and two runs in different subdomains never wait for each other. A run's identity takes its subdomain. Each subdomain's execution records form one chain, with its head in `data/platform/heads/<domain>.<subdomain>.head`, and the domain's own place keeps `<domain>.head`. A run publishes its record under the subdomain's lock, right after its commit, and a commit that replaces `owed` first publishes what the last commit still owes. The listener keeps one cursor per workflow, partition and trail. The domain's request log is its trails taken together, with no order between two. The runtime refuses a store of an earlier layout. Amends D52 | Instance 9 |
| D158 | **A workflow may change every record of one owner in one run.** Closing a forgotten person's wallets changes three records, and one commit must hold them all. A change in the intent may say `every`, which names the required reference field that holds the owner. The key then names the owner. The run calls the state workflow once for each such record in the `from` state, and commits them together. No event carries such a record and no request is about one, because either would have to name a single record. K10 judges it. Widens D70 | Instance 10 |
| D159 | **A record frees its unique value in the states that no longer need it.** A field that is unique within a scope may list, in `held_in`, the states that hold its value. The store refuses a second holder only among the records in those states, so a cancelled order stays on record and its unit may be ordered again. A new record and every live state hold the value, and no transition takes a value back once a state frees it (S11) | Instance 10 |
| D160 | **A federation states its duties in a constitution of its own, `FPCN`.** The federation ledger asks F-5. Each duty names what it concerns, the action, the member and event that start it, the members it binds and the reply each one owes, the time allowed, its exceptions, and who answers for a missing reply. The starting member's own workflows carry the duty out: they ask each bound member, join the answers and watch the time. Construction refuses a duty the members' seals cannot do (F9), and two opposed duties over one member when neither names the other as an exception (F10). Extends D90 | Instance 10 |
| D161 | **Forgetting a person reaches every member that keeps a record about them.** web_contacts erases every personal detail of the contact and keeps the contact at forgotten under its identifier, so a late report still finds it. It keeps one forget request per bound member until that member answers settled, and the contacts administrator sees each request that waits longer than a day. A member answers settled whether or not it knew the person. When web_wallet reports an enrollment for a forgotten person, web_contacts asks it to forget them again. web_wallet erases its reference and closes the wallets. web_shop erases its reference and keeps the orders. A change into a final state may therefore erase the field that keys a record, and the record then leaves the view it keys (S1) | Instance 10 |
| D162 | **The change requests fold once more, for the rebaseline.** RI-2 takes the closed model design before its repositories become public, so no store outside this workspace ran an earlier release. Each domain's later changes fold into its `CR_0`. web_contacts keeps one later change, `CR_1`, the wallet and shop paths, so RI-2 still shows a full ledger beside a diff, and still upgrades a filled store. The federation keeps one manifest version for each of web_contacts' two releases. The fold keeps every element the changes composed, so it generates the registry RI-2 had before it, file by file, apart from provenance and identities. Each decision above names the change of its time. web_contacts' mail path, its administrator's role and its contacts found by email were `CR_1`, `CR_4` and `CR_5`, and stand in `CR_0`. Its wallet path, its shop path and a forget that reaches every member were `CR_2`, `CR_3` and `CR_6`, and stand in `CR_1`. After the rebaseline D150 holds again: a published release's change requests never fold. Amends D150 | Instance 10 |
| D163 | **RI-2's kinds take the names and the coordinates of the model.** The vocabulary gives each kind a level, a road, a track, a facet, a concept and a category. A kind takes the name of its concept, and puts its road in front when several roads have that concept, as `platform_authority` and `domain_authority` do. One kind definition (`PPKD`, before it `PPKC`) serves each concept, and a field may belong to some of its roads alone. Binding is the seventh category, and each track admits certain categories. The vocabulary also lists the seven kinds that runs produce, at level 0, without a code or a track: nobody authors one. Four kinds have a definition and no artifact yet: the identification and the evidence obligation of a platform and of a domain. Amends D152 and D156 | Instance 10 |
| D164 | **A relation has one owner, and construction counts it.** The artifact that holds the reference owns the relation, and the kind definition says how many sources may reach one target. The vocabulary lists each aggregate with its members and their counts. Construction refuses an egress no workflow uses, a workflow with no grant set, one event that two workflows announce, or a federation without a manifest. It counts the composition as proposed: an artifact refused for a fault of its own still counts, so one mistake gives one refusal. A rule that joins two tracks waits for the later one, because a release seals its policy first, then its behavior, then its binding | Instance 10 |
| D165 | **Each rule has one name, one condition and one home.** A rule of the standard has a row in the constitution that restates its part, and a rule only the model states has its row in `PPCN_MODEL_RULES`. A condition carries the name of the rule it checks. It lives in construction itself, in one constitution or in the kind definitions, and construction refuses a second home. A row refuses under a condition, or holds by construction and names the test that shows it or says why nothing can break it, or waits and says what for. Construction refuses a condition that no row names. A row that runs ahead of the published standard names the change that proposes it. An artifact refused in one round of checks stays refused, with every reason that round found | Instance 10 |
| D166 | **A domain's constitution lists its business capabilities.** It names those the domain requires and those it permits. Construction refuses a required capability that no workflow serves, a workflow whose capability the list leaves out (K12), and two workflows that serve one capability (K13). The list comes from B-5, which answers once for each operation, so a change inside an operation leaves the policy as it is | Instance 10 |
| D167 | **A record type lists its moves, and a workflow claims each one.** A move takes a record from one state to another. A transition is a move and the workflow that claims it, in `affects`. The record type no longer names the workflow that takes a move or erases a field, because policy never names behavior. Construction refuses a move that no workflow claims (K11), and a workflow outside the record type's subdomain (M2). The ledger still asks C-1 who takes each transition, and its checker compares that answer with O-1. K11 replaces M4 | Instance 10 |
| D168 | **A reference names an identity, never a word.** A grant names its actors, a path and a grant name their event, a side effect names the outside system it reaches, and a domain profile names the federations it accepts, each by identity. A reference whose target another member may hold says so, and the federation's manifest resolves it. Each ingress path has a name, and its grant carries the same name and the same trigger, so two grants never change places (T3) | Instance 10 |
| D169 | **A door is the one kind for what the platform offers a component.** A door is pure, or it observes an outside system, or it changes one. It replaces the platform's transform and side effect kinds. A side effect names the doors it uses, and its component may import those alone. An outside system is an artifact of its own (`PPOS`), which says what its answers are trusted for. Each component contract states its form, a check, a transform or a side effect, and exactly one thing of that form realizes it. The condition evaluator realizes every check, as a door with a binding of its own | Instance 10 |
| D170 | **Each binding says why its component is believed fit.** A realization binding names the record of a check its component passed, or a trust decision. A trust decision says what it covers, what its maker looked at and when to look again. The envelope says who decided. The environment profile and each outside system state theirs the same way. The platform architect makes the platform's trust decisions. Construction refuses a binding with neither ground | Instance 10 |
| D171 | **An authority governs only the kinds its jurisdiction names, a domain's authority included.** Construction judged only the platform's authorities before. It now refuses a domain artifact whose kind its own authority leaves out (CA-11) | Instance 10 |
| D172 | **The regression runs each test that a constitution cites.** The platform's planted defects, the baseline, construction and acceptance cases, the release package and the inspector now run in `conform.sh`, beside a check that each cited proof names an existing test. They ran by hand before, and some had gone stale unseen | Instance 10 |
| D173 | **An identification says how a principal is known, and what that proves.** Each actor of a domain has one (`DEID`), and so has each reader the platform can identify (`PEID`). It names the method, the credential, the member a sign-in goes through, the facts it proves, how long the proof lasts, and why anybody trusts it. The platform boundary lists each method it supports with the facts that method proves, and construction refuses an identification that claims more (G4). A sign-in through another member proves only what that member proves about its own people (F7). One person with two addresses is two principals, and the trust decision says so. On a test drive the outbox page shows every mailed link, so a sign-in there proves nothing, and only the owner runs one | Instance 10 |
| D174 | **A grant names the facts it needs about its caller.** B-5 states them, the constitution keeps them for each operation, and the command grant repeats them (G5). The runtime proves them before it looks at anything else (G6), so a caller who only states a name never learns who holds a role. It then checks the role, the inputs, the owner's account, the record's owner, the separations, the rules and the guard, in that order. `run --signed-in` proves an address, because the operator at the node speaks for the person. `run --caller` states a name and proves nothing. The digest of a repeated request covers what its caller proved, so a caller who proved less never reads an outcome kept for one who proved more | Instance 10 |
| D175 | **A command comes from a person or a role, and never from a member.** A member starts another's workflow by a service request, a reply or an event, so 13 workflows lost their command path. A command to one of them is a refused start. `verify person` became the interactive service `registration`, which web_contacts serves to web_fun. The runtime finds a grant by the name of its path (T3), and refuses a request from a member the grant does not name. Revises U2 | Instance 10 |
| D176 | **The constitution keeps acts apart.** B-9 states two kinds of separation. Two roles never go to one person (G9), or a role's holder may or may not act on their own record (G8). When a role may start a workflow that changes a record about a person, the constitution must answer, and construction refuses its silence (G7). A record type marks each field that names a person, and a check may compare the caller only with such a field, so nobody can forget the mark (S13). The runtime knows a holder by their sign-in name, and by the reference that the member they sign in through gives for them. When that member gives no answer, the run stops, because the platform cannot judge | Instance 10 |
| D177 | **Every arrival has an answer in every state.** A path that waits for an event or a reply takes it in some states of the record. Construction follows the lifecycle from the state in which the domain announced or asked, and finds each other state the arrival can meet. For each one, another path takes it, or the domain says that a later path starts the workflow, or why the arrival no longer matters (W2). A reply counts only for the latest request, so the walk stops where the domain asks again. The ledger asks for the answers in O-6, and the contracts state the reasons | Instance 10 |
| D178 | **A request identity lasts 30 days.** The platform answers how long (C15-4), and counts from the moment it first binds the identity. After that it refuses a repeat. It never drops a binding, so a late repeat never runs as a new request. The model lets a request name a shorter time, and RI-2 offers none yet | Instance 10 |
| D179 | **Every attempt of a run shares one identity.** The platform settles it before the first attempt, and the key of each outside change comes from it. A run without a request identity took a new key on each attempt before. A workflow that changes the outside world also rests on no record (X2): one run commits the decision, and its event starts the run that acts. The model also allows a workflow that does both and declares an outcome for a change that no longer fits. RI-2 keeps to the design the model prefers | Instance 10 |
| D180 | **An outside change can end uncertain, and the platform judges each answer.** A side effect that changes an outside system and is unsafe to repeat names its outcome for the case that nobody can confirm the change (X1). web_fun's log step gains one, and tells the player so. The runtime holds a component's answer to its contract, the outcome and each output, before any route takes it (EX-17). `external` decides which door a side effect uses. Only the door that changes something writes the note that recovery reads, so recovery never mistakes an observation for a change | Instance 10 |
| D181 | **Every circle of automatic starts passes through a deadline or a person.** Construction follows events and replies from workflow to workflow inside one release (W3). When a manifest composes members, it follows events, requests and replies across them, and refuses a circle under `permitted_crossing` | Instance 10 |
| D182 | **A record type marks its protected fields.** C-1 gives each such field one or more classes, in the domain's own words, such as `names` and `contact details`. A field that names a person, or that a workflow erases, always carries a class (P2). |
| D183 | **The constitution states every disclosure.** B-10 names a class or an outcome, the actor who may learn it, whether about themselves or anyone, and why. Construction follows each marked field to every actor a workflow shows it to (P3), and each outcome that tells that a marked value is in use (P4). It refuses a disclosure that opens nothing (P5). `themselves` holds only where a guard, or the caller's own account, limits the workflow to the caller. The mechanism that follows a value into logs, queues and kept answers comes later (R4). |
| D184 | **Registration takes only the address the person proved.** A create's guard may compare the caller with a value the step stores, and it answers before the search for a value in use (S10). A stranger therefore gets one sentence whether or not an address is registered (R17). The sign-in link is the mail to the address itself. A run case says `signed_in_as` when its person signed in with another address than the actor's sample. |
| D185 | **Construction compares a release with the one before it** (R14). A record type may change only in ways that every stored record already meets: a new optional field, a looser field, or a new state (S14). The platform's ledger now says so in C11-2, in place of "no schema changes allowed". The runtime still checks the store itself at activation. Between members, a manifest holds each request and each wait to the contract its provider seals (F7). |
| D186 | **A domain never edits its platform** (R26). A change that proposes a declaration of the platform holds nothing else, and the platform's own architect proposes it (P6). Until then construction sealed a domain's change that also altered the platform's delivery declaration. |
| D187 | **Every record holds only listed fields** (R15). The evidence content rule lists `restored`. The regression checks every evidence record it wrote. That check found two more faults, and both are fixed: a role's record held a name with a space where the rule allows one word, and a restored record left out its duration, which nobody measured and which now reads `unknown`. |
| D188 | **The model's 122 rules live in `catalogs/MODEL_RULES.md`** (R25). Each names the requirements of the standard it carries and the laws that plant its defects, and each row and law belongs to one rule. `check_model_rules.py` says what proves each rule, and at which stage, or what it waits for. |
| D189 | **The designs state the model, and the working lists are gone** (R34). Designs 1a to 4d use the names of the kind vocabulary, and design 1b lists each retired name with its replacement. The decisions and Part II here keep the words of their time. Design 3e is new: it holds consent, fitness, claims, verifiers, protected values and trust, and says which parts RI-2 builds today. Design 1a gains the proof obligations and the map of concepts, design 2a the comparison of duties and the three stages of leaving, and design 3b the five endings of a run. The uniqueness proof moves to `proofs/`. The ledger template calls an answer to O-6 or O-7 the owner's grant, in place of a standing policy | Rebaseline step 5 |
| D190 | **The model's five layers are Language, Rules, Specification, Execution and Binding.** Layer 1 was called Vocabulary and layer 4 Runs. The language holds more than names: a vocabulary, relations, a grammar, types and meanings. A run is one occurrence of execution. Business intent and requirements are inputs to the five layers. `PPKV`, the kind definitions and design 1b together hold the canonical vocabulary. No artifact, contract or rule changes, and Change 23 carries the names into the standard | Before rebaseline step 6 |
| D191 | **The listener reads a trail once for each workflow, and not once for each of its paths.** Until now each path of a workflow scanned the trail alone, and all of them moved one cursor. A later event for one path could move the cursor past an earlier event for another, and nothing ever delivered that one. Replaying the federation's story with late members showed it: web_contacts never read web_shop's answer to a forget request. Design 3c §7.2 was right, and the code now follows it. An event the operator releases also runs through the path it reaches | Rebaseline step 6 |
| D192 | **A record names every element whose rule decided.** A run or a role change that a separation decided left out the constitution that states it. `rejudge_records.py` now works out each decision again from its record and the sealed snapshot, and the regression judges every record it writes (SM-12) | Rebaseline step 6 |
| D193 | **What the runtime chooses for itself changes no record** (RT-5). `run-federation-scenario --vary` replays the federation's story with the members turned round, with every relay and delivery repeated, and with late members and late clocks. All four end with the same records | Rebaseline step 6 |
| D194 | **The uniqueness proof covers deletes** (R19), and `proofs/PREMISES.md` names the law or the test behind each of its premises. The regression checks the list. It runs no Lean, so a changed proof is refused until someone checks it and writes its new digest | Rebaseline step 6 |
| D195 | **Two boundaries gain a test.** The contract reader refuses a clause that names an identity a machine builds (TR-6). A request sent through a page leaves the same decision as one sent straight to the runtime, even when the page hides the operation (IB-7) | Rebaseline step 6 |
| D196 | **RI-2 goes public under Apache 2.0**, as the standard did. Each repository holds the licence and a notice. The three mailboxes the owner uses stay in the cast, the contracts and the cases. web_contacts' `CR_0` now says *state operation*, and the owner approved the new wording. The rebaseline plan retires, and `ROADMAP.md` lists what publication needs. Instance 10 waits until the designs and the standard settle | Publication |
| D197 | **`signed_federated` is the platform of the final baseline.** The five domains and the federation `web` run on it. It allows outside effects, on the terms `local_unsigned` stated. `local_unsigned` stays as an example that no regression, release or test drive uses. Each domain runs in one worker, and the deployment places that worker on a node, so no coordinator and no second worker for a domain exist | The final baseline, part 1 |
| D198 | **A platform promises things about roles, and each start checks them** (B-4, B-7). The worker role never reads the signing key. It adds evidence, and never changes or removes it. Only the boundary role accepts connections from outside. Roles on different nodes talk only over an encrypted link. The runtime refuses a start that finds one broken, and `promise_cases.py` plants each breach. The evidence check walks each chain of execution records (D52), so it covers no role change record. Until the link carries encryption, `serve` refuses a peer on another node and an address beyond this machine | The final baseline, part 1 |
| D199 | **Each operator key has one place, so nobody types it.** This replaces the places D39 gave. The build makes the private key once, in `signer/`, and writes its public key to `data/keys/`. Construction and every runtime binary look there, and refuse when the key is missing. A clean run keeps `signer/`. Acceptance checks the signature last, so a snapshot whose content breaks a rule names the rule. A release package carries its signatures | The final baseline, part 1 |
| D200 | **RI-2 follows the standard's `v2` draft.** Every constitution names the revision `v2`, and each requirement of the draft has one row: a condition, a proof or a stated gap. Three constitutions join, for composition and federation, records and transactions, and interaction. `PPCN_CAPABILITY` becomes `PPCN_COMPONENT`, and `PPCN_SEMANTIC_MODEL` becomes `PPCN_PGC_MODEL`, after their documents. The rules of the model take the standard's numbers, so `PPCN_MODEL_RULES` keeps two rows of RI-2's own, `name_mirrors_its_reference` and `proof_premises_hold`. It also keeps the conditions that join a whole release. *Link type* becomes *relation type*, `DPRL`. The ledger keeps its answer fields `link` and `ends_the_link`, so no contract and no approval moves. RI-2 declares open what it does not do yet, and builds none of it here | `v2` |

### 2a. Decisions from PGSpec-RI1

PGSpec-RI1 designed the CR format and the domain modeling rules before RI-2 took them in. Its
decisions keep their dash, `D-33`, apart from RI-2's `D33`. The tools and documents cite these:

| Id | Decision |
|---|---|
| D-3 | **The workflow is the unit of change.** The business defines each workflow and the domain's list of them. A check that finds a gap, such as a state nobody leaves, sends it back to the business as a question. Neither the analyst nor a machine adds a workflow on its own |
| D-4 | **A workflow is built from intents (IN), events (EV) and actors (AC),** and starts from one trigger: an intent, an event inside or outside the domain, or a timer |
| D-5 | **Workflows connect only through events.** One workflow never calls another. A record's lifecycle is shared across the domain, and a check over the whole domain keeps its transitions consistent |
| D-7 | **A domain's genesis is its profile and its genesis workflow, processed together,** into `<domain>.0`. The genesis workflow's trigger is an intent or an outside event. D-78 amends what it brings |
| D-17 | **The specification package is the baseline, and each change gives a full package.** Judgment turns the problem statement into the agreed package, and the package drives RI-2's ledger deterministically. D57 amends it: the tools compose the full package from each CR's change |
| D-19 | **Every domain keeps one append-only activity trail from genesis,** written by a capability side effect each workflow's contract calls, in the same save as the request. An entry holds its position, the time as an observation, the intent, the outcome, the identifiers touched and the events announced, and no personal details. The event ledger is the entries that announce an event |
| D-20 | **The specification package format is accepted:** one block per normative element, with its heading, fact line and two-letter kind prefix. design 4b holds it as revised since |
| D-33 | **Fixes from the first blind re-draft.** A workflow's success outcome takes its event's name. A DN block records a decision, and an RU block states a condition in `holds`. A field that is erased is optional on its record. The worker's own words take `accepted default` |
| D-36 | **Fixes from the second blind re-draft.** `CR_SCHEMA.md` states what a worker learns by trial, each fact by its RI-2 source and digest. A refusal is named `refused`, or starts `refused, `. An example that needs a later change is package-only and names that change in `runs_from` |
| D-39 | **Fixes from the third blind re-draft.** The check runs every run case through its operation's authorization and rules, and a case a rule stops shows that rule's message. Every tool refuses a block of the wrong shape by name. The schema shows a worked example of each answer's shape |
| D-46 | **`web_wallet` stays removable** until the owner declares PGSpec-RI1 stable: it stays out of `regression.sh` and at `CR_0`, unreleased |
| D-47 | **Fixes from the scratch probe.** Every authorization gives `refuses_with`. Every rule and every authorization refuses some run case. A run case names the earlier cases that reach its starting state in `after`, and the actor block names its caller in `sample_name`. Case requests come from the package, so it stays the one source |
| D-50 | **A computation that reads the domain's secret is a keyed computation,** a side effect through the platform's `keyed_hash` door, and the generator refuses it on a platform without the door |
| D-52 | **A created record may take fixed values** (`sets`), and an M-1 binding has its own package block, `BD-n` |
| D-56 | **A change's specification passes five steps:** draft, clarify, tabulate, generate and run thin. The owner signs off clarify and tabulate. Every line of the statement is numbered, so tables, packages and changes can cite it |
| D-57 | **A question's tier decides whether it carries a default.** A business-consequence question gets options and consequences, never a default. An entry that rests on the owner's own answer carries `decision` |
| D-58 | **One problem statement and one YAML package per change, and RI-2's domain ledger as it is.** Each line holds the owner's prose and the normative block under it |
| D-61 | **`web_wallet`'s `CR_0` clarify answers,** among them: the service keeps each issued handle's names part and number in plain form |
| D-63 | **The worker clarifies in the statement itself,** and each proposal or question stays there until the owner answers it in place |
| D-68 | **The package sits in the statement as YAML blocks,** one entry under the line it rests on, and a tool collects them into the package |
| D-77 | **Every workflow announces one event, on success,** reads and lists too. The order of the workflows binds |
| D-78 | **Genesis brings what its dependents need:** the root record for a domain that keeps records, or the value its dependents are shown |
| D-79 | **The domain modeling rules are accepted,** `MR-1` to `MR-25` (design 4b §9) |
| D-80 | **Webmail is rehosted as `web_mail`,** which replaced `webmail` once its last CR built |

### 3. Requirements the slices must meet

| Requirement | Standard | Met in |
|---|---|---|
| Resolution compares identities and never searches or falls back | ID-7, ID-11, ID-14 | Slice 1 |
| Every projection carries a declared disclosure view | PJ-1, PJ-3, PJ-6 | Slice 1 |
| Each element declares its category and provenance. The vocabulary authority sets up the kind registry | GO-1, GO-2, GO-5, KV-3 | Slice 1 |
| Construction checks coverage in both directions | EN-1 | Slice 1 |
| Transformation preserves content across phases | TR-11 | `seeds_to_platform_lanes.py`: every value comes from a seed or the lane map, and the regenerated lanes seal to the same identity |
| Construction checks that both sides of a governance relation agree | GS-2 | Slice 1 |
| An environment profile exists | `6b` | Slice 1 |
| A structural check verifies the execution tables | EX-5, EX-14 | Slice 3.2: the runtime checks the plan when it opens a snapshot (D27) |
| A refusal leaves nothing behind, by design | SM-7, AI-8 | Slice 3 |
| A domain profile exists | `6c` | Slice 2 |
| Each read declares its class, and read policy decides every read | IN-4, IN-12 | Later |
| Every rule is seen refusing | EN-5 | Each condition has a planted defect that it refuses (`tools/tests/refusal_coverage.py`) |

### 4. Working rules

- **Human side first.** Each slice starts with the lanes and their artifacts, then builds the
  machine side that reads them.
- **One slice at a time.** A slice runs end to end before the next one starts.
- **Apply the standard's invariants to our own code.** Fail hard. Use no fallbacks. Never discover
  anything by scanning. Use absolute identities, not paths.

---

## Part II — Build Sequence

Part II records how RI-2 was built, slice by slice, in the words of its time. Design 1b §9 maps
each retired name to the name that replaces it. The decision log in §2 keeps the same words for the
same reason.

### 5. Slice 1 — platform behavior and policy for the genesis snapshot

Slice 1 builds the platform from the human side to a sealed genesis snapshot. It holds no domain
content.

1. **Platform policy lane.** People write the platform profile, the environment profile and the
   constitutions, through transformation. Each constitution row is one rule (D16).
2. **Platform behavior lane.** People write the platform artifacts, through transformation:
   structures, schemas, surface contracts, and the `PBCT` and `PBCS` declarations.
3. **Implementation.** The capability implementer builds the components behind `PBCT` and `PBCS`.
4. **Construction.** A proposer hands construction a proposal in two parts, each entry named by
   identity and byte digest. The **closure** holds the claimed profile and every platform policy
   artifact. The **candidates** hold the platform behavior artifacts. Construction reads only what
   the proposal lists (GC-4). It establishes the closure first, and refuses the whole proposal if
   any part of the closure fails (SM-4). Then it judges the candidates, refuses any candidate of a
   policy kind (SN-7), resolves every reference, checks every platform rule, and seals the genesis
   snapshot. The proposal's digest is the construction record's `subject_ref`.
5. **Acceptance.** Acceptance recomputes every digest and checks the snapshot against its claimed
   profile.

Readability is slice 1's first acceptance test. A person reads and reviews what both platform lanes
produce. If a reviewer cannot read it, slice 1 is not done.

The hardest work sits in steps 1 and 2: the registers and gates of the two platform lanes. We do
that work first on purpose.

**A generator writes each platform's own lane artifacts from its seeds (TR-11).** In slice 1,
people wrote both platform lanes by hand, from the seeds. Those artifacts became the target the
generator had to reproduce, and it did: `tools/lanes/seeds_to_platform_lanes.py` applies the rules of
`catalogs/PLATFORM_LANE_MAP.md`, and the 12 artifacts it writes seal to the same identity. It also
writes the seven read operations for each platform, each governed by that platform's profile, and
the capability map decides which ones a genesis lists. The policy artifacts every platform shares
sit once, in `pgc-ri2-platforms/registry/`, and a platform's answers select them. Only a platform's capability side effects stay authored, because each binds that
platform's own component.

### 6. Validation in slice 1

Slice 1 runs nothing, but two checks still validate it.

| Validation | What it proves |
|---|---|
| **Admission and refusal** | Construction admits the authored set, and refuses a planted set of bad content with a refusal record for each |
| **Acceptance against the profile** | Genesis meets the profile it claims (SM-11) |

Slice 1 closes when genesis refuses every planted defect and names the right rule for each.

### 7. Slice 2 — domain implementation

Slice 2 designs the first domain, generates its lanes and seals it on the genesis platform. The
first domain is `collatz_conjecture`. It passes through the domain policy and domain behavior lanes
as a governed change against the genesis baseline, and construction admits and seals it. Under
rule 8 of the spine, the domain owns its own `DBCT` and `DBCS`. Slice 2 closes after step 7 of the
domain design's build order: the domain is designed, generated and sealed. Slice 3 runs it.

**The domain owner writes one ledger** (D13). Its template asks every domain the same questions,
and a machine generates both domain lanes from the answers. Part VIII gives the design.

**It carries bad content too.** Each domain-lane rule has a breaking case that construction or
execution must refuse. A suite of good cases alone proves only the happy path.
`tools/lanes/ledger_to_run_cases.py` checks every case against the generated rules before any component
exists, and requires each rule to hold in one case, refuse in another, and be missed when removed.

**Every domain is a domain.** RI-2 gives no domain a special role in its design. A domain's
README states its purpose. Testing conformance is one such purpose, and a set of domains serves it.
The set can change, and there can be several. Whether `collatz_conjecture` belongs to such a set is
decided later, perhaps alongside other domains.

**Running a domain proves only what observation proves.** The structural, comparative and
derivational classes (`7a` §7) need checks over the snapshot and an independent checker. A domain
that runs proves that the platform runs that domain. It does not prove that the platform conforms.

### 7a. Slice 3 — running a domain

Slice 3 runs the first domain on the genesis platform. `pgc-ri2-execution` holds four parts:

- the WebAssembly host;
- the component checks, which test each component and run every run case (D20, D22);
- the runtime, which runs a request through the sealed execution plan (D21, D25);
- the web edge, `serve`, which offers each operation as a form on `127.0.0.1:7879`.

A domain side effect reaches the world only through the platform's effect component (D23). Collatz
runs from a browser and writes its result log, the platform's intent and receipt log, the debug
log and one execution record per run. Collatz meets all three measures of completeness:
declaration, derivation and verification.

### 8. Later slices

Each later slice adds a domain or a capability the domains need. The master list of platform
questions is the platform ledger template (D28), and the generator that turns seeds into the
platform lanes exists (TR-11). Five domains came first:

| Domain | What it added |
|---|---|
| `collatz_conjecture` | The first domain: one operation, a computation and an append-only log |
| `address_book` | State: object types, links, lifecycles, and generated store components; one event per operation, each on its success outcome (D53). A test domain |
| `web_mail` | An outside system, reached through the platform's two doors (D32), as a chain of signed CRs that hold only their change (D57). It replaces `webmail` |
| `book_library` | The breadth test: ten operations over three linked objects, every component generated (§27) |
| `web_wallet` | Two subdomains and a read across them, as a release chain of two signed CRs, with a transform a developer wrote (D34). It also builds on `signed_federated`, the second platform, unchanged (D40). It replaced `crypto_wallet` |

---

## Part III — The Determination Contract

### 9. Why one contract

The Semantic Model treats transformation, construction and execution as one schema:
`determine(S, π, C) → Δ`. It applies this schema to three subjects (`1b` §10). Separate record
formats would force each checker to learn each activity. An activity that recorded nothing would
leave no facts to check. RI-2 therefore defines one contract before any activity exists.

### 10. The contract

The **determination contract** defines the record every activity returns and the class of each
field. It holds no policy and makes no decision.

```text
DeterminationRecord = {
    record_type:     transformation | construction | acceptance | execution | derivation
                     | component_check | run_cases,
    consequence:     ADMITTED | REFUSED(obligation) | REFUSED(closure_failure),
    governing_ref:   where the closure came from,
    subject_ref:     what was determined,
    input_ref:       what was proposed,
    closure:         [ governing element, authority ],
    rules_supplied:  [ obligation identity ],
    results:         [ obligation identity, result, violations ],
    resulting_state: what the consequence permitted, and that nothing else proceeded,
    captured_inputs: [ captured input identity ],
    path:            the steps execution took, for an execution record only,
    observational:   fields the classification declares observational,
}
```

| Activity | `governing_ref` | `subject_ref` | `input_ref` |
|---|---|---|---|
| Transformation | The baseline snapshot | The dossier revision at its phase | The dossier revision |
| Construction | The claimed profile | The proposal digest | `<proposal>@<baseline snapshot>` |
| Acceptance | The claimed profile | The snapshot | The snapshot |
| Execution | The claimed profile of the snapshot that runs | The digest of the interaction: the operation, the caller and the request | `<request digest>@<snapshot>` |
| Derivation (Part V) | The authored registers | The generated artifact field | The ledger |

`governing_ref` names an artifact identity, as the record shape
(`PPCN_EVIDENCE_ATTESTATION_PROVENANCE`) requires. A snapshot's identity is a digest, a different
form of identity (EV-15), so `input_ref` carries the
snapshot. The execution record's `closure` lists every artifact the run read its rules or steps
from, each with its authority. Its `environment_readings` name the condition evaluator by the
digest of its source.

The contract sets four rules:

1. **The consequence and the record are one value.** No activity can return a consequence without
   its record.
2. **A refusal gets as full a record as an admission** (EV-3).
3. **The record tells a closure failure apart from a rule refusal** (EN-9). It says which one
   happened.
4. **Every field has one class.** The evidence content rule, `PPEC`, marks each field as
   determinative or observational, for every record type. The platform writes no field it leaves
   out.

`captured_inputs` names every captured input the determination used (EV-18). Each captured input
lives in its own record, and the determination record points to it (`3e` §5.3). `path` records the
steps an execution took, so a checker can compare them with the snapshot (EV-1, EX-15). Both fields
are determinative.

### 11. Showing that the contract is common

A shared crate does not prove a shared schema. The conformance suite shows it in two ways:

1. **One set of fixtures, several activities.** Where a fixture fits more than one activity, the
   suite runs it through each and compares the determinative content of the records.
2. **Classification by substitution.** The suite varies every observational field across runs and
   checks that no determinative field changes. A field that fails moves to the other class.

### 12. Closure at execution

Execution needs to know which closure applied. One option names the whole sealed snapshot, because
the snapshot is the only source of governed behavior (SN-10). The other option has the snapshot seal
a closure for each subject, which execution reads without working it out. RI-2 takes the second
option: the execution plan (D21) seals, for each operation, the workflow, its steps, its rules and
its components. Execution reads the plan and works nothing out.

---

## Part IV — The Lane Families

### 13. The domain behavior lane

**The domain behavior lane holds nine kinds.** The machine generates each one from the domain's ledger,
people read and review them, and construction judges them.

| Code | Kind | What it states |
|---|---|---|
| `DBAC` | Actor | Who may act: a person, a role or a member |
| `DBWF` | Atomic workflow | One business decision: its intent, its steps, and where each outcome goes |
| `DBCC` | Component contract | One step's inputs and declared outcomes, and its form: a check, a transform or a side effect |
| `DBCT` | Transform | A computation that realizes a contract |
| `DBCS` | Side effect | An action outside the run, such as sending mail, that realizes a contract |
| `DBEV` | Event | The fact a committed run announces |
| `DBSC` | Service contract | A request the domain serves for other members, and its replies |
| `DBTI` | Ingress | Each path that starts the workflow |
| `DBTE` | Egress | What each outcome returns to the caller |

**The domain binding lane holds four.** `DEID` says how the platform knows each actor, and which facts
that proves. `DEGS` grants each way a workflow may start (D149). `DERB` names the component that realizes
a transform or a side effect, its cost, and why it is believed fit. `DEEO` states a claim and what
settles it, and no domain has one yet.

### 14. Concepts that several roads share

One concept has one definition, whatever road it appears on. Each road keeps a kind and a code of its
own, because each has its own owner.

| Concept | Platform | Domain | Federation |
|---|---|---|---|
| Profile | `PPNP` | `DPNP` | `FPNP` |
| Authority | `PPAU` | `DPAU` | |
| Constitution | `PPCN` | `DPCN` | `FPCN` |
| Identification | `PEID` | `DEID` | |
| Realization binding | `PERB` | `DERB` | |
| Evidence obligation | `PEEO` | `DEEO` | |

The three profiles, and a federation's constitution, keep definitions of their own, because they state
different things. The other concepts share one definition each.

### 15. State operations, doors and domain components

Storage works the same way in every domain. Computations and outside effects differ from domain to
domain. Rule 8 of the spine follows that line:

- The platform behavior lane declares the eight state operations once (`PBSW`), and every domain
  calls them (D104). One verified copy serves every domain, and the burden of correct storage sits
  with the platform.
- The platform behavior lane declares each door (`PBCS`): what the platform offers a component. A door is
  pure, or it observes or changes an outside system (`PPOS`).
- Each domain declares its own `DBCT` and `DBCS`, for its own computations and outside effects.
  Domains share no component library, so a change to one domain's component stays in that domain.
- A domain adopts a fixed state operation when it seals on the platform release that carries the
  fix. Its own governed change carries the adoption, and needs no domain code.

### 16. Kind codes

Every kind code has four letters: two for the lane, then two for the kind. The code starts the
artifact's name, as in `web_shop::DBWF_PLACE_ORDER`.

| Lane | Prefix | Codes |
|---|---|---|
| Platform policy | `PP` | `PPNP` platform profile · `PPEP` environment profile · `PPKV` kind vocabulary · `PPKD` kind definition · `PPEC` evidence content rule · `PPAD` admissibility table · `PPDV` disclosure view · `PPAU` authority · `PPCN` constitution · `PPOS` outside system |
| Platform behavior | `PB` | `PBSW` state operation · `PBPL` placement · `PBSH` scheduling · `PBST` storage · `PBRC` recovery · `PBCS` door · `PBEF` external effects · `PBDY` delivery · `PBED` evidence store · `PBDL` debug log · `PBRO` read operation · `PBAC` reader · `PBBG` budget · `PBCV` change and versioning |
| Platform binding | `PE` | `PEIB` boundary · `PEID` identification · `PERB` realization binding · `PEEO` evidence obligation |
| Domain policy | `DP` | `DPNP` domain profile · `DPAU` authority · `DPCN` constitution · `DPSD` subdomain · `DPRT` record type · `DPRL` relation type |
| Domain behavior | `DB` | The nine of §13 |
| Domain binding | `DE` | `DEID` identification · `DEGS` grant set · `DERB` realization binding · `DEEO` evidence obligation |
| Federation policy | `FP` | `FPNP` federation profile · `FPMF` manifest · `FPCN` constitution |

Runs produce seven more kinds, at level 0, with no code and no lane: records, event occurrences, and
execution, determination, read, role change and operator records.

The platform codes are closed. **A concept earns its own kind only through a separate owner, a
separate rhythm of change, or reuse across artifacts.** The trust root and the read policy pass none
of the three: they share the profile's owner and gate, any change to either makes a new profile
anyway (`6a` §9), and each profile has its own. So they are sections of `PPNP`. The kind definition
passes on rhythm: each definition changes when its own kind changes. So `PPKD` is its own kind,
separate from the vocabulary (`2d` §3). The disclosure view passes on rhythm and reuse: it
changes when its projection's shape changes, and one contract serves every profile that selects
that projection. So `PPDV` is its own kind, and the profile only selects projections (`4b` §3.1). The authority
passes on owner: each authority is constituted by another authority's act, never by the platform
it governs (`2e` §3.1). So `PPAU` is its own kind. At genesis the owner is the one root authority.
It accepts the profiles and constitutes the platform authority, which governs everything else on
the platform side. That keeps the profile external to the platform that claims it (spine rule 6). When a concept later gains its own rhythm, a governed
refactoring splits it out (idea P5 in `ROADMAP.md`).

The product architect sees every lane, so a uniform code that names its lane serves the reader who
sees the most. A suffix that two lanes share, such as `DBCS` side effect and `PBCS` door, is a naming
habit. The concept in the vocabulary says whether two kinds mean the same.

**A machine block names its kind by its full name, never by its code** (KV-4). The kind vocabulary
pairs each full name, such as `atomic_workflow`, with its code, such as `DBWF`. The code is a naming
pattern that starts the identity. Construction may check that the two agree. It never reads a kind
from a code.

**The four letters name the kind, not its authority.** An identifier must not carry authority
alongside identity (ID-12, GO-11, MB-7). So `DBWF` names a kind. The kind vocabulary declares each
kind's level, road, track, facet, concept and category. Each artifact declares its authority in its own `authority` field. No
tool reads a lane or an authority from a code.

---

## Part V — The Authoring Front End

### 17. What it separates

The **authoring front end** shows the author which content takes human judgment and which content a
machine can generate. It writes the lane family files, and it decides who writes each field.

- **Human content** carries judgment. Examples: who may act (`DBAC`), workflow structure and outcome
  routing (`DBWF`), what an event means (`DBEV`), and rules.
- **Machine content** follows from that judgment. Examples: transports built from workflows (`DBTI`,
  `DBTE`), realization bindings (`DERB`), the routine parts of component contracts, and the read
  operations a platform ledger implies.

For a domain, the ledger settles the split: a machine generates every domain lane (D13). For the
platform lanes, a generator writes each platform's own artifacts from its seeds, and the shared
registry stays authored (§5).

### 18. The three rules

1. **Every generated field records where it came from** (EV-12): the generator and the registers it
   read.
2. **Construction regenerates every generated field and compares.** If a field has drifted from its
   generator, construction refuses the build.
3. **A human edit turns a generated field into an authored field.** The front end marks the field as
   authored. Generated content never quietly becomes authored content.

Each generation is a determination under Part III, and the front end writes a `derivation` record
for it.

**No prose names what its block lacks.** New artifacts start with no prose. The reason for a rule
sits in a data field, such as `means`, `reason` or `because`. `tools/lanes/draw_reading_views.py`
writes a reading view of each artifact from its machine block, and with `--compare` it reports
prose that its block does not back. The view of a shared policy artifact is the whole artifact: its
author writes only what the block cannot say, and the view adds the parts its kind shares (D59).

---

## Part VI — The Platform Policy Lane

### 19. Its roles

1. **It holds the closure for every activity.** Construction, execution and transformation each read
   their rules from it. Idea P17 in `ROADMAP.md` puts the transformation phases here too.
2. **It holds the determination contract's rules.** The evidence content rule and the
   admissibility table of Principle 5 live here.
3. **It keeps meaning apart from mechanism.** A constitution states each rule that spans artifacts
   as a condition, in its `conditions` field. Both readers evaluate the same data, and their code
   holds no rule. Code implements only construction's own steps and the field language. A rule
   applies at one of three times: transformation, construction or run time.
4. **It decides each requirement once.** Each constitution restates one document of the standard,
   and its decision table holds one row per requirement. A row names the condition that refuses a
   violation, or its gap: `pending` (a later activity or slice refuses it), `by_construction`
   (construction's own code makes it hold, and a test proves it) or `not_platform` (it binds the
   standard). The row is the rule: a refusal names it by constitution and requirement (D16).
   Every condition has one home: construction's own steps, or exactly one constitution.
   The profile names each document no constitution restates, with a reason, so every requirement
   of the standard sits in exactly one place.
5. **It proves each rule.** Each row names its evidence class (D4), and a planted defect shows it
   refusing. A rule that says something *cannot* happen needs
   structural evidence. Watching one refusal proves only what happened, never what cannot happen
   (`7a` §7.5). A row takes one of two forms. A **refusal** names a condition construction
   refuses, and observation proves it. A **property** says how construction itself behaves, such as
   "it never runs a component", and structure, comparison or re-derivation proves it.
6. **Every platform shares 27 constitutions.** 26 each restate one document of the standard. The last,
   `PPCN_MODEL_RULES`, holds the two rules RI-2 adds and the conditions that join a whole release. Each of the 26 takes its document's name in capitals after `PPCN_`: `4c_identity_and_addressing` gives
   `PPCN_IDENTITY_AND_ADDRESSING`. The census refuses a constitution whose name differs.

### 19a. The constitution row

**A person writes one row for each requirement of the part a constitution restates.** The row's
requirement is the obligation, and its condition is the assertion (`2f` §3, §4.1). The standard
calls declaring an obligation and declaring its enforcement one act, and a row is that act. Each
constitution names the standard's revision it restates.

| Field | Holds |
|---|---|
| `requirement` | The requirement's identity, such as `KV-8` |
| `title` | A few plain words, shown beside the row in reports |
| `checked` | Where the rule runs: a construction step or a later activity |
| `refuses_when` | The condition the checker reports, for a row that refuses |
| `evidence` | `observational` for a refusal, otherwise `structural`, `comparative` or `derivational` |
| `gap` | For a row with no condition: `pending`, `by_construction` or `not_platform` |
| `proof` | For `by_construction`: the test that shows the row. A row without one says in `reason` why nothing can break it |
| `ahead` | For a row that runs ahead of the published standard: `revised_in_v2` or `added_in_v2`, with the `change` that proposes it |
| `reason` | Why the row is decided this way |

The gap says who catches a violation when no condition does:

- **`pending`:** nothing refuses it yet, and the reason names what it waits for.
- **`by_construction`:** the platform's own code makes it hold, and a test proves it. The code is
  construction's for a construction row, and the runtime's for an execution row.
- **`not_platform`:** the requirement binds the standard's own documents.

**A refusal names its row by constitution and requirement,** as in
`platform::PPCN_KIND_VOCABULARY#KV-8` or `web_shop::DPCN_WEB_SHOP#WS-1`. The
checkers print the row's title beside it. A determination record lists every row its closure
supplies in `rules_supplied`, and marks each one `holds` or `violated` in `results`. A domain's
constitution has the same rows, generated from its ledger (`tools/lanes/ledger_to_policy.py`).

**Four tools work on rows.** `tools/lanes/check_rows.py` checks one constitution against the part
it restates, and with `--view` writes a reading view that joins each row with the requirement's
text. `tools/lib/condition_language.py` and construction's `src/conditions.rs` evaluate the
conditions, and parity keeps them equal. `tools/lanes/check_census.py` checks that every
requirement belongs to exactly one place. `tools/lanes/check_model_rules.py` joins the rows with the
model's 122 rules, and says what proves each rule or what it waits for (D188).

**The enforcement constitution states three rules over rows:**

| Condition | Refuses | Requirement |
|---|---|---|
| `obligation_without_assertion` | A row that names neither a condition nor a gap | EN-1 |
| `row_form_and_evidence_disagree` | A row that names a condition and takes other evidence, or a gap; a row without one that takes observational evidence | EN-5 |
| `condition_has_no_home` | A row whose condition has no home, or a condition that no row names | EN-11 |

**Four rules keep rows exact:**

- **One condition per row.** A condition may serve several rows, and a refusal then names every row
  on it.
- **Every condition has one home:** construction's own procedure, one constitution or the kind
  definitions. Each
  reader exposes its own conditions to the check as `built_in`.
- **The condition language is a subset of CEL** (design 4c), with its own small
  evaluator in each reader. Every expression it accepts is valid CEL.
- **A snapshot is judged by its own policy.**

---

## Part VII — Repositories

### 20. Repositories follow the people who do the work

**Each repository serves one group of people, and each content repository holds the artifacts of
the authorities those people answer to.** The platform architect and the owner work in
`pgc-ri2-platforms`, under the platform authority and the owner. Domain designers, domain developers and
the federation's steward work in `pgc-ri2-conformance`, each under their own authority. Tool builders work in
`pgc-ri2-transformation`, and machine builders in the machine repositories. Two lanes that share
an authority share a repository: platform policy and platform behavior, and domain policy and
domain behavior. Every name starts with `pgc-ri2-`.

| Repository | Who works there | Holds |
|---|---|---|
| `pgc-ri2-platforms` | The platform architect and the owner | One folder per platform, in the five folders of §21 rule 3: its platform ledger, decision log and seeds, its registry (the lane artifacts a tool generates from its seeds, and its doors), the source of the components that realize its doors, its genesis and change proposals, and its planted defects |
| `pgc-ri2-transformation` | Tool builders | The tools every platform and domain uses, in `tools/`, one folder per stage (D56): `change_request/` checks a domain's CR and projects its ledger, `ledger/` checks ledgers and writes seeds, `lanes/` writes and checks lanes and run cases, `proposal/` drafts proposals, `evidence/` proves the lanes and checks the records, `release/` packages a release, `lib/` holds what the tools import, and `tests/` tests every tool. `build.py` runs them in order. The shared catalogs: the platform and domain ledger templates and the capability map. The documents about building RI-2 (`design/`): this design and the numbered design documents, and the workspace (`doc/`): the session handoff, the roadmap and the proposed standard revision |
| `pgc-ri2-snapshot` | Machine builders | How artifacts become a snapshot and how anyone reads one, in three crates. The format crate holds the canonical form, the digest, the layout and acceptance checks 1 to 5, with `SPECIFICATION.md` fixing each byte for byte. The inspector answers the snapshot's declared reads on the command line and in a local web page. The conditions crate holds the one evaluator that construction and the runtime share (D25). It holds no snapshot |
| `pgc-ri2-construction` | Machine builders | Admission, resolution, rule checking, sealing and acceptance |
| `pgc-ri2-execution` | Machine builders | The WebAssembly host, the component checks that run each component against its contract before a realization binding names it (D20), the runtime that runs a sealed snapshot's workflows through the interaction boundary and writes evidence, and the web edge that offers each operation in a browser |
| `pgc-ri2-conformance` | Domain designers, domain developers and the federation's steward | One folder per domain, in the five folders of §21 rule 3: its change requests, ledger and decision log, its generated registry, the source of its components (spine rule 8), its proposals, and its run cases, derivation record and planted defects. One folder for the `web` federation: its ledger, manifest, constitution, cases and planted defects. Beside them, the regression and the shared cast |
| `.github` | Everyone | Only what applies to every repository: the architecture and the record of each instance |

**The rule scales with the authorities.** Today one owner holds every domain, so one repository holds
them all. A domain that a different team owns moves to a repository of its own. The same holds for a platform whose
owner becomes a separate party: its profile then moves to the owner's repository.

We create a repository when a slice first needs it.

### 21. Rules across repositories

1. **A content repository reads another only through a sealed snapshot.** A domain reads what the
   platform offers from its baseline, through the inspector, and never from the platform's files.
   A proposal already names its baseline by identity. The domain generators read the claimed
   profile and the boundary from the baseline (`tools/lib/baseline.py`), and the derivation
   record lists each read with the digest of its answer.
2. **Tools hold no content.** Each tool takes the folders and case files it works on as
   arguments. Each content repository keeps its own cases and planted defects, as JSON case files,
   and runs the tools on them. `tools/tests/plant.py` applies a case's steps. Parity, the baseline cases
   and the acceptance cases read the platform's case files, with a frozen domain fixture for the
   two cases about domain policy. The ledger, case and derivation defects read the domain's.
3. **A platform and a domain share a folder shape, and stay different things.** Each governed
   unit's folder groups its files by who writes them, in five folders:

   | Folder | Holds | Who writes it |
   |---|---|---|
   | `dossier/` | The definition: a platform or domain ledger, its decision log and change requests, and a platform's seeds | The designer, through a worker. A tool writes the seeds |
   | `registry/` | The lane artifacts, one folder per lane and one per kind | The architect for a platform. The generators for a domain |
   | `implementation/` | One folder per component, holding its Rust source | The component implementer |
   | `construction_proposals/` | What construction takes, one file per sealing | `tools/proposal/registry_to_proposal.py` |
   | `verification/` | The proof: run cases, the derivation record, and `defects/` with the planted defects | The tools. People write the defects |

   A governed unit's folder is named in snake_case, like the namespace it seals into, such as
   `web_shop`. A proposal names its baseline by identity, so `construction_proposals/` stays flat, and
   the order of sealing lives in the content. Each file names itself, so moving a folder changes no
   identity (ID-1). The standard keeps them apart: a platform has a platform profile (`6a`) and the platform
   lanes, and a domain has a domain profile (`6c`) and the domain lanes. The platform is the parent
   in governance only: its sealed snapshot is each domain's baseline.
4. **The produced set stays outside every repository**, in `snapshots/` and `evidence/` at the
   workspace's top (The Spine).

---

## Part VIII — Designing a Domain

### 22. Why a ledger

RI-1 built two routes from a business problem to a domain's artifacts. The first passed each change
through nine phase documents, P0 to P8, under 992 rules. One small change, "search excludes
retired", took about 25,000 words. The second route was a ledger: the owner answered typed questions
from a catalog, and a composer worked out the design. Three domains came through it at 100%
construction.

The ledger route taught five lessons, and RI-2 keeps each one:

- **Owners answer questions better than they write designs.** A small change is one answer.
- **Closed answer shapes make derivation deterministic.** The checker refuses an answer outside its
  shape, and never interprets it.
- **Small blocks beat whole-operation patterns.** One-step blocks joined by `then`, `branch` and
  `end` stopped growing. A held-out third domain needed no new block.
- **Every derived element traces** to an answer, a rule of the standard or the baseline.
- **Cases come first,** and an open question refuses everything that depends on it.

RI-1's catalog also grew with every domain, from 14 questions to 31, because each new shape of rule
needed its own question. RI-2 stops that growth with one `rule` question whose condition is written
in CEL (§24). RI-2 also drops the phase documents, which the ledger had already made ceremony.

The ledger borrows proven techniques from three families of practice, in RI-2's own format:

| Family | Technique | Where the ledger uses it |
|---|---|---|
| Spec-driven design | The specification is the source of truth | The ledger. A machine generates both domain lanes from it |
| | Specification by example | The `case` answers, written early |
| Policy-based design | The decision stays apart from its enforcement | The policy lanes judge the behavior lanes |
| | Rules as data, in an expression language | `rule` answers in CEL, compiled into the conditions both readers evaluate |
| | Decision tables | The `table` question |
| Model-driven design | A business model becomes a platform model | The ledger in business words becomes the generated lanes in platform terms |
| | One vocabulary for people and code | The terms. The checker refuses a term the ledger has not defined |
| | Entities with identity and a lifecycle | The `state` answers |
| | Model checking | Workflows never loop, so a checker finds every reachable outcome |

The ledger leaves out graphical notations, which tie a design to one tool, and full formal methods,
which cost more than a domain repays. Spec-driven tools test the code they generate. RI-2 also has
construction judge the generated design against a sealed baseline.

### 23. The ledger

**A domain owner answers one ledger, and it is the domain's complete source.** Every ledger starts
as a copy of `catalogs/DOMAIN_LEDGER_TEMPLATE.md`, so every domain gets the same questions in the
same order. The machine works out every domain lane from the answers, and nobody edits what it
writes. A change of mind is a change to the ledger. Design 4a gives the process:
who decides, how a worker asks and records, and how the decision log confirms each answer.

| Part | The designer answers | The machine generates |
|---|---|---|
| **P. Problem** | The domain, its problem in the designer's words, how the end user interacts, and what support staff need | The domain profile and the reading views |
| **B. Boundary** | The owner, the authority claim, the domains it reads, the actors and how the platform knows them, who may start each operation, the public operations, the subdomains, the federations, the separations and the disclosures | `DBAC`, `DEID`, `DEGS`, `DBTI`, `DBTE`, `DPSD`, and `DPAU` for an authority |
| **O. Operations** | Each operation, its rules, its tables, the events it announces, what events and time start, and its cases | `DBWF`, `DBEV`, `DPCN`, and the run cases |
| **C. Capabilities** | What the domain remembers and links, works out, writes out, records about each request, reaches outside and serves for other members | `DPRT`, `DPRL`, `DBCC`, `DBCT`, `DBCS`, `DBSC` |
| **M. Asked by the machine** | Where a capability runs or keeps its state, when the baseline offers a choice | `DERB` |
| **T. Terms** and **X. Open** | Each term's meaning; what waits on someone; what belongs to a later question | Nothing. An open question blocks what depends on it |

**The ledger keeps four things apart.** The owner decides the ledger, and owning a domain grants no
right to call it. The authority claim says whether the domain is an authority or a concern of one
(DP-4). Only a domain that claims authority gets a `DPAU`. An actor is whoever calls a public
operation. An authorization names an operation, the actors it admits, and the facts about them that the
platform must have proved. The grant settles it before the workflow starts, so a workflow never branches
on who is asking.

**An open question refuses everything that depends on it.** The machine generates nothing that needs
the answer, lists each blocked element in the derivation record, and counts the question as open.

### 24. Rules, routes and two limits

**Every rule is one question, answered in CEL.** A rule names the operation it applies to, its
condition, and the refusal the operation gives when the condition fails. A rule only refuses. An
operation chooses between paths through its routes, each guarded by its own CEL condition.
Design 4c fixes the subset. A domain rule reads only the names the ledger
declares, and each evaluation runs within a fixed budget. Construction and the runtime run the same
evaluator, and the Python checker stays the reference that parity keeps equal.

Two limits keep behavior analyzable:

1. **CEL decides, and capabilities compute.** A rule refuses and a route chooses. A `DBCT` works out
   each result, and a `DBCS` makes every other effect.
2. **Workflows never loop.** A workflow is a finite path of contracts, so a checker finds every
   reachable outcome and refuses one that goes unanswered (CP-13, GC-15). Repetition lives inside a
   capability, bounded by its budget.

### 25. Capabilities, by what they can observe

The machine classifies a capability by its observable effect, never by its name.

- **A `DBCT` reads only its inputs and returns only its outputs.** The same inputs always give the
  same outputs, and its component reaches nothing outside.
- **A `DBCS` acts outside the run:** it reaches an outside system, or uses the domain's secret. Its
  component imports only the doors its declaration names.
- **The state operations alone read and change records,** so no component does.

**A budget belongs to the computation, and a request may only lower it.** The ledger states the
maximum. When a request may lower it, the machine adds the input and a rule that refuses any value
above the maximum.

**People write one kind of content outside the ledger: the code behind a transform or a side effect.**
The generators write the mail side effects. A developer writes each other component to the contract the
machine generated, and it passes its checks before a realization binding names it (§29).

### 26. What the machine works out

```text
domain ledger
   │ check: each answer fits its shape; each term is defined; each reference resolves;
   │        each rule reads only declared names; the coherence laws hold
   │ ask:   the inspector answers what the baseline offers
   ▼
problem and boundary ──► the domain profile, DBAC, DBTI, DBTE
rules ─────────────────► the domain constitution: one row per rule, its CEL the condition
state and links ───────► record types and relation types
operations ────────────► DBWF, DBEV, and DBCC built from blocks
capabilities ──────────► DBCT and DBCS, and DERB from passing checks
cases ─────────────────► run cases
   ▼
proposals against the baseline ──► construction ──► sealed snapshot ──► run ──► evidence
```

- **A domain arrives policy first.** Its policy is one change, judged by the platform's policy. Its
  behavior is a later change, judged by that policy. Its bindings follow, after the component checks.
- **The coherence laws stop a defective design.** `catalogs/COHERENCE_LAWS.md` lists each law
  and where it stops a defect: at the ledger, at construction or at the runtime. Most stop at the
  ledger, before anything is generated.
- **Cases become run cases.** `tools/lanes/ledger_to_run_cases.py` evaluates each case against the
  generated rules, grants and separations before any component exists. Each rule must hold in one case,
  refuse in another, and change some case when removed.
- **Every generated element regenerates to identical bytes.** The derivation check refuses an
  element that differs from its regeneration, so nobody edits one.
- **The inspector advises, and construction decides.** The generators read the baseline through the
  inspector. Construction judges the finished proposal against the sealed baseline itself.

### 27. The breadth test

`book_library` tested whether one template can express a rich domain: a library catalog of works,
books and copies, with ten operations, three linked objects, natural identities and an append-only
trail. It passed. The generators wrote every component, 40 of 40 run cases passed, and all 92 domain
artifacts trace to a confirmed answer. The template grew by four fields, `same_when`, `finds`,
`filters` and `shows`, and two fields became stricter. Each change is general and closed, the generators
read it as data, and the earlier domains regenerated byte for byte. The test also
found a platform defect: an event referred to its workflow, which broke the category rule (GO-5).
The workflow now names its events in `announces`. The domain left RI-2 when the web federation took over
the regression.

### 28. The derivation record and three measures

**`tools/evidence/registry_to_derivation.py` regenerates every domain lane and compares each element with the
registry, byte for byte.** It refuses an element that differs, one no generator wrote, and one the
registry lacks. Then it writes `verification/DERIVATION_<DOMAIN>.json`. The record is provenance,
not evidence (`3e` §2, §7). It names each element's answers by question and digest, the ledger, the
log, the template, each generator and each baseline read, and it holds no time.

**A domain is complete only when all three measures are full:**

| Measure | Asks | Full when |
|---|---|---|
| **Declaration** | Has the owner answered everything? | Every required question has an answer, and none stays open |
| **Derivation** | Did the machine generate every element? | Every element traces to an answer, and matches its regeneration |
| **Verification** | Do the code and the cases hold? | Every component passes its checks, and every case passes its run |

### 29. Component checks

**A realization binding names only a component that passed its checks.** The checks run in
`pgc-ri2-execution` (D20), and write a record named by its digest. The generator writes each `DERB`
from a passing record. Construction admits the binding on its declaration alone, and never reads
evidence (AI-15).

| Check | Passes when |
|---|---|
| Interface | The component exports `memory`, `alloc` and `run`, and replies in canonical JSON |
| Imports | The component imports only the doors its declaration names |
| Budget | The component stops within its fuel and reports the contract's outcome for it |
| Determinism | Two runs on the same inputs give identical bytes |
| Cases | Every run case that reaches the component gives the outcome it expects |
| Identity | The component is named by its digest, and the `DERB` binds that digest |

### 30. Principles of domain design

1. **The machine invents no decision.** Every generated element traces to an answer, a requirement
   of the standard or the baseline. Where none decides, the machine asks.
2. **The ledger is the one source of truth.** No file, prose or setting beside it decides anything.
3. **The machine reports completeness honestly.** It reports the three measures apart, and counts
   every open question as open.
4. **Every freedom of the code is accounted for.** A component does only what its contract states,
   and the component checks prove it.
5. **No worker decides.** A worker asks, records and translates. Only a confirmed designer decision
   enters the ledger, and the machine checks each one against the decision log.

---

## Part IX — Releases and Change Requests

### 31. The release package

**Each change request produces exactly one release** (RP8). The build packages a domain into one
folder whose root lists each member by digest (D33). The inspector verifies the package before
anyone reads it: its identity, every member, each snapshot, the chain, and the changed artifacts.
`--trace` follows an artifact back to the ledger question and the log entry behind it, and
`--view` prints its reading view. The package holds no views (D63). The run cases
run from the package with nothing else. A public copy may withhold the decision logs and keep their
digests. Design 4d fixes what the package holds and what the verifier checks.

### 32. A change request

**A change is a diff against the full ledger before it** (D14, D34). `CR_<n>_DIFF_<NAME>.md` names
its predecessor ledger by digest and its baseline by the predecessor release's head. It holds only
the questions it changes, each with its whole new answer.

1. The build applies the diff and writes `CR_<n>_FULL_…`, which the next diff applies to.
2. It regenerates every lane, and seals the policy, the behavior and the bindings against the
   snapshot before each. Each proposal lists only the artifacts that changed, and `removes` each
   artifact the ledger no longer implies (D35).
3. It runs every run case, old and new, and packages the release with its predecessor beside it.

Construction keeps one successor of each snapshot in a governed unit's chain, and refuses a second head
(RP7). A platform change re-identifies every snapshot, so each domain's chain starts again from the
new platform release. `check_ledger.py rebase` then points a drafted change request at the rebuilt
predecessor release. The owner publishes each release's identity as a signed tag (RP11).

**A domain gets its diff from its contracts** (D57). The owner approves only the
change, the tools compose the full package, and `package_to_ledger.py` writes the diff.

**In development, a fix changes `CR_0` in place.** Change requests start once a governed unit is released.

### 33. What a platform answer changes

Each platform ledger question says what its answer feeds, and that decides what a change of answer
costs:

| Questions | Feed | A changed answer |
|---|---|---|
| Part A | The normative profile (`6a`): `PPNP`, `PPKV`, `PPEC`, `PPAD`, `PPCN` | Makes a new profile, so a new genesis. Two parties accept it (spine rule 6) |
| Part B | The environment profile (`6b`): `PPEP` | Makes a new genesis, because construction seals the environment profile with the platform |
| Part C, except C1-5 and C1-6 | Platform behavior and binding: the `PB` and `PE` kinds, and the outside systems | Makes a new genesis, judged by the same profile |
| C1-5 and C1-6 | The deployment file: the substrate, and how many nodes run each role | Changes where the platform runs and never its results. The snapshot stays the same |
| P-1 and X-1 to X-3 | Nothing | Changes nothing the machine generates |

So one snapshot runs unchanged on one node or on many. Every other platform change seals a new
genesis, and each domain reseals on it (D40). The five domains moved from
`local_unsigned` to `signed_federated` with their dossiers unchanged (D197).

---

## Part X — What RI-2 Can Prove

### 34. The prevention claim

> Every design-defect class covered by a declared coherence law is rejected before construction.
> The regression shows this for each declared law. Undeclared defect classes stay outside the
> guarantee.

The regression reports four measures:

- **law coverage:** each coherence law has a planted defect;
- **defect detection:** the check each case names refuses its planted defect;
- **mutation detection:** removing any generated rule makes some run case notice;
- **escapes:** no defect passes unplanned. Three laws stop at their declared later point by design:
  K6 and G3 at the runtime, and G2 at construction.

The claim leaves out a wrong design, a class no law covers yet, a law that is itself wrong, and a
bug inside a component. The owner and the run cases catch a wrong design. A machine cannot tell
that a consistent design solves the wrong problem.
