# Architecture — `pgc-ri2-transformation`

This document describes what this repository is, what it owns, and what it never does. Read it
before any code. It assumes no prior familiarity with Protocol-Governed Computing.

For how the RI-2 repositories compose, see `.github/ARCHITECTURE.md`.

---

## 1. What this repo is

This is **how a definition becomes artifacts.** A designer says what a platform or a domain must do,
in a ledger. This repository's tools check the answers, generate the lane artifacts from them, prove
the generated artifacts match their source, and draft the proposal construction reads.

> A system starts as answers a designer confirms, and ends as artifacts a person accepts. This
> repository is the checked path between the two, and it refuses a step it cannot trace.

It also holds what every platform and domain shares: the ledger templates, the capability map and
the platform lane map. And it holds the documents about building RI-2.

**What this repo is not.** It holds no platform and no domain. It runs before a snapshot exists, and
no snapshot ever admits a ledger. It is not part of the running system: no runtime calls a tool, and
no tool runs a request.

## 2. Where it sits

```text
                     ┌─────────────────────────────────────────────┐
   a designer's      │  transformation        ← YOU ARE HERE       │      lane artifacts
   answers   ───────▶│                                             │───▶  and proposals in
   in a ledger       │  ledger/     check the answers, write seeds │      a platform or
                     │  generator/  write lanes, cases, proposals  │      domain folder
                     │  checker/    the reference checker          │            │
                     └──────────────────────┬──────────────────────┘            │
                                            │ reads the platform only           ▼
                                            │ from a sealed snapshot      construction
                                            │                                   │
                                   pgc-ri2-snapshot inspector ◀── sealed ◀──────┘
```

A domain's generators read what the platform offers from the platform's sealed snapshot, through
the inspector, and never from the platform's files. **A domain is always designed against a
baseline that already exists.**

## 3. The designer decides, the machine checks

Every platform and every domain answers one ledger, through one process
(`doc/DOSSIER_PROCESS.md`):

| Role | Does |
|---|---|
| **Designer** | Makes every decision: the purpose, the choices, the cases and the rules |
| **Worker** | Asks, records and translates. Decides nothing |
| **Machine** | Checks the ledger, reports what comes next, and generates. Never edits an answer |

A ledger starts as a copy of its template. Each question has a heading, one line of facts, its
fields or options, and one answer:

````text
### A-7 · trust_root · What does a checker trust when it verifies the platform's evidence?
`one` · seeds `PPNP` · traces `6a` §7, EV-10
options: one operator key · quorum of keys
```yaml
one operator key
```
````

The facts line says how the answer is shaped, which artifact kinds it feeds, and where in the
standard the question comes from. A decision log beside the ledger records each answer in the
designer's own words, with its `origin` and the digest of the answer. The machine refuses an answer
that has no confirmed log entry.

**One grammar serves every template.** A platform ledger and a domain ledger ask different
questions, and one tool reads both.

## 4. From answers to artifacts

**A platform** goes through two machines:

1. `ledger/ledger_to_seeds.py` turns the platform ledger into one seed per lane: every answer as data.
2. `lanes/seeds_to_platform_lanes.py` applies the rules of `catalogs/PLATFORM_LANE_MAP.md` to the
   seeds, and writes the platform's 12 own lane artifacts. It refuses, naming each answer the
   designer has not decided yet.

The contracts, constitutions and defaults that every platform shares live in one shared registry,
`pgc-ri2-platforms/registry/`. A platform's answer to A-2 selects the kinds it admits.

**A domain** goes through five generators, each reading only the ledger and the sealed platform:

| Generator | Writes |
|---|---|
| `ledger_to_models.py` | The semantic model: one object type per C-1 state, one link type per C-4 link |
| `ledger_to_policy.py` | The domain profile and the domain constitution, whose conditions state each O-2 rule |
| `ledger_to_behavior.py` | Intents, workflows, contracts, the ingress and egress, the actors and, from passing check records, the runtime bindings |
| `ledger_to_modules.py` | One Rust store module per operation, for a domain that keeps records |
| `ledger_to_run_cases.py` | The run cases and planted defects, after checking each O-5 case against the rules |

`proposal/registry_to_proposal.py` then lists the artifacts a proposal hands to construction.

**One command runs the whole chain.** `build/build.py` builds a platform, or a domain on its
platform, from the dossier to an executable snapshot. It runs the generators, drafts and seals each
proposal, builds and checks each component, binds it, runs the run cases and writes the derivation
record. It decides nothing of its own. Each generator prints one `wrote <path>` line per file, and a
proposal lists exactly those files. A refusal stops the build and names its stage and its cause: the
designer's ledger, a generator, the baseline, or construction or a check.
`evidence/registry_to_derivation.py` regenerates every element, compares it byte for byte with the registry,
and writes the derivation record with its three measures of completeness.

