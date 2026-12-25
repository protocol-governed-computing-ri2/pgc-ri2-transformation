# Architecture — `pgc-ri2-transformation`

This document describes what this repository is, what it owns, and what it never does. Read it
before any code. It assumes no prior familiarity with Protocol-Governed Computing.

For how the RI-2 repositories compose, see `.github/ARCHITECTURE.md`.

---

## 1. What this repo is

This is **how a definition becomes artifacts.** An owner signs what a domain must do, in a change
request, or a designer answers a ledger directly. This repository's tools turn either into the
ledger, check the answers, generate the lane artifacts, draft the proposals construction reads,
prove that every generated artifact matches its source, and package each release.

> A system starts as answers a designer confirms, and ends as artifacts a person accepts. This
> repository is the checked path between the two, and it refuses a step it cannot trace.

It also holds what every platform and domain shares: the CR template, the ledger templates, the
capability map, the platform lane map and the laws. And it holds the documents about building RI-2.

**What this repo is not.** It holds no platform and no domain. It runs before a snapshot exists, and
no snapshot ever admits a ledger. It is not part of the running system: no runtime calls a tool, and
no tool runs a request.

## 2. Where it sits

```text
   a signed CR, or a     ┌──────────────────────────────────────────────┐     lane artifacts,
   ledger answered  ────▶│  transformation          ← YOU ARE HERE      │───▶ proposals and run
   directly              │  tools/ by stage: change_request · ledger ·  │     cases in a platform
                         │  lanes · proposal · evidence · release       │     or domain folder
                         └───────────────────────┬──────────────────────┘           │
                                                 │ reads the platform only          ▼
                                                 │ from its sealed snapshot   construction
                                                 │                                  │
                                pgc-ri2-snapshot inspector ◀── sealed ◀─────────────┘
```

A domain's generators read what the platform offers from the platform's sealed snapshot, through
the inspector, and never from the platform's files. **A domain is always designed against a
baseline that already exists.**

## 3. The designer decides, the machine checks

Every platform and every domain answers one ledger, through one process
(`design/4a_design_dossier_process.md`):

| Role | Does |
|---|---|
| **Owner or designer** | Makes every decision: the purpose, the choices, the cases and the rules |
| **Worker or analyst** | Asks, records and translates. Proposes a default, and decides nothing |
| **Machine** | Checks, reports what comes next, and generates. Never edits an answer |

A domain takes its answers one of two ways:

- **From an approved change request** (`catalogs/CR_AUTHORING_GUIDELINES.md`). The owner approves a
  parent contract, one child contract per workflow, and their translation. Every binding clause
  carries a permanent name, and each translated element names the clauses it rests on. A later
  change holds only what it changes (D57). The tools compose `CR_0` to `CR_<n>` and project the
  ledger, the decision log and, from `CR_1` on, the ledger diff. Nobody edits what they project.
- **From a ledger answered directly.** A designer answers a copy of the template, and a worker logs
  each confirmed answer. `address_book` and `book_library` work this way.

A ledger question has a heading, one line of facts, its fields or options, and one answer:

````text
### A-7 · trust_root · What does a checker trust when it verifies the platform's evidence?
`one` · seeds `PPNP` · traces `6a` §7, EV-10
options: one operator key · quorum of keys
```yaml
one operator key
```
````

The facts line says how the answer is shaped, which artifact kinds it feeds, and where in the
standard the question comes from. A decision log beside the ledger records each answer with its
`origin` and digest. The machine refuses an answer that has no confirmed log entry.

**One grammar serves every template.** A platform ledger and a domain ledger ask different
questions, and one tool reads both.

## 4. The pipeline

**One command runs it.** `tools/build.py` builds a platform, or a domain on its platform, from the
ledger to an executable snapshot, and with `--package` to a release. It runs the tools in a fixed
order and decides nothing of its own. Each generator prints one `wrote <path>` line per file, and a
proposal lists exactly those files. A refusal stops the build and names its stage and its cause: the
designer's ledger, a generator, the baseline, or construction or a check. The CR tools run before
it, and the build starts from the projected ledger.

