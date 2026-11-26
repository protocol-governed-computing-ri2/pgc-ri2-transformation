# RI-2 Architecture Discussion

This document sets out the architecture of RI-2, a reference realization of the Open PGC Standard.
RI-2 writes its code in Rust by default, and builds each capability as a WebAssembly module by
default (D22).

RI-2 builds the human side first. People write down what the platform must do and what must hold.
Only then does RI-2 build the machines that compile and run what they wrote.

---

## Principles

Six principles govern every part of this architecture. A design choice that breaks one of them is
wrong, whatever it gains.

**Principle 1 — Three sets, kept apart.** All content falls into exactly one of three sets.

| Set | Holds | Owner |
|---|---|---|
| **Authored set** | The behavior of record, for the platform and for every business domain, and the policy that judges it: profiles, constitutions and domain policy. Each lane writes its part in its own family (The Spine) | People |
| **Implementation** | The code behind each declared capability, built as WebAssembly modules by default (D22) | People, following the declarations |
| **Produced set** | The snapshot, its projections, and the evidence of every decision | Machines. Nobody edits it |

**Principle 2 — People can read the authored set, and a person accepts it.** Every authored
artifact is readable and reviewable. The authored set is the one official statement of what the
system does and what must hold. A machine may draft authored content, but a person accepts it at a
declared gate before it joins the set. Machine-drafted content records where it came from.

**Principle 3 — Nobody owns the produced set.** Construction builds the snapshot and its projections
from the authored set. Every activity that decides something writes evidence. Nobody edits produced
content. To change it, a person changes the authored set and the machines build again. The same
authored set always gives the same results.

**Principle 4 — Behavior and policy stay fully apart from implementation.** An authored artifact
says what must happen and what must hold, and holds no code. It names its implementation by the
digest of the component's bytes. The implementation carries out a declared capability and decides
nothing on its own: a declaration holds every value or constant that can change an outcome.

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
HUMAN SIDE — one transformation engine, four lanes, one shared semantic model

                    Behavior lane                  Policy lane
   Platform    platform artifacts           profiles, constitutions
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
| **Platform behavior** | Platform designer | How nodes are organized and federated, containers and orchestration, the failure model, performance, scaling, environments | Platform artifacts |
| **Platform policy** | Platform authority | What every platform under it must satisfy | Platform profiles (`6a`), environment profiles (`6b`), constitutions |
| **Domain behavior** | Application developer | What a business system does | The nine domain families (Part IV) |
| **Domain policy** | Business authority | The rules that limit business behavior, such as caps and thresholds | Domain policy artifacts and domain profiles (`6c`) |

### Rules of the spine

1. **One engine, four lanes.** Each lane declares its own registers and rule sets. All four run on
   one transformation engine over one shared semantic model. The lanes are not separate compilers,
   so refusal and evidence work the same way in each.
2. **One lane, one family.** Each lane has a closed family of artifact kinds, and each kind belongs
   to exactly one lane. A kind shared by two lanes would mix their concerns.
3. **One format.** Every lane writes Markdown files with YAML machine blocks. These files form the
   authored set, and the machine side reads nothing else.
4. **Policy judges behavior.** A behavior lane produces the proposal, the `π` of
   `determine(S, π, C)`. A policy lane produces the closure `C` that judges it. The policy lane
   seals before the behavior it judges.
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
8. **Autonomy over reuse.** No capability crosses a lane or a domain. The platform owns its
   capabilities, and each business domain owns its own. Two copies may start identical, and we
   expect them to drift. A change to one never changes another. So a domain change never breaks the
   platform snapshot, and a platform change alters a domain only through that domain's own governed
   change.

### Policy and behavior

A behavior lane and its policy lane are neither peers nor parent and child. **Behavior claims
policy, and policy judges behavior.** One profile may govern many platforms (`6a` §8), and each
platform's behavior claims exactly one profile. Policy changes rarely, and each change re-judges
every platform that claims it. Behavior changes often and never touches the policy.

So the two stay separate lanes, with separate gates. One lane with two axes would let a single gate
accept a rule and the thing it judges in one change, and NP-7 forbids that. The designer still works
from one list: one platform ledger answers both lanes, and a machine splits it (next section).

### Dossiers, ledgers and seeds

A **dossier** is the set of documents that fully defines what a system requires. People write it and
version it, and no snapshot ever admits it. Transformation reads one revision of a dossier and
produces lane artifacts from it.

A **ledger** is the dossier document a designer answers, through a worker. Every platform and every
domain answers one, through one process, `doc/DOSSIER_PROCESS.md` (D28). A ledger starts as a
copy of its template, and lists every question with its answer. A platform ledger also lists every
option of each choice, chosen or not. Each question names the lane it feeds. A decision log beside
the ledger records each confirmed answer in the designer's own words. A change after the first
ledger is a change request, a diff against it.

A **seed** is what a machine writes from a platform ledger, one per lane. Nobody edits a seed. When
a platform ledger changes, the machine writes the seeds again, and the change becomes up to two
governed changes, in order: first the policy change, sealed, then the behavior change judged
against it. A domain ledger needs no seed: a machine generates both domain lanes from it (D13).

Dossier documents belong to no lane. They feed transformation and are not lane artifacts, so they
carry no lane code. Each system's dossier has its own folder, `dossier/`. The authored set lives
apart, in `registry/<lane>/<KIND>/`, because a dossier is what a person asks for and a lane
artifact is what a person accepts. Slice 1's dossier is `pgc-ri2-platforms/local_unsigned/dossier/`.
`tools/ledger/platform_seeds.py` writes each platform ledger's seeds into `dossier/seeds/`.

