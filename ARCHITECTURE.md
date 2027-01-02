# Architecture — `pgc-ri2-transformation`

This document describes what this repository is, what it owns, and what it never does. Read it
before any code. It assumes no prior familiarity with Protocol-Governed Computing.

For how the RI-2 repositories compose, see `.github/ARCHITECTURE.md`.

---

## 1. What this repo is

This is **how a definition becomes artifacts.** The owner of a domain approves rules, in its change requests. The designer
of a platform or a federation answers a ledger. This repository's tools check both, generate the lane artifacts, draft the
proposals construction reads, prove that every generated artifact matches its source, and package each release.

> A system starts as decisions a person confirms, and ends as artifacts a person accepts. This
> repository is the checked path between the two, and it refuses a step it cannot trace.

It also holds what every platform and domain shares: the ten categories of rules, the templates of a change request, the
ledger templates, the capability map, the platform lane map, the laws and the rules of the model. And it holds the documents
about building RI-2.

**What this repo is not.** It holds no platform and no domain. It runs before a snapshot exists, and
no snapshot ever admits a rule or a ledger as people wrote it. It is not part of the running system: no runtime calls a tool, and
no tool runs a request.

## 2. Where it sits

```text
   an approved change    ┌──────────────────────────────────────────────┐     lane artifacts,
   request, or a    ────▶│  transformation          ← YOU ARE HERE      │───▶ proposals and run
   ledger                │  tools/ by stage: rules · ledger · lanes ·   │     cases in a platform
                         │  proposal · evidence · release               │     or domain folder
                         └───────────────────────┬──────────────────────┘           │
                                                 │ the federation reads each        ▼
                                                 │ member from its sealed      construction
                                                 │ snapshot                         │
                                pgc-ri2-snapshot inspector ◀── sealed ◀─────────────┘
```

**A domain is always designed against a platform that already exists.** Construction seals its rules' artifacts on the
platform's sealed genesis, and judges them by the policy sealed there.

## 3. People decide, the machine checks

| Role | Does |
|---|---|
| **Owner or designer** | Makes every decision: the purpose, the choices, the cases and the rules |
| **Worker** | Asks, records and drafts. Proposes an answer, and decides nothing |
| **Machine** | Checks, reports what is open, and generates. Never edits an answer |

### A domain is rules

**A domain's change requests are its complete source** (D214). `doc/WRITING_A_DOMAIN.md` gives the process.

| File | Holds |
|---|---|
| The parent | The shared answers, the information model, the other shared rules, and where test cases start |
| One child for each workflow | The answers, rules and test cases of that workflow |
| The bindings | What carries the rules out on the platform: names and doors |

- **Each rule holds one decision,** in one of ten categories, each with a closed list of patterns (`catalogs/RULE_CATEGORIES.md`).
- **The information model comes first** (D224). It states each record's moves, and the build refuses a workflow that makes another one.
- **The machine writes each rule's sentence from its fields.** So what the owner reads and what the machine reads always agree.
- **An open question stops the build.** So does a contradiction, a name that no rule declares, and a rule that changed after its
  approval.
- **A player works out every test case from the rules alone.** The engine then runs the same case on the sealed domain, and
  both must agree.

**One tool turns rules into artifacts.** `tools/rules/generate.py` writes them. Each rule of a child goes into its workflow, and each
rule of the parent goes into the constitution once. So a new workflow adds no row to the constitution (D217).

| Rules | The machine generates |
|---|---|
| Grant, Trigger, Guard, Action, Response, and what the caller gives | One `DBWF` for each workflow: its start paths and grants, its guards, the shared tests it runs, its steps, outcomes, words and event |
| Definition | `DPRT` for each record that the domain keeps, `DBAC` and `DEID` for who acts, and the meaning of each word. A word with a test gives one row and one condition of the `DPCN` |
| Constraint, Ban, Trust | One row of the domain's `DPCN` for each rule, with the workflows it reaches |
| Duty | A row of the `DPCN`, and the report `duties.py` gives on a running domain |
| A request to another member, or its answer | `DBSC`, and the crossing in each `DBWF` |
| Work done by an outside system | `DBCS`, its component in Rust, and its `DERB` |
| Definition `computed` | `DBCT`, the shell of its component, and its `DERB`. Somebody writes the algorithm inside, beside the change request |
| Definition `subdomain` | `DPSD` |
| The front of the parent | `DPNP` and `DPAU` |

