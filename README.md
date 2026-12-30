# pgc-ri2-transformation

**RI-2 — the human side's tools.**

Turns a designer's confirmed answers into lane artifacts. The tools check a ledger, generate a
domain's lanes and run cases, write a platform's seeds, prove every generated artifact matches its
regeneration, and draft the proposals construction reads. [ARCHITECTURE.md](ARCHITECTURE.md)
describes what this repository owns.

> The tools hold no content. Each platform and each domain keeps its own dossier, registry and
> cases, and hands the tools its files as arguments.

```
CR → change_request/ projects the ledger
   → ledger/ checks it → lanes/ writes the lanes → evidence/ proves them
   → proposal/ writes the proposal → construction
```

## Contents

A tool's folder names its stage. Its file name says what kind of tool it is: `<from>_to_<to>.py`
transforms, `check_<what>.py` checks, and `draw_<what>.py` draws a view (D56).

| Path | Holds |
|---|---|
| `tools/build.py` | The one-command build of a platform, or of a domain on its platform |
| `tools/rules/` | The generator: it builds a domain from the rules in its change requests, plays their cases, records the owner's approval, checks the result on the engine, and says which duties a running domain still owes |
| `tools/change_request/` | The CR tools: read a change's contracts, check them, project them into the domain's ledger, and draw their diagrams |
| `tools/ledger/` | The ledger check, the diff that makes the next full ledger, the platform seeds, and the capability comparison |
| `tools/lanes/` | The lane generators, the reference checker, the checks of models, rows, the census and the model's rules, and the reading views |
| `tools/proposal/` | The proposal draft tool |
| `tools/evidence/` | The derivation record, the checks of execution chains, record shapes and parity, and the federation's cases |
| `tools/lib/` | The libraries that other tools import |
| `tools/release/` | The release package, the public copy that withholds decision logs, the signed tag command, and the build of the PyPI packages |
| `tools/tests/` | The planted-defect tests for every tool |
| `catalogs/` | The CR guidelines and templates, the short form of a translation, the three ledger templates, the capability and lane maps, the laws, and the rules of the model |
| `proofs/` | The uniqueness proof, its premises, and two searched models. Its [README](proofs/README.md) says how to check them again |
| `install/` | The package `pgc-ri2`, which installs every part of RI-2 and holds the command `pgc-ri2` |
| `doc/` | The documents about RI-2, listed below |

## Documents

Read the standard first: its `0b` tells the whole story through one small shop, and it states every general rule. The
documents in `doc/` hold only what is RI-2's own.

| Document | Read it for |
|---|---|
| `TERMS.md` | RI-2's own names, every kind code and each retired name |
| `DECISIONS.md` | Every decision and its reason |
| `DOSSIER_PROCESS.md` | How a designer and a worker answer a ledger |
| `CHANGE_REQUESTS.md` | What a change request holds, and how it becomes a ledger |
| `RUNBOOK.md`, `RELEASES.md` | Every command, and how releases are numbered |
| `WORKED_CASES.md`, `HEALTH_CARE_EXAMPLE.md` | Small cases, and one large example |
| `PROJECT_ROLES.md` | Who plans, designs, delivers and runs a system |
| `ROADMAP.md` | What RI-2 has done, and the open work |

## Use

Every tool runs with `python3 -I` and needs only the standard library. Run it from a platform or
domain folder, so its relative paths name that folder's files:

```sh
T=~/protocol-governed-computing-ri2/pgc-ri2-transformation
python3 -I $T/tools/ledger/check_ledger.py check <template> <ledger> <decisions>
python3 -I $T/tools/ledger/check_ledger.py next <template> <ledger> <decisions>
python3 -I $T/tools/ledger/check_ledger.py digest <ledger> <question> [<item>]
python3 -I $T/tools/ledger/ledger_to_seeds.py <template> <ledger> <decisions> dossier/seeds
python3 -I $T/tools/lanes/check_lanes.py construction_proposals/<genesis>.yaml
```

The runbook, `pgc-ri2-transformation/doc/RUNBOOK.md`, gives every command in full, in the order a platform or
domain runs them.

## What it produces

All of it lands in the platform or domain folder that called the tool, never here:

- a platform's seeds, in `dossier/seeds/`;
- a domain's policy, behavior and binding lanes, in `registry/`;
- a domain's run cases and derivation record, in `verification/`;
- each proposal, in `construction_proposals/`.

Each generated file names its generator and its ledger. Nobody edits one: change the ledger, and
generate again.

## The repositories

| Repository | Role |
|---|---|
| `pgc-ri2-transformation` | ledgers and lanes → artifacts |
| `pgc-ri2-platforms` | every platform |
| `pgc-ri2-conformance` | the regression, every domain and the federation |
| `pgc-ri2-construction` | proposal → sealed snapshot |
| `pgc-ri2-snapshot` | the snapshot format, the inspector and the condition language |
| `pgc-ri2-execution` | sealed snapshot → governed runs |
| `.github` | the architecture of the whole, and the record of each instance |

## Acknowledgement

RI-2 is designed and developed with the help of Claude Code, Anthropic's coding assistant.

## Licence

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