### Order of sealing

1. Platform policy seals the profiles and the platform rules.
2. Platform behavior produces the platform artifacts.
3. Construction builds the genesis snapshot from those artifacts and checks it against the claimed
   profile. The genesis snapshot holds no business content.
4. Domain policy, then domain behavior, arrive as governed changes against that baseline.

### The snapshot

The snapshot is a Merkle tree. Each leaf is one authored artifact, one projection or one
component module. A runtime binding names its module's digest, and construction keeps that module
as a component leaf, so the snapshot holds everything that runs (D25, RP1). The root describes the snapshot itself, and the digest of the root is the snapshot's
identity. So the identity covers every part of the snapshot, including its self-description.

Every node in the tree carries two things:

| Field | For | Rule |
|---|---|---|
| **Name** | People | The declared identity, such as `blockchain::DBWF_CREATE_WALLET`. People read and navigate the tree by name. No path or file name ever supplies a name (ID-1) |
| **Digest** | Machines | The hash of the node's canonical content. A machine computes it, and nobody writes one by hand. Editing prose or reformatting changes no digest |

Construction refuses two parts with one name (ID-4). Acceptance recomputes every digest from the
bytes and trusts no recorded value. People inspect the tree by name, and a checker verifies it by
digest. `pgc-ri2-snapshot/SPECIFICATION.md` fixes the bytes: canonical JSON (RFC 8785) for
every leaf and the root, SHA-256 for every digest, and a folder named by the snapshot's identity.

**The produced set lives outside every repository.** Construction writes each snapshot to
`snapshots/<identity>/` at the workspace's top, and evidence will go to `evidence/` beside it. Git
keeps the recipe, the lanes and the proposal, and never the output. Sealing the same proposal again
gives the same identity, so a proposal names its baseline by identity and anyone can rebuild it.
One snapshot covers the whole platform composition: every lane and every domain composed into it.
Each governed change seals a successor, which names its predecessor as its baseline.

**Construction tokenizes the snapshot at sealing (D21).** The `addresses` projection gives each
name an integer address. The `execution_plan` projection holds everything execution needs in those
addresses alone. Machines dispatch by address, and people still read by name. Both projections are leaves,
so the snapshot's identity covers them.

### Implementation and naming

The capability implementer writes the code behind every capability declaration. That code belongs
to no lane. It is the implementation set of Principle 1. The component checks in
`pgc-ri2-execution` test each module against its declaration, and the generator writes its runtime
binding by digest from a passing check. Construction never runs a component and never reads a
record (D20).

