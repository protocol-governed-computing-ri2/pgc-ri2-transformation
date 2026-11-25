# SOTU Handoff — RI-2

Newest entry first. Read it before you start work, and update it before you stop. Entries before
instance 2 live in the history of this repository, at the tag `instance-2`.

## SOTU Handoff — 2026-11-25 · M8: one command builds a platform or a domain

### What changed
- **`tools/build/build.py` builds a system from its dossier to an executable snapshot.**
  - `build.py platform <folder>` runs five stages: the seeds, the lanes, the genesis proposal, the
    platform modules and the genesis seal.
  - `build.py domain <folder> --platform <folder>` builds the platform first. It then runs seven
    stages: declare, derive, seal the policy, seal the behavior, realize each component, bind, and
    run the cases with the derivation record.
  - It runs the existing tools and decides nothing of its own. Every file it reads follows from a
    system's name. A proposal lists exactly the files the generators say they wrote.
  - Collatz builds in about 3 seconds and webmail in about 13. Every instance 2 identity comes back.
- **A refusal names its stage and its cause:** the designer's ledger, a generator, the baseline, or
  construction or a check. `tools/tests/build_cases.py` plants one mistake per cause in a copy of
  Collatz or of the tools (`BUILD_DEFECTS_V0.json`).
- **The regression calls the build** for the platform and both domains. It keeps every check the
  build leaves out: the defect suites, the planted modules, the probes, the record shapes and the web
  pages. The runbook's section 0b shows the three commands.
- **Webmail now has a derivation record,** `DERIVATION_WEBMAIL_V0.json`, and is complete on all three
  measures. `derivation.py` regenerates the semantic model and takes the case requests
  (`--requests`).
- **`PLANTED_LOOP.json` is now `PLANTED_LOOP_DETECTED.json`.** The build finds a transform's planted
  module by the outcome it plants.
- **`PLAN_M8_UNIFIED_BUILD.md` retired.** `ROADMAP.md` §3 holds what M8 leaves open.

### Gate
- `regression.sh --clean` twice: 271 of 271.
- scratch: 132 of 132.
- `--live`: 133 of 133, with no new snapshot.
- Genesis `aec3d6fc…`, bindings `9f784ae9…`.

### Next session should start with
Finish `webmail`, so that RI-2 is ready for release and the owner can cut standard revision `v2`.
`ROADMAP.md` lists the work.

## SOTU Handoff — 2026-11-25 · Instance 2 cut, and the documents consolidated

### Where RI-2 stands
- **Instance 2 is cut** in all seven repositories: `main` holds it under the tag `instance-2`, and
  development continues on `dev/3`. `.github/INSTANCES.md` lists every identity a clean rebuild
  must give.
- **The platform `local_unsigned`.** Its 12 own lane artifacts are generated from its seeds. Every
  platform shares one registry of contracts, constitutions and defaults. The genesis is
  `aec3d6fc…`.
- **The domains `collatz_conjecture` and `webmail`.** Each is generated from its ledger. `CR_0` is
  closed for both, and for the platform.
- **At run time,** the runtime does five things:
  - it grants each run the changes its operation declares;
  - it checks every commit;
  - it refuses a store changed outside it;
  - it fills an empty optional entry with its declared value;
  - it shows each outcome's declared message.
- **Thirteen coherence laws** stop a defective design at the ledger or at construction. Each law has
  a planted defect (`../ARCHITECTURE.md` §5).
- **Every record fits the determination record's shape.** That covers construction, execution,
  component check and run case records.

### What changed in this session
- **`doc/` holds only what is current.**
  - Added `README.md`, an index of the documents.
  - Added `ROADMAP.md`, which gathers all open work. It takes the open items from the construction
    refactor's task list, the architecture review, the `CR_0` process check and the release package
    design.
  - Retired nine documents, whose finished plans, reviews and task lists live on in git history:
    the plans for M6, M7, the request log and the platform generation, the architecture review,
    the slice 1 review, the ledger dry run, the `CR_0` process check and the refactor's task list.
- **`WEBMAIL_PROBLEM_STATEMENT.md` moved** to `pgc-ri2-domains/webmail/dossier/`, beside the
  decision log that cites it.
- **`ARCHITECTURE.md` of this repository** now summarizes the whole transformation, with every
  generator, the model view and the laws.

### Gate
Instance 2: `--clean` 308 of 308, scratch 148 of 148, `--live` 149 of 149. This session changed only
documents.

### Open
`ROADMAP.md` holds every open item. The most pressing:
- M8, one build command, is approved;
- standard revision `v2` gathers changes in `PROPOSED_STANDARD_REVISION.md` until `webmail` is
  finished. The owner then cuts it, fully aligned with RI-2;
- `CLAUDE.md` still names the old genesis `db9588c8…` and three old paths. That file is the owner's.

### Next session should start with
M8: one command builds a platform or a domain.
