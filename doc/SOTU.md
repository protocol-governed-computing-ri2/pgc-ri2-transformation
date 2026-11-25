# SOTU Handoff — RI-2

Newest entry first. Read it before you start work, and update it before you stop. Entries before
instance 2 live in the history of this repository, at the tag `instance-2`.

## SOTU Handoff — 2026-11-25 · Nothing carries a version

### What changed
- **No name carries `_V<n>` any more.** That covers every artifact identity and file, and every
  seed, proposal, run cases file, derivation record, case request and planted-defect file.
  `PPKV`, `PPEC` and `PPAD` are the bare kind code. No envelope carries `version`.
- **Each catalog is one file.** The platform and domain templates, the capability map, the lane map,
  both law catalogs and `doc/DOSSIER_PROCESS.md` dropped their suffixes. The unused older templates
  and the old capability map are gone. A template now changes in place, and every ledger migrates
  by question id.
- **Collatz answers the current domain template.** Its ledger took the template's new question
  lines. The Collatz designer answered the new C-4 and C-5 with `[]`. Its generated output is byte
  for byte unchanged, binding `5a7278ce…` before and after.
- **Construction admits an amendment.** A candidate that keeps a baseline identity with another
  canonical form replaces that artifact. Construction then judges the whole resulting package again,
  and refuses the proposal when any artifact no longer holds. The two version refusals retired.
- **Rows ID-5, KV-8, SU-11 and NP-9 carry the new gap `revised_in_v2`.** Each row's reason names its
  change in `PROPOSED_STANDARD_REVISION.md`. RI-2 runs ahead of the standard until `v2` is cut.
- **Three gaps the work exposed, now closed:**
  - the side-effect contract named `touched_store_is_declared` and nothing enforced it. A
    condition now does, and a baseline case plants an amendment that breaks it;
  - the model view dropped an optional input's `when_empty`, which K4 then misread;
  - the tools picked the stateful generators by the presence of question C-4. They now ask whether
    C-1 names a state (`ledger.keeps_state`).
- **Names that are now prefixes of other names** exposed three substring matches, in the build, a
  baseline test and the identity index check. Each now matches whole names.

### Gate
- `regression.sh --clean` twice: 272 of 274. The second run regenerated every file unchanged.
- scratch: 133 of 135. `--live`: 134 of 136.
- The two failures are the seed checks, which compare with the committed seeds. The seeds
  regenerate byte for byte, so both pass once the rename is committed.
- Genesis `3a195bae…`.
- Collatz: policy `db2f6c8f…`, behavior `0638b0e7…`, binding `5a7278ce…`.
- Webmail: policy `a0324038…`, behavior `206c0e4a…`, binding `b080e963…`.

### Next session should start with
Commit, rerun the gate for 274 of 274, then CR_1 with the owner's new ideas. The constitution
renames (`ROADMAP.md` §7) and P1 are unblocked.

## SOTU Handoff — 2026-11-25 · Closing the open items before CR_1

### What changed
- **The ledger laws are data.** `catalogs/DOMAIN_LEDGER_LAWS_V0.md` states K3, K5, the B-6 `says`
  rule and P-3 as conditions in the condition language. `ledger.py` applies them and holds no law in
  code. A breach appears under `laws`.
- **The coherence laws are data.** `catalogs/COHERENCE_LAWS_V0.md` lists the 13 laws and where each
  stops a defect: the ledger, construction or the runtime.
- **The regression reports the four measures** (`tools/tests/measures.py`):
  - law coverage: 12 of 13, with none yet for K6;
  - defect detection: 189 of 189;
  - mutation detection: 10 of 10;
  - escapes: none unplanned. K6 and G3 stop at the runtime, and G2 at construction, by design.

  Each removed runtime check in a run cases file names the law it enforces: G1 or G3.
- **Two new platform reads:** `PBRO_WRITERS_OF_V0` names each intent that changes an object type,
  and `PBRO_TRANSITIONS_OF_V0` names the intent behind each state change. The capability map
  derives both. The IN-6 planted defect now removes all three reads that answer what governs what.
- **A construction refusal names its ledger questions.** The build reads each refused candidate's
  provenance and prints the questions behind it. A new build defect plants G2 through a confirmed
  B-1 answer and checks that line.
- **The domain profile traces B-1,** the owner its envelope names.

### Gate
- `regression.sh --clean` twice: 274 of 274, the second with every regenerated file unchanged.
- scratch: 135 of 135.
- `--live`: 136 of 136, with no new snapshot.
- Genesis `17538d69…`.
- Collatz: policy `2ec892c7…`, behavior `d7b25e8c…`, binding `61d2220c…`.
- Webmail: policy `67f3d01c…`, behavior `6576460a…`, binding `3863b146…`.

### Next session should start with
CR_1, with the owner's new ideas. Still open: a K6 planted defect, run cases for 12 webmail
outcomes, and the generators' own refusals (`ROADMAP.md` §3 and §6).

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
