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

It also holds what every platform and domain shares: the two ledger templates and the capability
map. And it holds the documents about building RI-2.

**What this repo is not.** It holds no platform and no domain. It runs before a snapshot exists, and
no snapshot ever admits a ledger. It is not part of the running system: no runtime calls a tool, and
no tool runs a request.

## 2. Where it sits

```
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

Notice the loop. A domain's generators read what the platform offers from the platform's sealed
snapshot, through the inspector, and never from the platform's files. **A domain is always designed
against a baseline that already exists.**

## 3. The central idea: the designer decides, the machine checks

Every platform and every domain answers one ledger, through one process
(`doc/DOSSIER_PROCESS_V0.md`):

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
designer's own words, with the digest of the answer. The machine refuses an answer that has no log
entry.

**One grammar serves both templates.** A platform ledger and a domain ledger ask different questions,
and one tool reads both.

## 4. Everything that decides is data

No tool holds a rule about a particular platform or domain.

- **The templates hold the questions.** `catalogs/PLATFORM_LEDGER_TEMPLATE_V1.md` and
  `catalogs/DOMAIN_LEDGER_TEMPLATE_V0.md` list every question, its shape and the kinds it feeds.
  A question keeps its id for life.
- **The capability map holds the implications.** `catalogs/CAPABILITY_MAP_V0.md` works out each
  platform's read operations and capabilities from its answers. Nobody chooses them.
- **The constitutions hold the rules.** A rule that spans artifacts is a condition in the condition
  language (`doc/CONDITION_LANGUAGE.md`). The checker evaluates it, and its code holds no rule.

**Every generated artifact records where it came from:** the generator, the ledger identity and the
questions it read. `generator/derivation.py` regenerates every element and compares it byte for byte
with the registry, then writes a derivation record. A generated artifact that differs from its
regeneration is stale, and the tool refuses it.

## 5. What it owns, and what it never does

**It owns:**

- **the ledger tools:** checking a ledger, reporting what comes next, digesting an answer, writing a
  platform's seeds, and comparing a proposal with the capability map;
- **the generators:** domain policy, domain behavior, run cases and proposals;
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

## 6. Try it: ask a ledger where it stands

From a domain folder, check the Collatz ledger:

```sh
cd ~/protocol-governed-computing-ri2/pgc-ri2-domains/collatz_conjecture
T=../../pgc-ri2-transformation
python3 -I $T/tools/ledger/ledger.py check $T/catalogs/DOMAIN_LEDGER_TEMPLATE_V0.md \
  dossier/CR_0_FULL_DOMAIN_LEDGER_COLLATZ_CONJECTURE.md dossier/DOMAIN_DECISIONS_COLLATZ_CONJECTURE.md
```

```
template: 0 findings
shape: 0 findings
requires: 0 findings
…
ledger: 21 of 21 questions answered
open: 0, parked: 1, unplaced: 0, log entries: 137, unconfirmed answers: 0
```

Now ask the same of a platform still being designed:

```sh
cd ../../pgc-ri2-platforms/signed_federated
python3 -I $T/tools/ledger/ledger.py next $T/catalogs/PLATFORM_LEDGER_TEMPLATE_V1.md \
  dossier/CR_1_FULL_PLATFORM_LEDGER_SIGNED_FEDERATED.md dossier/PLATFORM_DECISIONS_SIGNED_FEDERATED.md
```

```
next: A-16 · Which conformance claims does the profile make?
stage: A. Platform policy — the profile
findings: 1 (run check to read them)
```

### What just happened

The tool read nothing but the three files it was handed. It needed no memory of an earlier session:
**the dossier is the only state**, so any worker can pick up where another stopped. The second ledger
is incomplete, and the tool names the next question instead of guessing an answer.

## 7. Two readers, one report

The reference checker, `checker/check_lanes.py`, reads the same constitutions as the Rust
construction. For every genesis proposal and every planted defect, the two must give the same
report. `checker/parity.py` runs both and compares them. The checker stays small on purpose: it is
the second reader that keeps construction honest.

## 8. Layout

```
tools/
    ledger/          ledger.py            check · next · digest, for both templates
                     platform_seeds.py    a platform ledger → one seed per lane
                     implied_set.py       a proposal compared with the capability map
    generator/       generate_policy.py   a domain ledger → the domain policy lane
                     generate_behavior.py a domain ledger → the domain behavior lane
                     generate_cases.py    a domain ledger → its run cases
                     derivation.py        regenerate, compare, write the derivation record
                     draft_proposal.py    a registry → a proposal construction reads
                     baseline.py          the sealed baseline, read through the inspector
    checker/         check_lanes.py       the reference checker
                     condition_language.py  the condition language, for the Python readers
                     check_rows.py census.py  a constitution's rows, and the standard's coverage
                     record_shapes.py     each record against the shape the platform defines
                     parity.py            the checker and construction, report for report
    tests/           *_cases.py plant.py  the planted defects that prove each tool refuses

catalogs/            the platform and domain ledger templates, and the capability map
doc/                 the architecture discussion, the dossier process, the condition language,
                     the session handoff and the design papers
```

## 9. Rules this repo enforces

1. **The designer decides.** The machine writes only what the designer confirmed, and refuses an
   answer without a log entry.
2. **Every ledger asks exactly its template's questions.** A template changes only by a new version.
3. **A generated artifact has one producer.** Nobody edits it. Derivation refuses one that differs
   from its regeneration.
4. **Every generated field records where it came from.**
5. **A domain reads its platform only from a sealed snapshot.**
6. **Tools hold no content**, and read only the files they are handed.
7. **The checker and construction give the same report** for every genesis proposal.
8. **The tools use only the Python standard library.**

## 10. How to know it works

```sh
cd ~/protocol-governed-computing-ri2
bash .github/process/regression.sh --clean
```

The clean regression deletes every seed, generated artifact, run case file and proposal, regenerates
them from the ledgers, and compares each with its old bytes. Along the way it runs every planted
defect: the ledger defects, the case defects, the derivation defects, parity and the baseline
cases. A tool that stops refusing what it should fails the run.

## 11. Where the architecture is explained

- `doc/RI-2_ARCHITECTURE_DISCUSSION.md`: the design of RI-2, and every decision with its reason.
- `doc/DOSSIER_PROCESS_V0.md`: the process every designer and worker follows.
- `doc/CONDITION_LANGUAGE.md`: the language every cross-artifact rule is written in.
- `doc/CONSTITUTION_ROWS.md`: how a constitution decides each requirement of the standard once.