### A platform or a federation is a ledger

`doc/DOSSIER_PROCESS.md` gives the process. A ledger question has a heading, one line of facts, its fields or options, and one
answer:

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

### Two limits on behavior

1. **Conditions decide, and components compute.** A guard refuses and a route chooses, each by a condition in the condition
   language (`SPECIFICATION.md` §6 in `pgc-ri2-snapshot`). Each evaluation runs within a fixed budget.
2. **Workflows never loop.** A workflow is a finite path, so a checker finds every
   reachable outcome and refuses one that goes unanswered (CP-13, GC-15). Repetition lives inside a
   component, bounded by its budget.

### Capabilities, by what they can observe

- **A `DBCT` reads only its inputs and returns only its outputs.** The same inputs always give the
  same outputs, and its component reaches nothing outside.
- **A `DBCS` acts outside the run:** it reaches an outside system. Its
  component imports only the doors its declaration names.
- **The state operations alone read and change records,** so no component does.

### What a changed platform answer costs

Each platform ledger question says what its answer feeds, and that decides what a change of answer
costs:

| Questions | Feed | A changed answer |
|---|---|---|
| Part A | The normative profile (`6a`): `PPNP`, `PPKV`, `PPEC`, `PPAD`, `PPCN` | Makes a new profile, so a new genesis. Two parties accept it |
| Part B | The environment profile (`6b`): `PPEP` | Makes a new genesis, because construction seals the environment profile with the platform |
| Part C, except C1-5 and C1-6 | Platform behavior and binding: the `PB` and `PE` kinds, and the outside systems | Makes a new genesis, judged by the same profile |
| C1-5 and C1-6 | The deployment seed: the substrate, and how many nodes run each role | Changes where the platform runs and never its results. The snapshot stays the same |
| P-1 and X-1 to X-3 | Nothing | Changes nothing the machine generates |

So one snapshot runs unchanged on one node or on many. Every other platform change seals a new
genesis, and each domain reseals on it (D40). No domain's rules change, and no approval moves.

---

## 4. The pipeline

**Two commands run it.** `tools/build.py` builds a platform or a federation, from its ledger to a sealed snapshot.
`tools/rules/generate.py` builds a domain from its rules, and `tools/rules/checks/seal_and_run.py` seals the result, runs its
cases and packages each release. A refusal stops the build and names its cause: the rule or the answer, a generator, the
baseline, or construction or a check.

The chart follows one domain through every stage, from the owner's change request to a release. Stage 0 builds
the platform genesis that every domain builds on. A dashed grey box is a leaf: a file people read, that no later stage reads.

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
    SHARED["pgc-ri2-platforms/registry/<br/>kind definitions and constitutions"]:::person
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

  subgraph CRS["1 · Change request · rules/generate.py"]
    CRF["cr_n/ parent, children and bindings"]:::person
    SAY[["say"]]:::tool
    READ{{"every file fits its template,<br/>and every rule its category"}}:::gate
    PLAY{{"the player works out<br/>every test case from the rules"}}:::gate
    APP{{"the appointed key signed<br/>exactly these rules"}}:::gate
  end
  CRF --> SAY --> CRF
  CRF --> READ --> PLAY --> APP

  subgraph DER["2 · Derive · rules/generate.py build"]
    REG["registry/<br/>policy, behavior and binding"]:::made
    CRATE["implementation/COMPONENT/"]:::made
    RC["verification/<br/>RUN_CASES and STORE_CASES"]:::made
  end
  APP --> REG & CRATE & RC

  subgraph SEAL["3 · Realize and seal · rules/checks/seal_and_run.py"]
    CARGO(["cargo build"]):::machine
    CHK(["check-component"]):::machine
    PROP["construction_proposals/<br/>policy, behavior, binding"]:::made
    CON(["construct, one lane at a time"]):::machine
    SX[("executable snapshot")]:::made
  end
  CRATE --> CARGO --> CHK
  REG --> PROP --> CON --> SX
  CHK --> CON
  GEN --> CON

  subgraph PROVE["4 · Run and prove"]
    RUN(["run-cases, on the engine"]):::machine
    STORE{{"the store holds exactly<br/>what the rules leave there"}}:::gate
    PLANT{{"rules/checks/check_planted.py<br/>each planted mistake is noticed"}}:::gate
  end
  SX & RC --> RUN --> STORE
  CRF --> PLANT

  subgraph REL["5 · Release · release/"]
    direction LR
    STP[["snapshot_to_package.py"]]:::tool
    PKGR[("release package")]:::made
    TAG[["package_to_tag.py"]]:::tool
    TAGO["signed tag<br/>release/DOMAIN/cr-n"]:::leaf
  end
  STORE --> STP --> PKGR --> TAG --> TAGO
