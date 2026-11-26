# pgc-ri2-transformation

**RI-2 — the human side's tools.**

Turns a designer's confirmed answers into lane artifacts. The tools check a ledger, generate a
domain's lanes and run cases, write a platform's seeds, prove every generated artifact matches its
regeneration, and draft the proposals construction reads. [ARCHITECTURE.md](ARCHITECTURE.md)
describes what this repository owns.

> The tools hold no content. Each platform and each domain keeps its own dossier, registry and
> cases, and hands the tools its files as arguments.

```
ledger → ledger/ checks it → generator/ writes the lanes → derivation proves them
       → draft_proposal writes the proposal → construction
```

## Contents

| Path | Holds |
|---|---|
| `tools/ledger/` | Ledger checks, platform seeds, and the capability comparison |
| `tools/generator/` | The domain generators, derivation, the proposal draft tool and the baseline reader |
| `tools/checker/` | The reference checker, the condition language, and the row, census, record shape and parity checks |
| `tools/build/` | The one-command build of a platform, or of a domain on its platform |
| `tools/release/` | The release package builder, and the public copy that withholds decision logs |
| `tools/tests/` | The planted-defect tests for every tool |
| `catalogs/` | The platform and domain ledger templates, and the capability map |
| `doc/` | The design, the dossier process, the release package, the reference documents, the roadmap and the session handoff. `doc/README.md` lists them |

## Use

Every tool runs with `python3 -I` and needs only the standard library. Run it from a platform or
domain folder, so its relative paths name that folder's files:

```sh
T=~/protocol-governed-computing-ri2/pgc-ri2-transformation
python3 -I $T/tools/ledger/ledger.py check <template> <ledger> <decisions>
python3 -I $T/tools/ledger/ledger.py next <template> <ledger> <decisions>
python3 -I $T/tools/ledger/ledger.py digest <ledger> <question> [<item>]
python3 -I $T/tools/ledger/platform_seeds.py <template> <ledger> <decisions> dossier/seeds
python3 -I $T/tools/checker/check_lanes.py construction_proposals/<genesis>.yaml
```

The runbook, `.github/process/RUNBOOK.md`, gives every command in full, in the order a platform or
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
| `pgc-ri2-domains` | every domain |
| `pgc-ri2-construction` | proposal → sealed snapshot |
| `pgc-ri2-snapshot` | the snapshot format, the inspector and the condition language |
| `pgc-ri2-execution` | sealed snapshot → governed runs |
| `.github` | the runbook and the regression |

## Acknowledgement

RI-2 is designed and developed with the help of Claude Code, Anthropic's coding assistant.
