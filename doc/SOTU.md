# SOTU Handoff — RI-2

Newest entry first. Read it before you start work, and update it before you stop. Entries before
instance 2 live in the history of this repository, at the tag `instance-2`.

## SOTU Handoff — 2026-11-25 · M8 step 1: one command builds a platform

### What changed
- **`tools/build/build.py platform <folder> --workspace <dir>` builds a platform in five stages.**
  1. the seeds;
  2. the lanes;
  3. the genesis proposal;
  4. the platform modules, one for each `PBCS` the proposal lists;
  5. the genesis seal.

  It runs the existing tools and decides nothing of its own. `--into` sends snapshots, evidence and
  modules to another folder.
- **A refusal names its stage and its cause:** the designer's ledger, a generator, the baseline or
  construction. A crash is always a generator defect. On `signed_federated`, the build stops at
  stage 2, names the ledger, and lists the seven undecided answers.
- **Every generator prints one `wrote <path>` line per file.** `platform_lanes.py` now does too. The
  build will read these lines to list a domain's proposal, in place of a `--list` flag.
- **The standard revision is `v2`,** cut once `webmail` is finished. The proposal is now
  `doc/PROPOSED_STANDARD_REVISION.md`.

### Gate
`regression.sh --clean` twice: 310 of 310. The build reproduces genesis `aec3d6fc…` and both
platform module digests, and leaves every platform file unchanged.

### Next session should start with
M8 step 2: the domain path of `build.py` through the behavior seal. Both domains must seal policy and
behavior to their instance 2 identities.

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
- M8, one build command, is approved, and starts now;
- standard revision `v2` gathers changes in `PROPOSED_STANDARD_REVISION.md` until `webmail` is
  finished. The owner then cuts it, fully aligned with RI-2;
- `CLAUDE.md` still names the old genesis `db9588c8…` and three old paths. That file is the owner's.

### Next session should start with
M8, step 1 (`PLAN_M8_UNIFIED_BUILD.md`): build the platform path of `build.py`.