The chart follows one domain through every stage, from the owner's CR to a release. Stage 0 builds
the platform genesis that every domain builds on. A dashed grey box is a leaf: a file people read,
or a check's by-product, that no later stage reads.

```mermaid
flowchart TB
  classDef person fill:#fff4d6,stroke:#b8860b,color:#222
  classDef tool fill:#e8f0fe,stroke:#3b6fd8,color:#222
  classDef machine fill:#e6f4ea,stroke:#2e7d32,color:#222
  classDef made fill:#ffffff,stroke:#555,color:#222
  classDef leaf fill:#f2f2f2,stroke:#999,stroke-dasharray:4 3,color:#666
  classDef gate fill:#fdecea,stroke:#c62828,color:#222

  subgraph KEY["Key"]
    direction LR
    K1["written by a person"]:::person
    K2[["tool in tools/"]]:::tool
    K3(["machine in another repository"]):::machine
    K4["generated file"]:::made
    K5{{"check: passes or stops the build"}}:::gate
    K6["leaf: nothing reads it further"]:::leaf
  end

  subgraph PLAT["0 · Platform genesis · build.py platform"]
    PLED["platform ledger and decision log"]:::person
    LTS[["ledger/ledger_to_seeds.py"]]:::tool
    SEEDS["dossier/seeds/"]:::made
    STPL[["lanes/seeds_to_platform_lanes.py<br/>with catalogs/PLATFORM_LANE_MAP.md"]]:::tool
    PREG["platform registry/"]:::made
    SHARED["pgc-ri2-platforms/registry/<br/>kind contracts and constitutions"]:::person
    RTPG[["proposal/registry_to_proposal.py"]]:::tool
    GENP["GENESIS_PLATFORM.yaml"]:::made
    CCAP{{"ledger/check_capabilities.py<br/>with catalogs/CAPABILITY_MAP.md"}}:::gate
    CLM{{"lanes/check_lane_map.py<br/>every answer the map can meet"}}:::gate
    SEALG(["construct"]):::machine
    GEN[("sealed genesis")]:::made
  end
  PLED --> LTS --> SEEDS --> STPL --> PREG
  PREG & SHARED --> RTPG --> GENP --> SEALG --> GEN
  GENP --> CCAP
  SEEDS & SHARED --> CLM

  subgraph CRS["1 · Change request · change_request/"]
    CRF["cr_n/ parent and child contracts<br/>and their translation, approved by the owner"]:::person
    CRD[["contract.py"]]:::tool
    REV["the owner review<br/>refusals in order, ends, cases"]:::leaf
    DD[["draw_diagrams.py"]]:::tool
    DIA["cr_n/diagrams/"]:::leaf
    CCR{{"check_cr.py"}}:::gate
    REP["CHECK_REPORT"]:::leaf
    TTS[["template_to_schema.py"]]:::tool
    SCH["catalogs/CR_SCHEMA.md"]:::leaf
    PTL[["package_to_ledger.py"]]:::tool
  end
  CRF --> CRD --> REV
  CRF --> DD --> DIA
  CRF --> CCR --> REP
  TTS --> SCH
  CRF --> PTL

  subgraph LED["2 · Ledger · dossier/"]
    HAND["a ledger answered directly<br/>address_book, book_library"]:::person
    FULL["CR_n_FULL_DOMAIN_LEDGER"]:::made
    DEC["DOMAIN_DECISIONS"]:::made
    CASEQ["CASE_REQUESTS<br/>a domain that keeps records"]:::made
    DIFF["CR_n_DIFF<br/>from CR_1 on"]:::made
    DTL{{"ledger/diff_to_ledger.py<br/>must give the projection, byte for byte"}}:::gate
    CL{{"ledger/check_ledger.py check<br/>with kind contracts and ledger laws"}}:::gate
  end
  PTL --> FULL & DEC & CASEQ & DIFF
  HAND --> FULL & DEC
  DIFF --> DTL --> FULL
  FULL & DEC --> CL

  subgraph DER["3 · Derive · build.py stage 2 · lanes/"]
    LTM[["ledger_to_models.py"]]:::tool
    LTP[["ledger_to_policy.py"]]:::tool
    LTB[["ledger_to_behavior.py"]]:::tool
    LTMOD[["ledger_to_components.py"]]:::tool
    LTRC[["ledger_to_run_cases.py"]]:::tool
    RPOL["registry/domain-policy/<br/>profile, constitution, object and link types"]:::made
    RBEH["registry/domain-behavior/<br/>actor, workflow, contracts,<br/>side effects, event, ingress, egress"]:::made
    CRATE["implementation/CAPABILITY/<br/>store modules and mail side effects"]:::made
    DEVC["implementation/CAPABILITY/<br/>transforms, other side effects,<br/>every INPUT_SETS.json"]:::person
    RC["verification/RUN_CASES"]:::made
  end
  CL --> DER
  GEN -. "baseline, read through the inspector" .-> DER
  LTM --> RPOL
  LTP --> RPOL
  LTB --> RBEH
  LTMOD --> CRATE
  CASEQ --> LTRC
  LTRC --> RC

  subgraph SEAL["4 · Seal · proposal/ and construct"]
    RTP1[["registry_to_proposal.py"]]:::tool
    PP["DOMAIN_POLICY.yaml"]:::made
    CON1(["construct"]):::machine
    SPOL[("policy snapshot")]:::made
    RTP2[["registry_to_proposal.py"]]:::tool
    BP["DOMAIN_BEHAVIOR.yaml"]:::made
    CON2(["construct"]):::machine
    SBEH[("behavior snapshot")]:::made
    DRV[["lanes/draw_reading_views.py"]]:::tool
    VIEWS["views/"]:::leaf
  end
  RPOL --> RTP1 --> PP --> CON1 --> SPOL
  GEN --> CON1
  RBEH --> RTP2 --> BP --> CON2 --> SBEH
  SPOL --> CON2
  PP & BP --> DRV --> VIEWS

  subgraph BIND["5 · Realize and bind · pgc-ri2-execution"]
    CARGO(["cargo build"]):::machine
    WASM["component_cache/DIGEST.wasm"]:::made
    CHK(["check-component"]):::machine
    CREC["check records"]:::made
    LTB2[["lanes/ledger_to_behavior.py --checks"]]:::tool
    DERB["registry/domain-binding/<br/>runtime bindings"]:::made
    RTP3[["registry_to_proposal.py"]]:::tool
    BIP["DOMAIN_BINDING.yaml"]:::made
    CON3(["construct"]):::machine
    SX[("executable snapshot")]:::made
  end
  CRATE & DEVC --> CARGO --> WASM --> CHK
  SBEH & RC --> CHK
  CHK --> CREC --> LTB2 --> DERB --> RTP3 --> BIP --> CON3 --> SX
  SBEH --> CON3

  subgraph PROVE["6 · Run and prove"]
    direction LR
    RUN(["run-cases"]):::machine
    RREC["run record"]:::made
    RTD[["evidence/registry_to_derivation.py"]]:::tool
    DERJ["verification/DERIVATION"]:::made
    FS{{"from scratch: CR_n_FULL built again<br/>in its own store, snapshots compared"}}:::gate
    TMPS["temporary store<br/>deleted, or kept with --scratch"]:::leaf
  end
  SX & RC --> RUN --> RREC
  RREC & CREC --> RTD --> DERJ
  SX --> FS --> TMPS

  subgraph REL["7 · Release · release/"]
    direction LR
    STP[["snapshot_to_package.py"]]:::tool
    PKGR[("release package")]:::made
    PUB[["package_to_public_copy.py"]]:::tool
    PUBC["public copy<br/>decision logs withheld"]:::leaf
    TAG[["package_to_tag.py"]]:::tool
    TAGO["signed tag<br/>release/DOMAIN/cr-n"]:::leaf
  end
  SX & DERJ & RREC --> STP --> PKGR
  PKGR --> PUB --> PUBC
  PKGR --> TAG --> TAGO
  PKGR -. "the predecessor of CR_n+1" .-> DTL
```