The word **compiler** names a machine-side component only. The human side has lanes. The word
**profile** names the instrument of `6a` that sets limits. The word **platform** names the system a
profile governs.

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
| D7 | Every capability runs as an isolated WebAssembly module (D22) | Slice 1 |
| D8 | Local governed state commits whole. External effects follow a declared protocol | Slice 3 |
| D9 | Interaction, inspection and external effects each pass through their own port | Slice 3 |
| D10 | Conformance is a purpose that a set of domains serves, with fixtures and an independent checker. The set can change, and there can be several | Later |
| D11 | A tool generates each invariant from one row of its constitution's decision table. Replaced by D16 | Slice 1 |
| D12 | Constitutions state every rule that spans artifacts as data, in a subset of CEL. Each reader holds one evaluator and no rule (`doc/CONDITION_LANGUAGE.md`) | Slice 1 |
| D13 | A domain owner answers one ledger, copied from one template, and a machine generates both domain lanes from it. Nobody edits a generated element (`doc/DOMAIN_DESIGN_PROPOSAL.md`) | Slice 2 |
| D14 | A domain changes by a delta against a pinned predecessor ledger. Once sealed, a chain of deltas may be consolidated into one ledger that regenerates identical bytes | Slice 3 |
| D15 | A domain arrives policy first. Its policy is a change judged by the platform's policy, and its behavior a later change judged by its sealed policy. A change never carries platform policy, nor domain policy beside the behavior it judges. The domains authority, which the owner constitutes, governs every domain kind | Slice 2 |
| D16 | Each rule is one row of its constitution: the requirement is the obligation, and the row's condition is its assertion (`2f` §3, §4.1). No invariant artifact exists. A refusal names the row as `<constitution>#<requirement>` (`doc/CONSTITUTION_ROWS.md`) | Slice 2 |
| D17 | Repositories follow the people who do the work. `pgc-ri2-platforms` holds every platform and `pgc-ri2-domains` every domain, each in its own folder. `pgc-ri2-transformation` holds the neutral tools, the shared catalogs and the documents. A content repository reads another only through a sealed snapshot (Part VII) | Slice 3 |
| D18 | Support staff's operational log is one platform facility. The platform's ledger declares what it keeps and for how long, and a domain only says what it contributes. The log is observational and never evidence (`3e` §2) | Slice 3 |
| D19 | Platform changes arrive in batches, each sealed in one genesis reseal, because every reseal makes each domain redraft its proposals. Slice 3's batch holds the operational log, the external-effect support (`PBEF`, `PBCS_MUTATE_EXTERNAL`, the intent and receipt store) and the record types `component_check` and `run_cases`. Standard conformance waits for a declared set of domains (D10, D20) | Slice 3 |
| D20 | Component checks run in `pgc-ri2-execution`, in the WebAssembly host that runs components, never in construction, which never runs a component. They run each component against its contract and the domain's run cases, and write a record named by its digest. Amended (step 8): construction never reads a record, because evidence is never an input to a determination (AI-15, EV-4). The generator writes a `DBRB` only from a passing record, and the `DBRB` names that record as provenance. The derivation measure, which decides nothing, proves each binding's digest matches a passing record that checked the same declaration. Amended: component checks are part of running any domain, and are not standard conformance. Standard conformance waits for a declared set of domains (D10), and no domain gets a design of its own for it | Slice 3 |
| D21 | Construction tokenizes each snapshot at sealing, as RI-1 did. It seals two more projections. `PPPJ_ADDRESSES` gives each identity in force an address from 1 and each word the plan uses an address from 100001, both in sorted order. `PPPJ_EXECUTION_PLAN` holds the operations and workflows: each step's inputs, handler and routing, written in addresses only, with each module named by its digest. Execution reads the plan and dispatches by integer. The interaction boundary, the evidence and the debug log translate through the addresses. This realizes D6 and the profile's claim `COMPILED_INVOCATION_RESOLUTION`, and keeps execution from planning structure (`3a` §3.1, EX-2, EX-7). Sealed in genesis `f31bd77c…` (step 9b). The runtime refuses a snapshot without them | Slice 3 |
| D22 | Components are core WebAssembly modules, run in the `wasmi` interpreter with fuel metering. Each module exports `memory`, `alloc(len)` and `run(ptr, len)`, and takes and returns canonical JSON. A transform imports nothing. A side effect imports only the host functions its contract names, such as `pgc.mutate_external`. Rust builds each module for `wasm32-unknown-unknown` with a pinned toolchain. RI-2 keeps execution simple and leaves the component model and other hosts to later work | Slice 3 |
| D23 | A side effect reaches the world only through the platform. The host offers two plain primitives: append to the platform's `intents_and_receipts` log, and append to the place a `DBRB` binds. It links them only into `PBCS_MUTATE_EXTERNAL`, a WebAssembly module that writes the intent, performs the effect and writes the receipt. A domain side effect imports only `pgc.mutate_external`. Each entry carries its intent id, the intent's position in the log, so no clock is read. The runtime reconciles an intent without a receipt when it starts (step 9). Machine-written state lives in a top-level `state/<domain>/` folder, beside `snapshots/` and `evidence/` | Slice 3 |
| D24 | Each workflow step declares its inputs (EX-7). For each input it names `request.<field>` or `<contract>.<output>`. Construction refuses a reference that resolves to nothing or to a value of another type. A transform outputs every value a later step needs, so Collatz's transform also outputs the start and the step budget it used (ledger C-2). `PPKC_WORKFLOW` gains the field, and `platform::PPCN_EXECUTION_MODEL#EX-7` refuses under `step_input_unresolved`. First sealed in genesis `1d4cf3df…`, and kept in every genesis since | Slice 3 |
| D25 | The runtime runs a request by name through the sealed workflow: the ingress's authorization, the check step's domain rules, then each component by the module its binding names, routed by outcome to an end. Construction and the runtime share one evaluator, `pgc-ri2-conditions` in `pgc-ri2-snapshot`. Each module is a component leaf of the snapshot, and the runtime refuses bytes whose digest differs. A request is written in canonical form without the YAML refusals of SPECIFICATION.md §1.3, because it never passes through YAML (§1.5). Step 9b moved the runtime onto the execution plan (D21) | Slice 3 |
| D26 | Every platform and domain folder groups its files by who writes them, in five folders: `dossier/`, `registry/`, `implementation/`, `construction_proposals/` and `verification/` (§21 rule 3). System folders use snake_case. No tool records a folder, so a move changes no identity, digest or record. The artifacts every platform shares sit once, in `pgc-ri2-platforms/registry/` | Slice 3.1 |
| D27 | Every run leaves a full record (EV-3). The runtime checks the execution plan when it opens a snapshot (EX-5, EX-14), and reads the plan with no defaults. A run that cannot go on stops with a closure failure (EN-9) and still writes its record: fuel run out with no `budget_exhausted` route, a trap, an unrouted outcome, a step with no module, or a rule that faults. The runtime refuses a request field the intent never declares. The execution record fits the shape `PPCN_EVIDENCE_ATTESTATION_PROVENANCE` defines, and `tools/checker/record_shapes.py` checks it. A side effect's import links to the platform capability that declares it `serves` that import. The plan names the debug log and each operation's actors. The web edge answers only its own pages | Slice 3.2 |
| D28 | One process for every dossier, `doc/DOSSIER_PROCESS.md`. Every platform and every domain answers one ledger, `CR_0_FULL_<TYPE>_LEDGER_<SYSTEM>.md`, copied from its template, `PLATFORM_LEDGER_TEMPLATE` or `DOMAIN_LEDGER_TEMPLATE`. The platform ledger replaces the checklist and keeps its closed options, `requires` and configuration items. A decision log records each answer as `explicit` or `carried`. X-3 holds what no question can hold yet, and keeps a ledger incomplete until the template steward resolves it. The platform designer stewards the templates, and a domain designer co-signs when a second voice is needed. A change is a diff, `CR_<n>_DIFF_<NAME>.md`, and a mechanical merge writes `CR_<n>_FULL_…`. The ledger's identity carries no version, so a merge changes no generated byte. The conversion changed no platform artifact: the genesis kept its identity | Slice 3.3 |
| D29 | Two folders take names that say what they hold and who reads them. `tools/` splits into four role folders: `ledger/`, `generator/`, `checker/` and `tests/`. Each system's `proposals/` becomes `construction_proposals/`, since construction is its only reader. Tool paths appear only in provenance prose and records, never in a sealed leaf, so every snapshot identity stays | Slice 3.3 |
| D30 | A sealed artifact names a record by the digest of its determinative part, never by the digest of the whole record. Each evidence file keeps its whole-record name, so every run keeps its own time and duration. A runtime binding, the derivation record and a `run_cases` record's `captured_inputs` all use the determinative digest. A `run_cases` record lists its execution files in its observational part, because those names hold the run's time. The time of a run therefore stays out of every snapshot identity (EV-5, EV-6), and a clean rebuild reproduces every file. Amends D20 | Slice 3.3 |
| D31 | A file's extension says who writes it. A person writes `.md`: one YAML machine block, and any prose that helps a reader, which no reader keeps. A tool writes `.yaml`: the machine block alone, under one comment line that names the tool and its source, and nobody edits it. Both are authoritative inputs to construction. The snapshot holds each artifact in its canonical JSON form, the one byte form a digest can name, and the inspector shows it to people. A platform's own folder sits under `pgc-ri2-platforms/platforms/`, beside the shared registry | CR_0 |
| D32 | A side effect may reach an outside system, a mail server first (platform ledger C6-3 to C6-6, domain ledger C-6). The platform has two doors: `PBCS_OBSERVE_EXTERNAL` serves `observe_external` and answers a question, and `PBCS_MUTATE_EXTERNAL` serves `mutate_external` and runs a change under intent, receipt and reconcile. A change ends `mutated`, `unchanged`, `not_mutated` or `unknown`; an `unknown` change gets no receipt, and the runtime reconciles it at the next start. A domain side effect declares what its place `reaches` and what it `asks`. The runtime opens a mail server from `state/<domain>/<place>.secrets`, which no snapshot, ledger, request or record holds. `pgc-ri2-mail` holds the IMAP and SMTP client, over TLS, and a stand-in server that run cases and component checks reach in place of Gmail. A plan lists an intent's inputs in sorted order, so acceptance derives the same plan from the canonical leaves | Webmail CR_0 |