**A file's extension says who writes it (D31).** A person writes `.md`: prose, and one fenced YAML
machine block. A tool writes `.yaml`: the machine block alone, under one comment line that names the
tool. The snapshot holds each block as canonical JSON.

## 5. The model view and the coherence laws

**One neutral view of a domain's model serves both ends.** `lib/model_view.py` builds the object
types, link types and intents from the ledger's answers. `lanes/check_models.py` builds the same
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
| K1 | An operation takes only fields of what it changes, or the records it names | `PPKC_INTENT` |
| K2 | Each state change is a declared transition, and each link change says whether it adds or ends the link | `PPKC_INTENT` |
| K3 | Every outcome has a result class, and the runtime stops on an outcome its step does not route | The ledger laws; the runtime (EX-5) |
| K4 | An optional input states its value when empty, and the runtime fills it | `PPKC_INTENT`; the runtime |
| K5 | Every change has a capability bound behind it, and a run makes only the changes its operation declares | The ledger laws; the runtime grant |
| K6 | An operation's changes commit as one whole | The runtime's record store (SM-7a) |
| G1 | Each operation names who may call it, and each object type names its owner field | `PPKC_OBJECT_TYPE`; the ledger checker |
| G2 | The domain owner holds a domain role, never a platform role | `PPKC_DOMAIN_PROFILE` |
| G3 | An operation on a record checks that the caller owns that record | The ingress's `on_record`; the runtime |
| N1 | A name mirrors the reference it rests on: an operation's workflow, ingress and egress carry its intent's name, a capability its contract's, a binding its capability's, and a check contract its workflow's | The workflow, transport, capability and binding kind contracts |

A law that judges answers outside the model view, such as result classes, bindings and messages,
lives in `catalogs/DOMAIN_LEDGER_LAWS.md`, again as a condition. The ledger checker applies these
too, and reports a breach under `laws`.

Each law has a planted defect that a real ledger carries in one small edit. A law that cannot fail
does not count. `catalogs/COHERENCE_LAWS.md` lists the laws as data, with the stage where each
stops a defect: the ledger, construction or the runtime. The regression reports four measures from
it (`tests/measures.py`):

- law coverage: the laws with a planted defect;
- defect detection: the planted defects the suites refuse;
- mutation detection: the runtime checks removed from a run that some run case notices;
- escapes: the defects that pass the ledger, by design or not.

When construction refuses a generated candidate, the build names the ledger questions behind it,
from the candidate's provenance.

## 6. Everything that decides is data

No tool holds a rule about a particular platform or domain.

- **The templates hold the questions.** `catalogs/PLATFORM_LEDGER_TEMPLATE.md` and
  `catalogs/DOMAIN_LEDGER_TEMPLATE.md` list every question, its shape and the kinds it feeds. A
  question keeps its id for life. Each template is one file with no version, and every ledger
  answers the current one.
- **The capability map holds the implications.** `catalogs/CAPABILITY_MAP.md` works out each
  platform's read operations and capabilities from its answers. Nobody chooses them.
- **The lane map holds the platform's transformation rules.** `catalogs/PLATFORM_LANE_MAP.md`
  says how each field of each platform artifact comes from the seeds.
- **The constitutions and kind contracts hold the rules.** A rule that spans artifacts is a
  condition in the condition language (`doc/CONDITION_LANGUAGE.md`). The checker evaluates it, and
  its code holds no rule.

**Every generated artifact records where it came from:** the generator, the ledger identity and the
answers it read, each by question and digest.

## 7. What it owns, and what it never does

**It owns:**

- **the CR tools:** numbering a domain's CR, checking it, projecting it into the domain's ledger,
  decision log and case requests, and drawing its diagrams;
- **the ledger tools:** checking a ledger, reporting what comes next, digesting an answer, building
  the model view, writing a platform's seeds, and comparing a proposal with the capability map;
- **the generators:** the platform lanes, and the domain's model, policy, behavior, store modules,
  run cases and proposals;
- **derivation:** the proof that every generated element matches its regeneration;
- **the reference checker:** the small Python reader of genesis proposals that construction must
  match, report for report;
- **the shared catalogs and the design documents.**

**It never:**

- **holds content.** Each tool takes its registry, ledger, proposal and case files as arguments.
  Each platform and domain keeps its own cases and planted defects.
- **reads a platform's files from a domain tool.** The domain generators read the platform only from
  a sealed snapshot, through the inspector, and record each read with the digest of its answer.
- **lets a worker decide.** A worker drafts and records. The designer confirms, and the machine
  checks.
- **puts a ledger in a snapshot.** A ledger defines what a system requires. It is not part of the
  system.
- **depends on anything beyond the Python standard library.**

## 8. Try it: ask a ledger where it stands

From a domain folder, check the address_book ledger under its laws:

```sh
cd ~/protocol-governed-computing-ri2/pgc-ri2-domains/address_book
T=../../pgc-ri2-transformation
K=../../pgc-ri2-platforms/registry/platform-policy/KIND_CONTRACT
python3 -I $T/tools/ledger/check_ledger.py check $T/catalogs/DOMAIN_LEDGER_TEMPLATE.md \
  dossier/CR_0_FULL_DOMAIN_LEDGER_ADDRESS_BOOK.md dossier/DOMAIN_DECISIONS_ADDRESS_BOOK.md \
  --laws $K/PPKC_OBJECT_TYPE.md $K/PPKC_LINK_TYPE.md $K/PPKC_INTENT.md
```

```text
template: 0 findings
shape: 0 findings
…
model: 0 findings
decisions: 0 findings
ledger: 23 of 23 questions answered
```

Now ask the same of a platform still being designed:

```sh
cd ../../pgc-ri2-platforms/platforms/signed_federated
T=../../../pgc-ri2-transformation
python3 -I $T/tools/ledger/check_ledger.py next $T/catalogs/PLATFORM_LEDGER_TEMPLATE.md \
  dossier/CR_0_FULL_PLATFORM_LEDGER_SIGNED_FEDERATED.md dossier/PLATFORM_DECISIONS_SIGNED_FEDERATED.md
```

The tool reads nothing but the files it is handed. **The dossier is the only state**, so any worker
can pick up where another stopped. For an incomplete ledger, the tool names the next question
instead of guessing an answer.

## 9. Two readers, one report

The reference checker, `lanes/check_lanes.py`, reads the same constitutions as the Rust
construction. For every genesis proposal and every planted defect, the two must give the same
report. `evidence/check_parity.py` runs both and compares them. The checker stays small on purpose: it is
the second reader that keeps construction honest.

## 10. Layout

```text
tools/
    ledger/          check_ledger.py            check · next · digest · view · apply · rebase, for every template
                     model_view.py        a domain ledger → its neutral model view
                     ledger_to_seeds.py    a platform ledger → one seed per lane
                     check_capabilities.py       a proposal compared with the capability map
    generator/       seeds_to_platform_lanes.py    a platform's seeds → its own lane artifacts
                     ledger_to_models.py   a domain ledger → its object and link types
                     ledger_to_policy.py   a domain ledger → the domain policy lane
                     ledger_to_behavior.py a domain ledger → the domain behavior lane
                     ledger_to_modules.py  a domain ledger → its store modules
                     ledger_to_run_cases.py    a domain ledger → its run cases
                     registry_to_derivation.py        regenerate, compare, write the derivation record
                     registry_to_proposal.py    a registry → a proposal construction reads
                     baseline.py          the sealed baseline, read through the inspector
    checker/         check_lanes.py       the reference checker
                     check_models.py      a domain's model against its kind contracts
                     condition_language.py  the condition language, for the Python readers
                     check_rows.py check_census.py  a constitution's rows, and the standard's coverage
                     check_records.py     each record against the shape the platform defines
                     check_parity.py            the checker and construction, report for report
    tests/           *_cases.py plant.py plant_module.py  the planted defects that prove each tool refuses,
                     build_cases.py included: one planted mistake per cause of a build refusal
                     measures.py          the four measures, from the laws and the suites' outputs
                     construction_cases.py  what holds by construction's own code: twice, moved, shuffled
    build/           build.py             one command: every stage in order, each refusal with its cause

catalogs/            the ledger templates, the capability map, the platform lane map, the
                     ledger laws and the coherence laws
doc/                 the architecture, the process, the reference documents, the roadmap and the
                     session handoff (doc/README.md lists them)
```

## 11. Rules this repo enforces

1. **The designer decides.** The machine writes only what the designer confirmed, and refuses an
   answer without a confirmed log entry.
2. **Every ledger asks exactly its template's questions.** When a template changes, the machine
   migrates every ledger by question id.
3. **A generated artifact has one producer.** Nobody edits it. Derivation refuses one that differs
   from its regeneration.
4. **Every generated field records where it came from.**
5. **A domain reads its platform only from a sealed snapshot.**
6. **Tools hold no content**, and read only the files they are handed.
7. **The checker and construction give the same report** for every genesis proposal.
8. **The tools use only the Python standard library.**

## 12. How to know it works

```sh
cd ~/protocol-governed-computing-ri2
bash .github/process/regression.sh --clean
```

The clean regression deletes every seed, generated artifact, run case file and proposal,
regenerates them from the ledgers, and compares each with its old bytes. Along the way it runs every
planted defect: ledger, model, case, behavior, policy, derivation, parity, baseline and planted
modules. A tool that stops refusing what it should fails the run.

## 13. Where to read more

`doc/README.md` lists every document in `doc/` and says when to read it.