```

| Stage | What happens | Where it stops |
|---|---|---|
| 0 · Platform genesis | `ledger_to_seeds.py` turns the platform ledger into one seed per lane. `seeds_to_platform_lanes.py` applies `catalogs/PLATFORM_LANE_MAP.md` and writes the platform's own lane artifacts. The genesis proposal adds the shared registry's kind definitions and constitutions, and must match the capability map. Construction seals it | A ledger answer not decided yet; a proposal that differs from the capability map |
| 1 · Change request | `generate.py` reads `CR_0` to `CR_<n>`, each on the one before it. It holds every file to its template, every rule to its category's patterns, and every name to the rule that declares it. The player then works out every test case | A file that departs from its template; a sentence out of date; an open question; a contradiction; a case the rules answer otherwise; rules the owner has not approved |
| 2 · Derive | The same tool writes the artifacts, the components and the cases, with what the store must hold after each | — |
| 3 · Realize and seal | Cargo builds each component, and `check-component` checks it before a binding names it. Construction seals policy, behavior and binding, each on the snapshot before it. A change lists only the artifacts that differ | A failing component check; construction's refusal, naming its rule |
| 4 · Run and prove | `run-cases` runs every case end to end, and the store after each must match. `check_planted.py` plants one mistake at a time | A failing case; a mistake that nothing notices |
| 5 · Release | `snapshot_to_package.py` packages the chain of seals, the change requests with their rules, the cases and the records. A signed tag branches off the package | — |

**A federation takes the platform's way.** `build.py federation` checks its ledger, reads each member from its sealed snapshot, and
seals the profile and the manifest.

**A file's extension says who writes it (D31).** A person writes `.md`: prose, and one fenced YAML
machine block. A tool writes `.yaml`: the machine block alone, under one comment line that names the
tool. A bindings file is the one exception: people keep it beside a change request, as `.yaml`. The snapshot holds each block as
canonical JSON.

## 5. The coherence laws

**A law says how declarations fit together.** Each law sits in exactly one home. Where the standard has a
requirement behind a law, the law fills that requirement's row. Where it has none, the law lives in
the kind definition of the kind it judges, as a condition in the condition language. Kind definitions
are platform policy, so a domain cannot weaken them. Construction applies every condition. A few laws the generator holds first, so
a mistake stops at the rule that holds it.

`catalogs/COHERENCE_LAWS.md` lists every law, with the stage where it stops a defect. Its letter says what
the law is about:

| Laws | About |
|---|---|
| S | Records: identity, types, states, and the steps that act on them |
| K, I | Operations: what each one takes, changes and answers |
| G, U | Who may start an operation: identification, grants and separations |
| M | Subdomains |
| V, E | Events |
| T, C, W, D | Start paths, waits and deadlines |
| P | Protected fields, disclosures and the platform's own declarations |
| X | Changes to outside systems |
| A, N, B, O | Members, names, bindings, kind definitions and fragments |
| F | Federations |

**The laws are part of a larger list.** `catalogs/MODEL_RULES.md` holds the 122 rules of the model. Each
one names the requirements of the standard it carries and the laws that plant its defects.
`lanes/check_model_rules.py` says what proves each rule, and at which stage, or what it waits for.

The regression aims to exercise every law in `catalogs/COHERENCE_LAWS.md`
at its declared stage. The case runners report their outcomes in fixture
order. `tools/tests/measures.py` matches each report to the exact fixture
and reports the measures (D121).

- Law coverage counts explicit `law` references on defects refused as expected.
- Defect detection counts expected refusals. Controls must succeed separately.
- Mutation detection reports the run-case model's predictions for removed rules.
- Escapes count missed refusals. A law can deliberately stop a defect later
  than the rules.

Runtime, state and federation case counts describe behavior. A case with an
unresolved declared blocker earns no pass. Repeated executions count each time.

When construction refuses a generated artifact, its provenance names the rules behind it.

## 6. Everything that decides is data

No tool holds a rule about a particular platform or domain.

- **The templates hold the questions.** `catalogs/CR_PARENT_TEMPLATE.md` and `catalogs/CR_CHILD_TEMPLATE.md` ask what a domain must do.
  `catalogs/PLATFORM_LEDGER_TEMPLATE.md` and `catalogs/FEDERATION_LEDGER_TEMPLATE.md` ask what a platform or a federation is. Each
  is one file with no version.
- **The catalog holds the patterns.** `catalogs/RULE_CATEGORIES.md` lists everything a rule may say, with its sentence. A check holds
  the generator to it, word for word.
- **The capability map holds the implications.** `catalogs/CAPABILITY_MAP.md` works out each
  platform's read operations and capabilities from its answers. Nobody chooses them.
- **The lane map holds the platform's transformation rules.** `catalogs/PLATFORM_LANE_MAP.md`
  says how each field of each platform artifact comes from the seeds. `lanes/check_lane_map.py`
  proves that every artifact it can write fits its kind definition (D58).
- **The constitutions and kind definitions hold the rules.** A rule that spans artifacts is a
  condition in the condition language (`pgc-ri2-snapshot/SPECIFICATION.md` §6). The checker evaluates it, and
  its code holds no rule.

**Every generated artifact records where it came from:** the generator, and each rule it rests on, by address and digest. A platform's
artifact names its seed, and a federation's its ledger questions.

**Three rules keep generated content honest:**

1. **Every generated field records where it came from** (EV-12): the generator and the registers it
   read.
2. **Construction regenerates every generated field and compares.** If a field has drifted from its
   generator, construction refuses the build.
3. **A human edit turns a generated field into an authored field.** The front end marks the field as
   authored. Generated content never quietly becomes authored content.

**No prose names what its block lacks.** New artifacts start with no prose. The reason for a rule
sits in a data field, such as `means`, `reason` or `because`. `tools/lanes/draw_reading_views.py`
writes a reading view of each artifact from its machine block, and with `--compare` it reports
prose that its block does not back. The view of a shared policy artifact is the whole artifact: its
author writes only what the block cannot say, and the view adds the parts its kind shares (D59).

---

## 7. What it owns, and what it never does

**It owns:**

- **the rule tools:** checking a change request, writing each rule's sentence, playing its cases, signing who approves and each approval,
  building the domain, checking it on the engine, and reporting the duties it still owes;
- **the ledger tools:** checking a platform's or a federation's ledger, reporting what comes next, digesting an answer, applying
  a diff, rebasing a change, writing a platform's seeds, and comparing a proposal with the
  capability map;
- **the lane tools:** the platform's and the federation's artifacts, and the proposals;
- **the evidence tools:** the record shape, envelope and chain checks, and the parity check;
- **the release tools:** the package, the signed tag and the PyPI packages;
- **the reference checker:** the small Python reader of genesis proposals that construction must
  match, report for report;
- **the shared catalogs, and the documents about RI-2 in `doc/`.**

**It never:**

- **holds content.** Each tool takes its CR, ledger, registry, proposal and case files as arguments.
  Each platform and domain keeps its own cases and planted defects.
- **lets a worker decide.** A worker drafts and records. The owner or designer confirms, and the
  machine checks.
- **puts rules or a ledger in a snapshot.** They define what a system requires, and are not part of the
  system. A release package carries a domain's change requests beside its snapshots.
- **depends on anything beyond the Python standard library.**

## 8. Try it

**Build the smallest domain from its rules:**

```sh
W=~/protocol-governed-computing-ri2
T=$W/pgc-ri2-transformation/tools
python3 -I $T/rules/generate.py build $W/pgc-ri2-conformance/web_fun/dossier/change_requests/cr_0 --ri2 $W --into $(mktemp -d)/built
```

It says how many artifacts and cases it wrote, and from how many rules.

**Ask a platform ledger what comes next:**

```sh
cd $W/pgc-ri2-platforms/platforms/signed_federated
python3 -I $T/ledger/check_ledger.py next $T/../catalogs/PLATFORM_LEDGER_TEMPLATE.md \
  dossier/CR_0_FULL_PLATFORM_LEDGER_SIGNED_FEDERATED.md dossier/PLATFORM_DECISIONS_SIGNED_FEDERATED.md