### 3. Requirements the slices must meet

| Requirement | Standard | Met in |
|---|---|---|
| Resolution compares identities and never searches or falls back | ID-7, ID-11, ID-14 | Slice 1 |
| Every projection carries a declared projection contract | PJ-1, PJ-3, PJ-6 | Slice 1 |
| Each element declares its category and provenance. The vocabulary authority sets up the kind registry | GO-1, GO-2, GO-5, KV-3 | Slice 1 |
| Construction checks coverage in both directions | EN-1 | Slice 1 |
| Transformation preserves content across phases | TR-11 | `platform_lanes.py`: every value comes from a seed or the lane map, and the regenerated lanes seal to the same identity |
| Construction checks that both sides of a governance relation agree | GS-2 | Slice 1 |
| An environment profile exists | `6b` | Slice 1 |
| A structural check verifies the execution tables | EX-5, EX-14 | Slice 3.2: the runtime checks the plan when it opens a snapshot (D27) |
| A refusal leaves nothing behind, by design | SM-7, AI-8 | Slice 3 |
| A domain profile exists | `6c` | Slice 2 |
| Each read declares its class, and read policy decides every read | IN-4, IN-12 | Later |
| Every rule is seen refusing | EN-5 | Parking lot item P2 |

### 4. Working rules

- **Human side first.** Each slice starts with the lanes and their artifacts, then builds the
  machine side that reads them.
- **One slice at a time.** A slice runs end to end before the next one starts.
- **Apply the standard's invariants to our own code.** Fail hard. Use no fallbacks. Never discover
  anything by scanning. Use absolute identities, not paths.

---

## Part II — Build Sequence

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
generator had to reproduce, and it did: `tools/generator/platform_lanes.py` applies the rules of
`catalogs/PLATFORM_LANE_MAP.md`, and the 12 artifacts it writes seal to the same identity. The
artifacts every platform shares sit once, in `pgc-ri2-platforms/registry/`, and a platform's answers
select them. Only a platform's capability side effects stay authored, because each binds that
platform's own module.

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
and a machine generates both domain lanes from the answers. `doc/DOMAIN_DESIGN_PROPOSAL.md` gives
the design and the order slice 2 builds it in.

**It carries bad content too.** Each domain-lane rule has a breaking case that construction or
execution must refuse. A suite of good cases alone proves only the happy path.
`tools/generator/generate_cases.py` checks every case against the generated rules before any component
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
- the component checks, which test each module and run every run case (D20, D22);
- the runtime, which runs a request through the sealed execution plan (D21, D25);
- the web edge, `serve`, which offers each operation as a form on `127.0.0.1:7879`.

A domain side effect reaches the world only through the platform's effect module (D23). Collatz
runs from a browser and writes its result log, the platform's intent and receipt log, the debug
log and one execution record per run. Collatz meets all three measures of completeness:
declaration, derivation and verification.

### 8. Later slices

Each later slice adds a domain or a capability the domains need. The master list of platform
questions is the platform ledger template (D28), and the generator that turns seeds into the
platform lanes exists (TR-11).

---

## Part III — The Determination Contract

### 9. Why one contract

