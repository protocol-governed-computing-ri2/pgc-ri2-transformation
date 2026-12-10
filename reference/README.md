# RI-2's reference documents

These documents hold RI-2's design and its formats. They state what holds now. Each step that
changes the design updates the documents it touches, in the same commit, and records the decision
in `DESIGN.md`. Every release carries them as they stand. Start with `.github/ARCHITECTURE.md` for
how the repositories compose, and with this repository's `../ARCHITECTURE.md` for how a designer's
answers become checked artifacts.

| Document | Read it to learn |
|---|---|
| `00_concepts_pgc_atoms.md` | Where the atom model came from: the owner's proposal and three views of it |
| `01_architecture_pgc_federated_systems.md` | The architecture top down: atom, subdomain, domain and federation, their boundaries, and the store |
| `02_design_domain_atom.md` | The Domain Atom: one workflow and the artifacts it owns |
| `03_spec_subdomain_and_state_atom.md` | The subdomain and the State Atom: who owns which records, and the laws M1 to M6 |
| `04_design_domain_artifact_EV.md` | The event contract, its envelope and its delivery guarantees |
| `05_design_domain_artifact_TI_TE.md` | How a run starts (TI_) and what it returns (TE_) |
| `DESIGN.md` | The whole design: its principles, the determination contract, the lanes, the constitution row, the repositories, domain design, releases, what RI-2 can prove, and every decision with its reason, including those taken in from PGSpec-RI1 |
| `DOSSIER_PROCESS.md` | The process every designer and worker follows to answer a ledger, and to write a change request |
| `CR_FORMAT.md` | How a CR is written: numbered lines, with its package as YAML blocks under them, and the rules that find and order a domain's workflows |
| `CONDITION_LANGUAGE.md` | The language every cross-artifact rule is written in |
| `RELEASE_PACKAGE.md` | What a release package holds, how its root names each member, and what the verifier checks |

`../catalogs/CR_SCHEMA.md` gives each CR block kind's fields and values. `template_to_schema.py`
draws it from RI-2, and nobody edits it.

`../doc/` is the workspace: the state of the current work (`SOTU.md`), the open work and ideas
(`ROADMAP.md`, whose §5 holds the atom slices), the active slice plan (`PLAN_SLICE_<n>.md`, deleted
when the slice closes), and the changes RI-2 asks of the standard (`PROPOSED_STANDARD_REVISION.md`).
`.github/process/RUNBOOK.md` gives every command, and `.github/INSTANCES.md` records what each
instance holds.