```

For an incomplete ledger, the tool names the next question instead of guessing an answer. This one prints
`next: every question is answered`.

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
    build.py               one command: a platform or a federation, from its ledger to a sealed snapshot
    rules/                 generate.py             a change request → its sentences, its approval, the domain and its cases
                           catalog.py, template.py the patterns of each category, and the questions of each template
                           change_request.py, domain.py  the files of a change, on the ones before it → one checked domain
                           cases.py, outside.py, worked.py  the player, work that an outside system does, and computations
                           artifacts.py, realize.py  a checked domain → its artifacts and components
                           approval.py             who approves a domain's rules, and each signed approval
                           duties.py               the rules and a running domain's data → each duty it still owes
                           checks/                 the catalog against the code, every case on the engine, each planted mistake
    ledger/                check_ledger.py         check · complete · next · digest · rebase, for both templates
                           diff_to_ledger.py       a ledger and its diff → the next full ledger
                           ledger_to_seeds.py      a platform ledger → one seed per lane
                           check_capabilities.py   a proposal compared with the capability map
    lanes/                 seeds_to_platform_lanes.py  a platform's seeds → its own lane artifacts
                           check_lane_map.py       the lane map against the kind definitions
                           ledger_to_federation.py a federation ledger and the store → its profile and manifest
                           check_lanes.py          the reference checker
                           check_rows.py           a constitution's rows against the standard
                           check_census.py         the standard's requirements, each in one place
                           check_model_rules.py    the model's rules, and what proves each one
                           check_explained.py      the platform's conditions, against their plain explanations
                           draw_platform_map.py    the platform's map, from its genesis and `catalogs/PLATFORM_CONCERNS.md`
                           check_proofs.py         each test a constitution cites, against the tests that exist
                           check_premises.py       each premise of a proof, against the laws and the tests
                           draw_reading_views.py   a proposal → reading views
    proposal/              registry_to_proposal.py a registry → a proposal construction reads
    evidence/              check_records.py        each evidence record against the shape the platform defines
                           check_envelopes.py      each kept record and announced event against its envelope
                           check_chain.py          a domain's chain of execution records
                           rejudge_records.py      each recorded decision, worked out again from the sealed snapshot
                           check_parity.py         the reference checker and construction, report for report
                           run_federation_cases.py, run_federation_link.py  the federation's cases, in one process and over the link
                           run_deployment.py       the federation's story through the pages, on each deployment file
                           show_store.py           a domain's store → one JSON text
                           ri2_sloc.py             how much of RI-2 is declared behavior, and how much is code
    release/               snapshot_to_package.py  a chain of seals → a release package
                           package_to_tag.py       a package → a signed tag
                           build_packages.py       an instance → the PyPI packages
                           rebase_on_genesis.sh    after a platform policy change: rebase every chain onto the new genesis
                           cut_instance.sh         cut instance N: the release commits, the tag and dev/N+1
    lib/                   what the tools import: the ledger, the baseline, the condition language, the kind definitions,
                           the writer, the dossier index and the store
    tests/                 *_cases.py plant.py measures.py  the planted defects and the measures

catalogs/                  the ten categories of rules, the templates of a change request, the two ledger templates, the
                           capability map, the platform lane map, the seven concerns of a platform, the coherence laws and the rules of the model
proofs/                    the uniqueness proof, checked by Lean, the two models a search covers, and how to check them
doc/                       writing a domain, the terms, the decisions, the dossier process, the examples, the runbook
                           and the roadmap
```

## 11. Rules this repo enforces

1. **The owner or designer decides.** The machine builds only from rules the owner approved, and from
   answers with a confirmed log entry.
2. **Every ledger asks exactly its template's questions, and every change request keeps to its template.**
3. **A generated artifact has one producer.** Nobody edits it. The regression refuses one that differs
   from its regeneration.
4. **Every generated field records where it came from.**
5. **A federation reads its members only from sealed snapshots.**
6. **Tools hold no content**, and read only the files they are handed.
7. **The checker and construction give the same report** for every genesis proposal.
8. **A later change request holds only its change** (D57).
9. **The tools use only the Python standard library.**

## 12. How to know it works

```sh
cd ~/protocol-governed-computing-ri2
bash pgc-ri2-conformance/conform.sh --clean
```

The clean regression builds every seed, generated artifact, case file and proposal again, and compares each with its committed
bytes. Along the way it holds every change request to its approval, runs every case on the rules and on the engine, builds each
release chain, and plants every defect: in the rules, the artifacts, the ledgers and the components. A tool that stops refusing what
it should fails the run.

## 13. Where to read more

The standard states every general rule, and the README lists what `doc/` holds.