The Semantic Model treats transformation, construction and execution as one schema,
`determine(S, π, C) → Δ`, applied to three subjects (`1b` §10). If each activity recorded its
decisions in its own shape, a checker would need to learn one format per activity, and an activity
that recorded nothing would leave nothing to check. So RI-2 builds one contract before any activity
exists.

### 10. The contract

The **determination contract** defines the record every activity returns and the class of every
field. It holds no policy and decides nothing.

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

`governing_ref` names an artifact identity, because the record shape (`PPCN_EVIDENCE_ATTESTATION_PROVENANCE`) says so.
A snapshot's identity is a digest, a different form of identity (EV-15), so `input_ref` carries the
snapshot. The execution record's `closure` lists every artifact the run read its rules or steps
from, each with its authority. Its `environment_readings` name the condition evaluator by the
digest of its source.

The contract sets four rules:

1. **The consequence and the record are one value.** No activity can return a consequence without
   its record.
2. **A refusal gets as full a record as an admission** (EV-3).
3. **The record tells a closure failure apart from a rule refusal** (EN-9). It says which one
   happened.
4. **Every field has one class.** The record field classification, `PPEC`, marks each field as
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
its modules. Execution reads the plan and works nothing out.

---

## Part IV — The Lane Families

### 13. The domain family

The **domain family** is the ten kinds the domain behavior lane writes. People read and review
them, and construction compiles them. Each kind is the authoritative statement of one part of a
domain's behavior.

| Code | Kind | What it states |
|---|---|---|
| `DBAC` | Actor | Who may act, and under what identity |
| `DBIN` | Intent | What an actor may ask for, and the input it must supply |
| `DBWF` | Workflow | The order of capability contracts, and where each outcome goes |
| `DBCC` | Capability contract | One capability's inputs, steps and declared outcomes |
| `DBCT` | Capability transform | A deterministic computation a contract calls |
| `DBCS` | Capability side effect | A change to something outside the computation, such as a store, that a contract calls. Each domain owns its own (§15) |
| `DBEV` | Event | A governed fact a workflow announces |
| `DBRB` | Runtime binding | How a workflow connects to storage and runtime resources |
| `DBTI` | Transport ingress | How a request comes in through the interaction boundary |
| `DBTE` | Transport egress | How a result goes out through the interaction boundary |

### 14. Concepts that two lanes need

Some concepts serve more than one lane. Each lane gets its own kind for such a concept, so no kind
mixes two lanes' concerns.

| Concept | Platform | Domain |
|---|---|---|
| Structure: layers, configuration, storage layout | Platform behavior | Domain behavior, inside `DBRB` |
| Vocabulary: declared terms and outcomes | Platform behavior | Built from declared outcomes (Part V) |
| Constitutions | Platform policy | Domain policy, where a business authority owns the rule |
| Capability transforms and side effects | `PBCT`, `PBCS` | `DBCT`, `DBCS` |

### 15. Platform capabilities and domain capabilities

If domains also used a platform capability, every domain would depend on the platform: one fix to
that capability would change every domain that uses it, with no domain change. Rule 8 of the spine
removes that dependency:

- The platform behavior lane declares `PBCT` and `PBCS` for what platform workflows use and genesis
  stores.
- Each business domain declares its own `DBCT` and `DBCS`. Domains share no library.
- A defect shared by several copies takes one governed change per owner. RI-2 accepts that cost.
  Generating code is cheap, and coupling across lanes costs more.

### 16. Family codes

Every kind code has four letters: two for the lane, then two for the kind. The code starts the
artifact's name, as in `blockchain::DBWF_CREATE_WALLET`.

| Lane | Prefix | Codes |
|---|---|---|
| Platform policy | `PP` | `PPNP` platform profile, including its trust root and read policy · `PPEP` environment profile · `PPKV` kind vocabulary · `PPKC` kind contract · `PPEC` record field classification · `PPAD` admissibility table · `PPPJ` projection contract · `PPAU` authority · `PPCN` constitution |
| Platform behavior | `PB` | `PBPL` placement · `PBSC` scheduling · `PBST` state and storage · `PBRC` recovery · `PBCT` platform capability transform · `PBCS` platform capability side effect · `PBEF` external effects · `PBBD` interaction binding · `PBRO` read operation · `PBEV` evidence · `PBBG` budget · `PBUP` change and versioning |
| Domain policy | `DP` | `DPNP` domain profile · `DPCN` domain constitution |
| Domain behavior | `DB` | The ten of §13 |

The platform codes are closed. **A concept earns its own kind only through a separate owner, a
separate rhythm of change, or reuse across artifacts.** The trust root and the read policy pass none
of the three: they share the profile's owner and gate, any change to either makes a new profile
anyway (`6a` §9), and each profile has its own. So they are sections of `PPNP`. The kind contract
passes on rhythm: each contract changes when its own kind changes. So `PPKC` is its own kind,
separate from the vocabulary (`2d` §3). The projection contract passes on rhythm and reuse: it
changes when its projection's shape changes, and one contract serves every profile that selects
that projection. So `PPPJ` is its own kind, and the profile only selects projections (`4b` §3.1). The authority
passes on owner: each authority is constituted by another authority's act, never by the platform
it governs (`2e` §3.1). So `PPAU` is its own kind. At genesis the owner is the one root authority.
It accepts the profiles and constitutes the platform authority, which governs everything else on
the platform side. That keeps the profile external to the platform that claims it (spine rule 6). When a concept later gains its own rhythm, a governed
refactoring splits it out (parking lot item P5).