| Stage | What happens | Where it stops |
|---|---|---|
| 0 · Platform genesis | `ledger_to_seeds.py` turns the platform ledger into one seed per lane. `seeds_to_platform_lanes.py` applies `catalogs/PLATFORM_LANE_MAP.md` and writes the platform's own lane artifacts. The genesis proposal adds the shared registry's kind contracts and constitutions, and must match the capability map. Construction seals it | A ledger answer not decided yet; a proposal that differs from the capability map |
| 1 · Change request | `contract.py` reads the contracts by permanent name. `package_to_ledger.py` composes `CR_0` to `CR_<n>` from the translations and projects the ledger. `draw_diagrams.py` and `check_cr.py` write views and a report for people | A contract that breaks the format; an untranslated clause; a committed projection that differs from a fresh one |
| 2 · Ledger | From `CR_1` on, `diff_to_ledger.py` applies the diff to the ledger before it, and must give the projection byte for byte. `check_ledger.py check` applies the kind contracts and the ledger laws | Any finding |
| 3 · Derive | Five generators read the ledger, and the platform through the inspector. They write the domain policy, the domain behavior, the generated Rust components and the run cases | A generator that refuses an answer |
| 4 · Seal | `registry_to_proposal.py` drafts the policy proposal, then the behavior proposal. Construction seals each on the snapshot before it. A change lists only the artifacts that differ, and removes what the ledger no longer gives | Construction's refusal, naming its rule |
| 5 · Realize and bind | Cargo builds each component into `component_cache/`. `check-component` checks it against the sealed behavior, the run cases and its `INPUT_SETS.json`. Each passing check record lets `ledger_to_behavior.py --checks` write a runtime binding, and the binding proposal seals the executable snapshot | A failing component check |
| 6 · Run and prove | `run-cases` runs every case end to end. `registry_to_derivation.py` regenerates every artifact, compares it with the registry, and writes the derivation record with its three measures. A change also builds its full ledger from scratch in a store of its own: the two executable snapshots may differ only in their chain (D57) | A failing run case; drift between a change and its build from scratch |
| 7 · Release | `snapshot_to_package.py` packages the chain of seals, the dossier and signed CRs, the run cases, the derivation record and the records. The next change names this package as its predecessor. A public copy and a signed tag branch off it | — |

