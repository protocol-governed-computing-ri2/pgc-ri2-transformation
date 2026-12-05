# The documents about building RI-2

Start with `.github/ARCHITECTURE.md` for how the repositories compose, and with this repository's
`../ARCHITECTURE.md` for how a designer's answers become checked artifacts. The documents below go
deeper.

## The design

| Document | Read it to learn |
|---|---|
| `DESIGN.md` | The whole design of RI-2: its principles, the determination contract, the lanes, the repositories, domain design, releases, what RI-2 can prove, and every decision with its reason |
| `DOSSIER_PROCESS.md` | The process every designer and worker follows to answer a ledger, and to write a change request |
| `DOMAIN_MODELING_RULES.md` | How a domain's workflows are found and ordered, and which one is genesis |
| `RELEASE_PACKAGE.md` | What a release package holds, how its root names each member, and what the verifier checks |

## Reference

| Document | Read it to learn |
|---|---|
| `CONDITION_LANGUAGE.md` | The language every cross-artifact rule is written in |
| `CR_FORMAT.md` | How a CR is written: numbered lines, with its package as YAML blocks under them |
| `CR_RECORD.md`, `CR_TRAIL.jsonl` | PGSpec-RI1's closed record: the decisions `D-n` behind the CR format and the modeling rules, which other documents cite as "PGSpec-RI1 D-n" |
| `CR_SCHEMA.md` | Each CR block kind's fields and values, drawn from RI-2 by `template_to_schema.py`. Nobody edits it |
| `CONSTITUTION_ROWS.md` | How a constitution decides each requirement of the standard exactly once |
| `PROPOSED_STANDARD_REVISION.md` | Every change RI-2 asks of the standard, gathered for revision `v2` |

## The current state and the work ahead

| Document | Read it to learn |
|---|---|
| `SOTU.md` | Where RI-2 stands now, and what the next session starts with |
| `ROADMAP.md` | The open work, the open decisions, and the ideas RI-2 may take up |

## Elsewhere

- `.github/INSTANCES.md` records what each instance holds, with every identity a rebuild must give.
- `.github/process/RUNBOOK.md` gives every command to set up, build, check, run and release RI-2.
- Earlier plans, reviews and handoff entries live in the history of this repository.
