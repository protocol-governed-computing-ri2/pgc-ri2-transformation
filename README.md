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
| `tools/change_request/` | The CR tools: number a CR's lines, check it, project it into the domain's ledger, and draw its diagrams |
| `tools/ledger/` | The ledger check, the diff that makes the next full ledger, the platform seeds, and the capability comparison |
| `tools/lanes/` | The lane generators, the reference checker, and the model, row and census checks and reading views |
| `tools/proposal/` | The proposal draft tool |
| `tools/evidence/` | The derivation record, and the execution chain, record shape and parity checks |
| `tools/lib/` | The ledger library, the condition language, the model view and the baseline reader, which other tools import |
| `tools/release/` | The release package, the public copy that withholds decision logs, and the signed tag command |
| `tools/tests/` | The planted-defect tests for every tool |
| `catalogs/` | The CR template, the platform and domain ledger templates, and the capability map |
| `design/` | The design documents: the dossier process, the CR format, the condition language and the release package. `design/README.md` lists them |
| `doc/` | The workspace: the session handoff, the roadmap and the changes RI-2 asks of the standard |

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
- a domain's policy and behavior lanes, in `registry/`;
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
| `.github` | the runbook and the regression |

## Acknowledgement

RI-2 is designed and developed with the help of Claude Code, Anthropic's coding assistant.