**The leaves, and why each stays a leaf:**

- `package.yaml` is the composed full package, for a newcomer who wants the whole service in one
  place. Git ignores it, and the projection composes the CRs itself.
- `diagrams/` are the CR's drawings for the owner. They are committed, and read only by people.
- `carry/CHECK_REPORT_…` is the evidence the owner accepts a CR on. Git ignores it.
- `catalogs/CR_SCHEMA.md` tells an analyst what each element may hold. People read it.
- `views/` are reading views of the artifacts each proposal lists. The view of a shared policy
  artifact is the whole artifact, with the parts its block gives (D59). Git ignores them.
- The temporary store of a from-scratch build is deleted once it matches, unless `--scratch` keeps it.
- A public copy and a signed tag publish a release. Nothing in the pipeline reads them back.

**A file's extension says who writes it (D31).** A person writes `.md`: prose, and one fenced YAML
machine block. A tool writes `.yaml`: the machine block alone, under one comment line that names the
tool. The snapshot holds each block as canonical JSON.

## 5. The model view and the coherence laws

**One neutral view of a domain's model serves both ends.** `lib/model_view.py` builds the object
types, link types and the intent of each workflow from the ledger's answers. `lanes/check_models.py` builds the same
view from the generated artifacts. Both must be equal, byte for byte.

**The laws judge that view.** Each law sits in exactly one home. Where the standard has a
requirement behind a law, the law fills that requirement's row. Where it has none, the law lives in
the kind contract of the kind it judges, as a condition in the condition language. Kind contracts
are platform policy, so a domain cannot weaken them. The ledger checker applies the kind contracts'
conditions to the view (`check_ledger.py check --laws`), so a breach stops at the ledger, naming the
question to fix. Construction applies the same conditions again.