The product architect sees every lane, so a uniform code that names its lane serves the reader who
sees the most. Parallel kinds in two lanes, such as `PBCT` and `DBCT`, read as parallel. They are
still separate kinds (rule 8 of the spine).

**A machine block names its kind by its full name, never by its code** (KV-4). The kind vocabulary
pairs each full name, such as `workflow`, with its code, such as `DBWF`. The code is a naming
pattern that starts the identity. Construction may check that the two agree. It never reads a kind
from a code.

**The four letters name the kind, not its authority.** An identifier must not carry authority
alongside identity (ID-12, GO-11, MB-7). So `DBWF` names a kind. The kind vocabulary declares each
kind's lane in a `lane` field. Each artifact declares its authority in its own `authority` field. No
tool reads a lane or an authority from a code. The full code set is still open (Part VIII, item 1).

---

## Part V — The Authoring Front End

### 17. What it separates

The **authoring front end** shows the author which content takes human judgment and which content a
machine can generate. It writes the lane family files, and it decides who writes each field.

- **Human content** carries judgment. Examples: who may act (`DBAC`), workflow structure and outcome
  routing (`DBWF`), what an event means (`DBEV`), and rules.
- **Machine content** follows from that judgment. Candidates: transport contracts built from intents
  and workflows (`DBTI`, `DBTE`), runtime bindings (`DBRB`), vocabulary entries collected from
  declared outcomes, the routine parts of capability contracts, and the capabilities and read
  operations a platform ledger implies.

Each lane family declares this split, kind by kind (Part VIII, item 4).

### 18. The three rules

1. **Every generated field records where it came from** (EV-12): the generator and the registers it
   read.
2. **Construction regenerates every generated field and compares.** If a field has drifted from its
   generator, construction refuses the build.
3. **A human edit turns a generated field into an authored field.** The front end marks the field as
   authored. Generated content never quietly becomes authored content.

Each generation is a determination under Part III, and the front end writes a `derivation` record
for it.

---

## Part VI — The Platform Policy Lane

### 19. Its roles

1. **It holds the closure for every activity.** Construction, execution and transformation each read
   their rules from it. Parking lot item P17 puts the transformation phases here too.
2. **It holds the determination contract's rules.** The record field classification and the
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
5. **It proves each rule.** Each row names its evidence class (D4) and ships the evidence of
   parking lot item P2. A rule that says something *cannot* happen needs
   structural evidence. Watching one refusal proves only what happened, never what cannot happen
   (`7a` §7.5). A row takes one of two forms. A **refusal** names a condition construction
   refuses, and observation proves it. A **property** says how construction itself behaves, such as
   "it never runs a component", and structure, comparison or re-derivation proves it.

---

## Part VII — Repositories

### 20. Repositories follow the people who do the work

**Each repository serves one group of people, and each content repository holds the artifacts of
the authorities those people answer to.** The platform architect and the owner work in
`pgc-ri2-platforms`, under the platform authority and the owner. Domain designers and domain
developers work in `pgc-ri2-domains`, under the domains authority. Tool builders work in
`pgc-ri2-transformation`, and machine builders in the machine repositories. Two lanes that share
an authority share a repository: platform policy and platform behavior, and domain policy and
domain behavior. Every name starts with `pgc-ri2-`.

| Repository | Who works there | Holds |
|---|---|---|
| `pgc-ri2-platforms` | The platform architect and the owner | One folder per platform, in the five folders of §21 rule 3: its platform ledger, decision log and seeds, its registry (the lane artifacts a tool generates from its seeds, and its capability side effects), the source of its `PBCT` and `PBCS` components, its genesis and change proposals, and its planted defects |
| `pgc-ri2-domains` | Domain designers and domain developers | One folder per domain, in the five folders of §21 rule 3: its ledger and decision log, its generated registry (domain policy and domain behavior), the source of its `DBCT` and `DBCS` components (spine rule 8), its proposals, and its run cases, derivation record and planted defects |
| `pgc-ri2-transformation` | Tool builders | The tools every platform and domain uses, in `tools/`, one folder per role: `ledger/` reads ledgers and writes seeds, `generator/` writes lanes, run cases and proposals, `checker/` holds the checker that construction must match and the condition language, and `tests/` tests every tool. The shared catalogs: the platform and domain ledger templates and the capability map. The documents about building RI-2 (`doc/`): this architecture, the session handoff and the design papers |
| `pgc-ri2-snapshot` | Machine builders | How artifacts become a snapshot and how anyone reads one, in three crates. The format crate holds the canonical form, the digest, the layout and acceptance checks 1 to 5, with `SPECIFICATION.md` fixing each byte for byte. The inspector answers the snapshot's declared reads on the command line and in a local web page. The conditions crate holds the one evaluator that construction and the runtime share (D25). It holds no snapshot |
| `pgc-ri2-construction` | Machine builders | Admission, resolution, rule checking, sealing and acceptance |
| `pgc-ri2-execution` | Machine builders | From slice 3: the WebAssembly host, the component checks that run each component against its contract before a runtime binding names it (D20), the runtime that runs a sealed snapshot's workflows through the interaction boundary and writes evidence, and the web edge that offers each operation in a browser |
| `pgc-ri2-conformance` | Machine builders | Later: the independent checker of standard conformance (D10), run over a declared set of domains. It holds no content: each platform and domain keeps its own cases |
| `.github` | Everyone | Only what applies to every repository: the runbook |

