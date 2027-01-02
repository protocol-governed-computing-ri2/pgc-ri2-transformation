# pgc-ri2-transformation

**RI-2 — the human side's tools.**

Turns what people decide into lane artifacts. The tools build a domain from the rules in its change requests, and a
platform or a federation from its ledger. They write each lane, check it, and draft the proposals construction reads.
[ARCHITECTURE.md](ARCHITECTURE.md) describes what this repository owns.

> The tools hold no content. Each platform and each domain keeps its own dossier, registry and
> cases, and hands the tools its files as arguments.

```
a domain:                  change requests → rules/ builds the lanes, components and cases
a platform, a federation:  ledger → ledger/ checks it → lanes/ writes the lanes
both:                      → proposal/ writes the proposal → construction
```

**To write a domain, read [doc/WRITING_A_DOMAIN.md](doc/WRITING_A_DOMAIN.md) first.**

## Contents

A tool's folder names its stage. Its file name says what kind of tool it is: `<from>_to_<to>.py`
transforms, `check_<what>.py` checks, and `draw_<what>.py` draws a view (D56).

| Path | Holds |
|---|---|
| `tools/build.py` | The one-command build of a platform or a federation |
| `tools/rules/` | The generator: it builds a domain from the rules in its change requests, plays their cases, signs who approves the rules and each approval, checks the result on the engine, and says which duties a running domain still owes |
| `tools/ledger/` | The check of a platform's or a federation's ledger, the diff that makes the next full ledger, the platform seeds, and the capability comparison |
| `tools/lanes/` | The platform's and the federation's lane generators, the reference checker, the checks of rows, the census and the model's rules, and the reading views |
| `tools/proposal/` | The proposal draft tool |
| `tools/evidence/` | The checks of execution chains, envelopes, record shapes and parity, and the federation's cases |
| `tools/lib/` | The libraries that other tools import |
| `tools/release/` | The release package, the signed tag command, and the build of the PyPI packages |
| `tools/tests/` | The planted-defect tests for every tool |
| `catalogs/` | The ten categories of rules, the parent and child templates of a change request, the platform and federation ledger templates, the capability and lane maps, the laws, the seven concerns of a platform, and the rules of the model |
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
| `WRITING_A_DOMAIN.md` | How a domain is written, from the first question to a running release |
| `DOSSIER_PROCESS.md` | How a designer and a worker answer the ledger of a platform or a federation |
| `RUNBOOK.md`, `RELEASES.md` | Every command, and how releases are numbered |
| `WORKED_CASES.md`, `HEALTH_CARE_EXAMPLE.md` | Small cases, and one large example |
| `PROJECT_ROLES.md` | Who plans, designs, delivers and runs a system |
| `ROADMAP.md` | What RI-2 has done, and the open work |

## Use

Every tool runs with `python3 -I` and needs only the standard library.

```sh
W=~/protocol-governed-computing-ri2
T=$W/pgc-ri2-transformation/tools
CR=$W/pgc-ri2-conformance/web_wallet/dossier/change_requests/cr_0
python3 -I $T/rules/generate.py say $CR
python3 -I $T/rules/generate.py build $CR --ri2 $W --into <new folder>
python3 -I $T/rules/checks/seal_and_run.py $W <new folder> <folder that build wrote>
```

The runbook, `pgc-ri2-transformation/doc/RUNBOOK.md`, gives every command in full, in the order a platform or
domain runs them.

## What it produces

All of it lands in the platform or domain folder that called the tool, never here:

- a platform's seeds, in `dossier/seeds/`;
- a domain's policy, behavior and binding lanes, in `registry/`;
- a domain's components, in `implementation/`, and its run cases, in `verification/`;
- each proposal, in `construction_proposals/`.

Each generated file names its generator, and the rules or the ledger it came from. Nobody edits one: change
the rules or the ledger, and generate again.

## The repositories

| Repository | Role |
|---|---|
| `pgc-ri2-transformation` | rules and ledgers → artifacts |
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