| Law | Every design meets | Home |
|---|---|---|
| S1 | Each object type declares one identity, which no mutable field can alter | `PPKC_OBJECT_TYPE` |
| S2 | Each field has a type from a closed list | `PPKC_OBJECT_TYPE` |
| S3 | Each link joins two declared object types and states its cardinality | `PPKC_LINK_TYPE` |
| S4 | Each state is reachable from an initial state, and each non-final state has a way out | `PPKC_OBJECT_TYPE` |
| K1 | An operation takes only fields of what it changes, or the records it names | `PPKC_WORKFLOW` |
| K2 | Each state change is a declared transition, and each link change says whether it adds or ends the link | `PPKC_WORKFLOW` |
| K3 | Every outcome has a result class, and the runtime stops on an outcome its step does not route | The ledger laws; the runtime (EX-5) |
| K4 | An optional input states its value when empty, and the runtime fills it | `PPKC_WORKFLOW`; the runtime |
| K5 | Every change has a capability bound behind it, and a run makes only the changes its operation declares | The ledger laws; the runtime grant |
| K6 | An operation's changes commit as one whole | The runtime's record store (SM-7a) |
| G1 | Each operation names who may call it, and each object type names its owner field | `PPKC_OBJECT_TYPE`; the ledger checker |
| G2 | The domain owner holds a domain role, never a platform role | `PPKC_DOMAIN_PROFILE` |
| G3 | An operation on a record checks that the caller owns that record | The command grant's `on_record`; the runtime |
| N1 | A name mirrors the reference it rests on: a workflow's ingress and egress carry its name, a capability its contract's, a binding its capability's, and a check contract its workflow's | The workflow, transport, capability and binding kind contracts |
| K9 | A check step runs at least one rule | `PPKC_WORKFLOW` |
| K10 | A workflow that changes an existing record names it in `key`, through a reference input of that record's type. One that changes `every` record of one owner names the owner, and no event carries those records | `PPKC_WORKFLOW` |
| I1 | An input that holds a reference names the object type it refers to | `PPKC_WORKFLOW` |
| V1 | An event that carries a record names one of its carried records as its subject | `PPKC_DOMAIN_EVENT` |
| V2 | An event carries only references to record types its workflow changes | `PPKC_DOMAIN_EVENT`; `PPKC_WORKFLOW` |
| V3 | A carried field belongs to its record type | `PPKC_DOMAIN_EVENT` |
| V4 | An event carries no field that an operation erases, so no trail and no other member holds an erasable value | `PPKC_DOMAIN_EVENT`; the ledger checker |
| T1 | Each ingress path is one command or one event, at most one is a command, and each path fills its workflow's intent | `PPKC_TRANSPORT_INGRESS`; `PPKC_WORKFLOW` |
| T2 | An event path takes only the records and fields its event carries | `PPKC_TRANSPORT_INGRESS` |
| T3 | Each path of a workflow's ingress has a grant in the workflow's security binding, and each grant matches a path | `PPKC_DOMAIN_SECURITY_BINDING` |
| U1 | Each grant of a security binding holds exactly one trigger under a name of its own, and a binding holds at most one command grant | `PPKC_DOMAIN_SECURITY_BINDING` |
| U2 | A command grant names only actors its domain declares | `PPKC_DOMAIN_SECURITY_BINDING` |
| U3 | A grant's condition is one its own domain's constitution states over the event, for the workflow's operation | `PPKC_DOMAIN_SECURITY_BINDING` |
| C1 | An event path into a workflow with a key fills the key from a carried record of the key's type | `PPKC_WORKFLOW` |
| W1 | A join waits on a record its event carries, in states of that record's lifecycle, of a type the workflow reads or changes | `PPKC_WORKFLOW` |
| D1 | A deadline waits in a state its record can leave, for a positive time, and its key takes the record | `PPKC_WORKFLOW` |
| B1 | A binding gives its component the fuel a run earns: a positive base, and costs per record and per request byte of at least zero | `PPKC_DOMAIN_EXECUTION_RUNTIME_BINDING` |
| F1 | Each member of a federation manifest is a sealed domain binding the store holds under its release name, that passes acceptance, on the manifest's platform | `PPKC_FEDERATION_MANIFEST`; construction, through the store |
| F2 | Each domain appears once in a manifest version | `PPKC_FEDERATION_MANIFEST` |
| F3 | Each subscription joins an event its publisher's sealed binding publishes to a member event path of its subscriber that takes it, and each field that path takes is one the event carries | `PPKC_FEDERATION_MANIFEST`; construction, through the store |
| F4 | Each member event path of a member is listed as a subscription in the manifest | `PPKC_FEDERATION_MANIFEST`; construction, through the store |
| F5 | Each manifest version seals on the version before it, and version 0 on its platform's genesis | `PPKC_FEDERATION_MANIFEST`; construction, through the store (SU-13) |
| F6 | Each member's sealed profile accepts the federation its manifest composes | `PPKC_FEDERATION_MANIFEST`; `PPKC_DOMAIN_PROFILE`; construction, through the store |
| F9 | Each member can do its part of each duty in the federation's constitution: the starting member announces the event, asks each bound member, takes the answer owed and sets a deadline within the duty's time, and each bound member's service gives that answer | `PPKC_FEDERATION_CONSTITUTION`; construction, through the store |
| F10 | No two duties order one member to do opposite things to the same thing, unless one names the other as an exception | `PPKC_FEDERATION_CONSTITUTION` |
| P1 | A field an operation erases is an attribute that no record requires, of the record the operation changes | `PPKC_OBJECT_TYPE`; the ledger checker |
| O1 | Each field of a kind contract has a position, numbered 1 to n among its siblings | `PPKC_KIND_CONTRACT`; both readers |