**The rule scales with the authorities.** Today every domain is a concern of the domains
authority, so one repository holds them all. A domain that claims an authority of its own, or
that a different team owns, moves to a repository of its own. The same holds for a platform whose
owner becomes a separate party: its profile then moves to the owner's repository.

We create a repository when a slice first needs it.

### 21. Rules across repositories

1. **A content repository reads another only through a sealed snapshot.** A domain reads what the
   platform offers from its baseline, through the inspector, and never from the platform's files.
   A proposal already names its baseline by identity. The domain generators read the claimed
   profile and the interaction binding from the baseline (`tools/generator/baseline.py`), and the derivation
   record lists each read with the digest of its answer.
2. **Tools hold no content.** Each tool takes the folders and case files it works on as
   arguments. Each content repository keeps its own cases and planted defects, as JSON case files,
   and runs the tools on them. `tools/tests/plant.py` applies a case's steps. Parity, the baseline cases
   and the acceptance cases read the platform's case files, with a frozen domain fixture for the
   two cases about domain policy. The ledger, case and derivation defects read the domain's.
3. **A platform and a domain share a folder shape, and stay different things.** Each system
   folder groups its files by who writes them, in five folders:

   | Folder | Holds | Who writes it |
   |---|---|---|
   | `dossier/` | The definition: a platform or domain ledger, its decision log and change requests, and a platform's seeds | The designer, through a worker. A tool writes the seeds |
   | `registry/` | The lane artifacts, one folder per lane and one per kind | The architect for a platform. The generators for a domain |
   | `implementation/` | One folder per component, holding its Rust source | The capability implementer |
   | `construction_proposals/` | What construction takes, one file per sealing | `tools/generator/draft_proposal.py` |
   | `verification/` | The proof: run cases, the derivation record, and `defects/` with the planted defects | The tools. People write the defects |

   A system folder is named in snake_case, like the namespace it seals into, such as
   `collatz_conjecture`. A proposal names its baseline by identity, so `construction_proposals/` stays flat, and
   the order of sealing lives in the content. Each file names itself, so moving a folder changes no
   identity (ID-1). The standard keeps them apart: a platform has a platform profile (`6a`) and the platform
   lanes, and a domain has a domain profile (`6c`) and the domain lanes. The platform is the parent
   in governance only: its sealed snapshot is each domain's baseline, and the owner constitutes the
   domains authority.
4. **The produced set stays outside every repository**, in `snapshots/` and `evidence/` at the
   workspace's top (The Spine).

### 22. What moved where

Everything below lived in `pgc-ri2-transformation` until slice 3 moved it. Slice 3.1 then grouped
each system folder into the five folders of §21 rule 3. The table shows where each part lives now.

| Was | Now |
|---|---|
| `registry/platform-policy/`, `registry/platform-behavior/` | `pgc-ri2-platforms/local_unsigned/registry/` |
| `dossiers/local-unsigned/`, `dossiers/signed-federated/` | `pgc-ri2-platforms/<platform>/dossier/` |
| `proposals/GENESIS_LOCAL_UNSIGNED.yaml`, `proposals/EVIDENCE_HASH_CHAIN_LOCAL_UNSIGNED.yaml` | `pgc-ri2-platforms/local_unsigned/construction_proposals/` |
| `registry/domain-policy/`, `registry/domain-behavior/` | `pgc-ri2-domains/collatz_conjecture/registry/` |
| `dossiers/collatz_conjecture/`: the ledger and decision log | `pgc-ri2-domains/collatz_conjecture/dossier/` |
| `dossiers/collatz_conjecture/`: the run cases and derivation record | `pgc-ri2-domains/collatz_conjecture/verification/` |
| `proposals/COLLATZ_CONJECTURE_*.yaml` | `pgc-ri2-domains/collatz_conjecture/construction_proposals/` |
| `dossiers/local-unsigned/cases/`: the parity, baseline and acceptance cases, and the domain fixture | `pgc-ri2-platforms/local_unsigned/verification/defects/` |
| `dossiers/collatz_conjecture/cases/`: the ledger, case and derivation defects | `pgc-ri2-domains/collatz_conjecture/verification/defects/` |
| `dossiers/LEDGER_TEMPLATE_V0.md`, `dossiers/CAPABILITY_MAP_V0.md` | Stay, in `pgc-ri2-transformation/catalogs/`. The template became `DOMAIN_LEDGER_TEMPLATE.md` (D28) |

Each new repository started on `dev/1` with its files as they were. Their history stays in
`pgc-ri2-transformation`'s log. Neither move changed a byte of any artifact. Every snapshot seals to
the same identity, every module builds to the same digest, and every generated element, seed and
run case regenerates identically. The regrouping renamed the run cases file to
`RUN_CASES_<DOMAIN>.json`, and the derivation record now names each input by file name and
digest, never by folder.

---

## Part VIII — Open Decisions

Two decisions stay open:

1. **The human/machine split.** Each lane family declares which fields of each kind a person writes
   and which a machine generates. For a domain, the ledger answers this: a machine generates both
   domain lanes (D13). The platform lanes still wait for the generator of §8.
2. **The independent checker.** We build the checker from the written formats only. Its language and
   its slice are open.

The work has closed five others:

| Decision | Closed by |
|---|---|
| The domain policy codes | Collatz fixed `DPNP` and `DPCN` (§16) |
| The predicate language | A subset of CEL, one evaluator shared by every reader (D12, D25) |
| Closure at execution | The sealed execution plan (§12, D21) |
| The object store | An index resolves governed content. The snapshot keeps each module as a component leaf (D25) |
| Domain side effects | `DBCS` is a domain kind (§13), and reaches the world through the platform (D23) |

---

## Part IX — Parking Lot

The parking lot holds ideas we take up when the work reaches them. We then keep, adapt, defer or
drop each one, and the disposition column records which.

### 23. High value, direct fit

| # | Idea | What it gives RI-2 | Disposition |
|---|---|---|---|
| P1 | **Keep closure apart from proposal for every deciding value.** Each input to a deciding step declares its position in `determine(S, π, C)`: closure, proposal or state. Only the closure carries rule parameters, taken from sealed content or governed state. Construction refuses a closure value taken from the payload, and refuses an undeclared outcome-changing constant in code. The determination record shows each deciding value, its position and its source (AI-2, SM-3, SM-8) | A requester never helps write the rule that judges it, and every rule appears in a declaration | Open |
| P2 | **Evidence that a rule can refuse.** Each rule ships a passing fixture, a breaking fixture, a mutation that lets the breaking fixture through, and a check that the refusal names the right rule | Every rule is shown able to refuse, for the right reason | Open |
| P3 | **Act view.** Inspection returns a whole act on one page: the workflow, its intent, contracts, events and transport contracts | A readable view of a whole act, while the domain family stays authoritative | Open |
| P4 | **Impact queries.** Declared inspection queries such as "who uses this contract?" and "what writes this store?" | Reviewers see the reach of a change before they make it | Open |
| P5 | **Refactoring as transformation.** Rename, promote and split rewrite every reference and declare the supersession | Nobody renames by hand | Open |
| P6 | **Measure which fields a machine can generate.** Envelope fields, runtime bindings and an intent's workflow follow from other content | Evidence for the human/machine split of Part V | Open |
| P7 | **Prose and formatting change no identity.** Editing prose or reformatting leaves every digest unchanged | A test the canonical form must pass | Open |
| P23 | **A shared catalog with coherence rules.** A catalog holds the items, the answers to choose from, and rules that tie answers together, such as "if C4-1 is yes then B-8 is crash-recovery". Each checklist names the catalog version it answers and keeps the full list, so it stays readable on its own. The seed tool refuses a checklist whose items differ from its catalog, and refuses one that breaks a rule, quoting the rule. A coherence rule that repeats a policy invariant cites the invariant instead of copying it. Changing a rule makes a new catalog version | Every new checklist starts coherent, and rules change in one place | Adapted: the ledger templates are the shared catalogs, and a question's `when` fact states a coherence rule (D28) |

### 24. Valuable, more work

| # | Idea | What it gives RI-2 | Disposition |
|---|---|---|---|
| P8 | **Checks over the whole composition:** effect chains, write authority, identity continuity against the previous snapshot, effect placement | Construction checks properties of the whole build | Open |
| P9 | **Acceptance as a determination.** Snapshot acceptance writes a determination record, admitted or refused | Part III already has it. This item tracks showing it working | Open |
| P10 | **Three acceptance checks kept apart:** snapshot integrity, runtime identity, execution trust | Nobody mistakes an intact snapshot for a trusted run | Open |
| P11 | **Intent, receipt, reconcile** for effects that change the outside world, with a sealed effect authorization | The platform never repeats or loses an external effect on restart | Kept, built in slice 3 (D23) |
| P12 | **Port classes** declared on capabilities: state read, captured input, observing effect, changing effect | Component imports enforce the difference between effects | Adapted: a transform imports nothing, and a side effect imports only the host functions its contract names (D22) |
| P13 | **Deterministic budget** as a declared, routable `BUDGET_EXHAUSTED` outcome, separate from the wall-clock deadline | Resource limits become governed outcomes | Adapted in slice 3.2: a component that runs out of fuel gives `budget_exhausted`. A step may route it. Otherwise the run stops with a closure failure (D27) |
| P14 | **Proof by scenario.** Each refusal a business declares has a scenario that triggers it (TR-23) | Every declared refusal is shown to happen | Open |
| P15 | **Declared gate acceptors.** Each gate names who may accept at it: a human role, an independent worker or a quorum | No single human bottleneck, and no unnamed acceptor | Open |
| P16 | **Demonstrations as artifacts.** The harness works out which demonstrations apply from the snapshot. Every demonstration proves it can fail | Conformance becomes a product, not a set of scripts | Open |

### 25. Later or optional

| # | Idea | What it gives RI-2 | Disposition |
|---|---|---|---|
| P17 | **Declared transformation phases** in a sealed transformation constitution | The pipeline governs its own repository (AI-17) | Open |
| P18 | **Read and write sets for each operation**, conflict units, chained state roots | Safe parallel execution and an order a checker can verify | Open |
| P19 | **Hash-chained evidence log**, and an attestation that names who made it | Evidence and attestation a third party can check | Open |
| P20 | **Profile completeness**, with environment and domain profiles | Every profile states what its claims depend on | Open |
| P21 | **Secret inputs and an MCP binding.** `class: secret` on inputs; MCP as a binding at the interaction boundary | The boundary marks sensitive data; a second interaction protocol | Open |
| P22 | **Extensions:** erasure under an append-only record, an emergency path that can only narrow, separation of duties for governance change | Capabilities the standard does not require yet | Open |