A law that judges answers outside the model view, such as result classes, bindings and messages,
lives in `catalogs/DOMAIN_LEDGER_LAWS.md`, again as a condition. The ledger checker applies these
too, and reports a breach under `laws`.

The regression aims to exercise every law in `catalogs/COHERENCE_LAWS.md`
at its declared stage. The case runners report their outcomes in fixture
order. `tools/tests/measures.py` matches each report to the exact fixture
and reports four measures (D121).

- Law coverage counts explicit `law` references on defects refused as expected.
- Defect detection counts expected refusals. Controls must succeed separately.
- Mutation detection reports the run-case model's predictions for removed rules.
- Escapes count missed refusals. A law can deliberately stop a defect later
  than the ledger.

Runtime, state and federation case counts describe behavior. A case with an
unresolved declared blocker earns no pass. Repeated executions count each time.

When construction refuses a generated candidate, the build names the ledger questions behind it,
from the candidate's provenance.

## 6. Everything that decides is data

No tool holds a rule about a particular platform or domain.

- **The templates hold the questions.** `catalogs/CR_PARENT_TEMPLATE.md`, `catalogs/CR_CHILD_TEMPLATE.md`,
  `catalogs/PLATFORM_LEDGER_TEMPLATE.md` and `catalogs/DOMAIN_LEDGER_TEMPLATE.md` list every
  question, its shape and the kinds it feeds. A question keeps its id for life. Each template is
  one file with no version, and every ledger answers the current one.
- **The capability map holds the implications.** `catalogs/CAPABILITY_MAP.md` works out each
  platform's read operations and capabilities from its answers. Nobody chooses them.
- **The lane map holds the platform's transformation rules.** `catalogs/PLATFORM_LANE_MAP.md`
  says how each field of each platform artifact comes from the seeds. `lanes/check_lane_map.py`
  proves that every artifact it can write fits its kind contract (D58).
- **The constitutions and kind contracts hold the rules.** A rule that spans artifacts is a
  condition in the condition language (`design/4c_design_condition_language.md`). The checker evaluates it, and
  its code holds no rule.

**Every generated artifact records where it came from:** the generator, the ledger identity and the
answers it read, each by question and digest.

## 7. What it owns, and what it never does

**It owns:**

- **the CR tools:** numbering a CR, composing a later CR with the ones before it, checking it,
  projecting the ledger, decision log, case requests and diff, and drawing its diagrams;
- **the ledger tools:** checking a ledger, reporting what comes next, digesting an answer, applying
  a diff, rebasing a change, writing a platform's seeds, and comparing a proposal with the
  capability map;
- **the generators:** the platform lanes, and the domain's model, policy, behavior, Rust components,
  run cases and proposals;
- **the evidence tools:** derivation, the record shape and chain checks, and the parity check;
- **the release tools:** the package, the public copy and the signed tag;
- **the reference checker:** the small Python reader of genesis proposals that construction must
  match, report for report;
- **the shared catalogs and the design documents.**

**It never:**

- **holds content.** Each tool takes its CR, ledger, registry, proposal and case files as arguments.
  Each platform and domain keeps its own cases and planted defects.
- **reads a platform's files from a domain tool.** The domain generators read the platform only from
  a sealed snapshot, through the inspector, and record each read with the digest of its answer.
- **lets a worker decide.** A worker drafts and records. The owner or designer confirms, and the
  machine checks.
- **puts a ledger in a snapshot.** A ledger defines what a system requires. It is not part of the
  system. A release package carries it beside the snapshots.
- **depends on anything beyond the Python standard library.**

## 8. Try it: ask a ledger where it stands

From a domain folder, check the web_contacts ledger under its laws:

```sh
cd ~/protocol-governed-computing-ri2/pgc-ri2-conformance/web_contacts
T=../../pgc-ri2-transformation
K=../../pgc-ri2-platforms/registry/platform-policy/KIND_CONTRACT
python3 -I $T/tools/ledger/check_ledger.py check $T/catalogs/DOMAIN_LEDGER_TEMPLATE.md \
  dossier/CR_1_FULL_DOMAIN_LEDGER_WEB_CONTACTS.md dossier/DOMAIN_DECISIONS_WEB_CONTACTS.md \
  --laws $K/PPKC_OBJECT_TYPE.md $K/PPKC_LINK_TYPE.md $K/PPKC_WORKFLOW.md $T/catalogs/DOMAIN_LEDGER_LAWS.md
```

```text
template: 0 findings
shape: 0 findings
…
laws: 0 findings
model: 0 findings
decisions: 0 findings

ledger: 24 of 24 questions answered
```

Then ask a platform ledger what comes next:

```sh
cd ../../pgc-ri2-platforms/platforms/signed_federated
T=../../../pgc-ri2-transformation
python3 -I $T/tools/ledger/check_ledger.py next $T/catalogs/PLATFORM_LEDGER_TEMPLATE.md \
  dossier/CR_0_FULL_PLATFORM_LEDGER_SIGNED_FEDERATED.md dossier/PLATFORM_DECISIONS_SIGNED_FEDERATED.md
```

The tool reads nothing but the files it is handed. **The dossier is the only state**, so any worker
can pick up where another stopped. For an incomplete ledger, the tool names the next question
instead of guessing an answer. This one prints `next: every question is answered`.

## 9. Two readers, one report

The reference checker, `lanes/check_lanes.py`, reads the same constitutions as the Rust
construction. For every genesis proposal and every planted defect, the two must give the same
report. `evidence/check_parity.py` runs both and compares them. The checker stays small on purpose:
it is the second reader that keeps construction honest.

## 10. Layout

A tool's folder names its stage, and its file name names its kind (D56): a transformation is
`<from>_to_<to>.py`, a check `check_<what>.py`, a drawing `draw_<what>.py`.

```text
tools/
    build.py               one command: every stage in order, each refusal with its cause
    change_request/        contract.py             a change's contracts → every clause by name, and the owner review
                           package_to_ledger.py    CR_0 to CR_n → ledger, decision log, case requests, diff
                           check_cr.py             a change → its check report
                           draw_diagrams.py        CR_0 to CR_n → diagrams/
                           template_to_schema.py   RI-2's template and laws → catalogs/CR_SCHEMA.md
    ledger/                check_ledger.py         check · next · digest · view · rebase, for every template
                           diff_to_ledger.py       a ledger and its diff → the next full ledger
                           ledger_to_seeds.py      a platform ledger → one seed per lane
                           check_capabilities.py   a proposal compared with the capability map
    lanes/                 seeds_to_platform_lanes.py  a platform's seeds → its own lane artifacts
                           check_lane_map.py       the lane map against the kind contracts
                           ledger_to_models.py     a domain ledger → its object and link types
                           ledger_to_policy.py     a domain ledger → the domain policy lane
                           ledger_to_behavior.py   a domain ledger → the domain behavior lane and bindings
                           ledger_to_components.py    a domain ledger → its generated components
                           ledger_to_run_cases.py  a domain ledger → its run cases
                           ledger_to_federation.py a federation ledger and the store → its profile and manifest
                           check_lanes.py          the reference checker
                           check_models.py         a domain's model against its kind contracts
                           check_rows.py           a constitution's rows against the standard
                           check_census.py         the standard's requirements, each in one place
                           draw_reading_views.py   a proposal → reading views
    proposal/              registry_to_proposal.py a registry → a proposal construction reads
    evidence/              registry_to_derivation.py  regenerate, compare, write the derivation record
                           check_records.py        each record against the shape the platform defines
                           check_chain.py          a domain's chain of execution records
                           check_parity.py         the reference checker and construction, report for report
                           ri2_sloc.py             how much of RI-2 is declared behavior, and how much is code
    release/               snapshot_to_package.py  a chain of seals → a release package
                           package_to_public_copy.py  a package → a copy with the decision logs withheld
                           package_to_tag.py       a package → a signed tag
                           rebase_on_genesis.sh    after a platform policy change: rebase every chain onto the new genesis
                           cut_instance.sh         cut instance N: the release commits, the tag and dev/N+1
    lib/                   ledger.py baseline.py condition_language.py model_view.py  what the tools import
    tests/                 *_cases.py plant.py plant_component.py measures.py  the planted defects and the measures

catalogs/                  the CR template, the ledger templates, the capability map, the platform lane
                           map, the ledger laws, the coherence laws and the CR schema
design/                    the design, the dossier process, the CR format, the condition language and
                           the release package (design/README.md lists them)
doc/                       the workspace: the session handoff, the runbook, the roadmap and the proposed
                           standard revision
```

## 11. Rules this repo enforces

1. **The owner or designer decides.** The machine writes only what was confirmed, and refuses an
   answer without a confirmed log entry.
2. **Every ledger asks exactly its template's questions.** When a template changes, the machine
   migrates every ledger by question id.
3. **A generated artifact has one producer.** Nobody edits it. Derivation refuses one that differs
   from its regeneration.
4. **Every generated field records where it came from.**
5. **A domain reads its platform only from a sealed snapshot.**
6. **Tools hold no content**, and read only the files they are handed.
7. **The checker and construction give the same report** for every genesis proposal.
8. **A later CR holds only its change, and every change equals a build from scratch** (D57).
9. **The tools use only the Python standard library.**

## 12. How to know it works

```sh
cd ~/protocol-governed-computing-ri2
bash pgc-ri2-conformance/conform.sh --clean
```

The clean regression deletes every seed, generated artifact, run case file and proposal,
regenerates them from the ledgers and CRs, and compares each with its old bytes. Along the way it
checks every signed CR, builds each release chain, and runs every planted defect: ledger, model,
case, behavior, policy, derivation, parity, baseline and planted components. A tool that stops refusing
what it should fails the run.

## 13. Where to read more

`design/README.md` lists every design document and says when to read it. `doc/` holds the
work in progress: `SOTU.md`, `ROADMAP.md`, `RELEASES.md`, `PROPOSED_STANDARD_REVISION.md` and the working notes of the slice under way, which go when the
slice closes.
