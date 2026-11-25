# SOTU Handoff — RI-2

Newest entry first. Read it before you start work, and update it before you stop.

## SOTU Handoff — 2026-11-25 · CR_0 closes, and instance 2 freezes the genesis

### What changed
- **`CR_0` is closed** for `local_unsigned`, `collatz_conjecture` and `webmail`. All six closing steps
  are done:
  1. the owner confirmations;
  2. R10;
  3. R9;
  4. R11;
  5. the laws K1, K3, K4, K5 and G2;
  6. the frozen genesis.
- **`.github/INSTANCES.md` gains instance 2.** It names all seven snapshot identities, the 16 module
  digests, the standard revision and the regression results. A clean rebuild must give every
  identity, the bindings included.
- **Freezing works with dev mode.** A platform fix still changes `CR_0` in place and reseals the
  genesis. The next instance then records the new identity.

### Gate
- `--clean`: 308 of 308.
- scratch: 148 of 148.
- `--live`: 149 of 149, sealing every proposal to an identity already present.
- Genesis `aec3d6fc…`.

### Next session should start with
The owner cuts instance 2 (runbook §9) and updates `CLAUDE.md`. M8 follows: the single build
command, and standard revision `v2` once the owner declares it.

## SOTU Handoff — 2026-11-25 · Closing CR_0: the ledger laws K1, K3, K4, K5 and G2

### What changed
- **K1, in `PPKC_INTENT_V0`:** an intent that changes something takes only fields of what it
  changes, or the records it names. For a link, the records are its two ends.
- **K3, a ledger law:** every outcome O-1 declares has a result class in B-6. Reachability by a
  case waits, because 12 webmail outcomes have no case and the standard leaves it open.
- **K4, in `PPKC_INTENT_V0`:** an optional input states `when_empty`. The templates' O-1 names it,
  the generator writes it into the intent, and the runtime fills an empty entry with it. Collatz
  already answered `when_empty: "1000"`, so its ledger is unchanged. Its component still treats an
  empty budget as 1000. That code no longer runs.
- **K5, a ledger law:** once M-1 is answered, every operation that changes state and every C-3
  effect has a capability bound in M-1. The runtime grant of M7 already enforces the other half.
- **G2, in `PPKC_DOMAIN_PROFILE_V0`:** no role that accepts a domain profile proposes a platform
  artifact. Construction enforces it. The ledger cannot see the platform's roles.
- **Each law proves it can fail.**
  - Four new webmail ledger defects stop at the ledger, 15 in all.
  - `ledger_cases.py` takes an optional `says`, so each defect must give its own law's message.
  - A new Collatz suite, `POLICY_DEFECTS_V0.json`, shows construction refusing a profile that a
    platform role accepts.
  - A regression check shows that an empty budget and a budget of 1000 capture the same inputs.

### Gate
`regression.sh --clean` twice: 308 of 308. Genesis `aec3d6fc…`, bindings `9f784ae9…`.

### Next session should start with
Closing CR_0, step 6: freeze the genesis, and name it in `CLAUDE.md`. That file is the owner's.

## SOTU Handoff — 2026-11-25 · Closing CR_0: execution rows name their proof (R11)

### What changed
- **Four rows now name the runtime's code and a regression probe as their proof.**
  - EX-5 and EX-18: an outcome its step does not route stops the run. The proof is the plan check
    tests and a probe that runs Collatz out of fuel.
  - EX-14: where the snapshot gives no answer, the run refuses or stops. Two probes prove it: a
    module the store lacks, and an entry the operation does not declare.
  - EN-9: a closure failure and a rule refusal look different. Four probes prove it: two runs
    record `refused_closure_failure`, and two record `refused_by_rule`.
- **The regression keeps the probes** in a new section, "closure failures and rule refusals". Each
  probe record fits the shape.
- **`by_construction` now covers the runtime's own code** for an execution row
  (`doc/CONSTITUTION_ROWS.md`, `check_rows.py`). The counts are 146 `pending`, 92
  `by_construction`, and 24 proofs still to write.

### Gate
`regression.sh --clean` twice: 306 of 306. Genesis `44268ffb…`, bindings `c13b532d…`.

### Next session should start with
Closing CR_0, step 5: the ledger laws K1, K3, K4, K5 and G2 stop their mistakes at the ledger.
Then freeze the genesis.

## SOTU Handoff — 2026-11-25 · Closing CR_0: check records fit the record shape (R9)

### What changed
- **The component check and run case records now fit the determination record's shape.**
  - Their consequence is `admitted` or `refused_by_rule`, never `passed` or `failed`.
  - Each run case is the rule `case_<n>`.
  - A component check writes each run's detail to its own captured-input file in the evidence
    folder, named by its digest (`3e` §5.3). Its record lists those digests. The inspector skips
    these files, because they hold no determinative part.
  - A `run_cases` record lists the digest of each execution record's determinative part.
- **`record_shapes.py` now checks the check records and the `run_cases` record itself.** Two
  regression checks cover the Collatz and the webmail records.
- `generate_behavior`, `derivation` and `derivation_cases` read the new form. The shape was already
  right, so the genesis keeps its identity. The bindings change, because each names its check record.

### Gate
`regression.sh --clean` twice: 298 of 298. Genesis `ea8ad6ed…`, bindings `a03a024d…`.

### Next session should start with
Closing CR_0, step 4: R11, rows EX-5 and EX-14 of `PPCN_EXECUTION_V0` name the runtime's plan check
as their proof, and EN-9 names the closure-failure probes. Then the ledger laws K1, K3, K4, K5 and
G2, and freezing the genesis.

## SOTU Handoff — 2026-11-25 · Closing CR_0: confirmations, and each outcome's message (R10)

### What changed
- **The webmail designer confirmed the answers logged under the M7 plan:** `list groups`,
  `review activity`, and cases 20 and 21. Twelve log entries record it.
- **Each outcome can declare the sentence a person sees (R10, P-3).**
  - Domain template V1, B-6, gains `says`: for an outcome that no rule and no authorization
    refuses, the sentence a person sees. Webmail answers it for five operations. Five log entries
    quote the designer's approval.
  - `PPKC_TRANSPORT_EGRESS_V0` admits `says` on each result class. `generate_behavior` writes it
    into each egress. The genesis reseals.
  - The runtime reads the outcome's `says` from the egress when the run ends in that outcome. The
    page now shows "Another contact already uses this email address." again.
  - `run-cases` checks each case's `shows.message` against what the run says. `generate_cases`
    refuses a case whose message differs from its outcome's `says`.
- **A new ledger law gives every P-3 message a source:** a B-5 or O-2 `refuses_with`, or a B-6
  `says`. Every B-6 `says` must name one of its operation's result classes. A webmail ledger defect
  proves the law stops a message with no source.

### Gate
`regression.sh --clean` twice: 297 of 297. Genesis `ea8ad6ed…`, bindings `95f19277…`.

### Next session should start with
Closing CR_0, step 3: R9, the record shape of the component check and run case records. Then R11,
the ledger laws K1, K3, K4, K5 and G2, and freezing the genesis.

## SOTU Handoff — 2026-11-25 · Proposed standard revision v2: no artifact versions

### What changed
- **`doc/PROPOSED_REVISION_V2_RELEASE_VERSIONING.md` proposes standard revision `v2`.** Under it,
  the snapshot carries the version, not the artifact. It is written in the form of the standard's
  `revisions.md`, with five changes:
  1. An artifact keeps its identity when its meaning changes (`1a`, ID-5, SU-11).
  2. The envelope carries no `version` (`2c` §6).
  3. A change of meaning is read from canonical forms (KV-8).
  4. A reference from outside a snapshot names the snapshot (ID-16 added, NP-9 revised).
  5. Each snapshot names the snapshot it replaces (SU-13 added).
- RI-2 changes nothing until the owner declares `v2` in the standards repository.

### Gate
No code changed. The last gate stands: 296 of 296, genesis `d98da997…`.

### Next session should start with
The owner reviews and declares `v2`, or revises it. Meanwhile, close CR_0. Dropping versions
follows in M8, beside the single build command.

## SOTU Handoff — 2026-11-25 · Platforms under platforms/, and generated files in .yaml

### What changed
- **Each platform's folder now sits under `pgc-ri2-platforms/platforms/`,** beside the shared
  `pgc-ri2-platforms/registry/`. "Profile" stays the name of the `PPNP` kind, so the folder is named
  for what it holds, a whole platform.
- **A file's extension says who writes it (D31).**
  - A person writes `.md`: prose that no reader keeps, and one YAML machine block.
  - A tool writes `.yaml`: the machine block alone, under one comment line that names the tool and
    its source. Nobody edits it.
  - The platform lanes and every domain registry are now `.yaml`. The shared registry and the two
    capability side effects stay `.md`.
- **Every reader takes both.** That covers construction (`check.rs`), the Python checker
  (`check_lanes.blocks_in`), the draft tool, parity, derivation and the test tools. The defect files
  name generated artifacts by their `.yaml` names.
- **The snapshot keeps canonical JSON.** It is the one byte form a digest can name. Construction
  turns either input form into it, so neither the move nor the new extension changed the genesis
  identity, `d98da997…`.
- The runbook, the regression and both repositories' architecture documents follow the new paths.

### Gate
- `regression.sh --clean` passed 296 of 296.
- Genesis `d98da997…`, unchanged. Collatz's bindings snapshot is `fd952fe4…`.

### Open
- `CLAUDE.md` names the old genesis and the old platform paths. Its row-check loop must read
  `../../registry/platform-policy/PLATFORM_CONSTITUTION/*.md` from `platforms/local_unsigned`.
- **Closing CR_0** follows `doc/CR0_PROCESS_CHECK.md` §3.

### Next session should start with
Close CR_0, starting with the owner confirmations and R10.

## SOTU Handoff — 2026-11-25 · The platform lanes from the seeds

### What changed
- **The process check, `doc/CR0_PROCESS_CHECK.md`, looks back over CR_0.** It covers what held up,
  what cost the most, and how much of the snapshot people still write. The plan for what it found is
  `doc/PLAN_PLATFORM_GENERATION.md`.
- **One shared platform registry, `pgc-ri2-platforms/registry/`.** It holds the 77 artifacts every
  platform shares: kind contracts, projection contracts, constitutions, read operations,
  authorities, kind vocabulary, record field classification and admissibility table.
  - The move kept the genesis at `49795f8d…`, which proves that no tool records a folder.
  - `draft_proposal.py --shared ../registry` reads it as a second root.
  - `parity.py` and `baseline_cases.py` take `registry:../registry`.
- **A generator writes each platform's own lane artifacts (TR-11).**
  - `tools/generator/platform_lanes.py` applies `catalogs/PLATFORM_LANE_MAP_V0.md` to the seeds and
    writes the 12 artifacts named after the platform.
  - The first 12 it wrote matched the hand-written machine blocks exactly.
  - Only `local_unsigned`'s two capability side effects stay authored.
  - `regression.sh --clean` deletes and regenerates the 12.
- **`signed_federated` runs the same generator.** It refuses with the seven answers its designer has
  not decided: A-16, B-9, B-12, C3-2, C7-3, C11-1 and C12-1. The run also exposed one gap in the map,
  C6-2 "not allowed", and the map now leaves that field out.
- **The evidence artifact takes the current answer directly.** `PBEV_LOCAL_UNSIGNED_V0` declares the
  hash chain. Its V1 and the evidence change proposal retire. Baseline cases now flip the protection
  the other way.
- **A check holds the genesis to A-2.** `implied_set.py` requires the kind vocabulary to name exactly
  the codes A-2 admits, and the proposal to list exactly their kind contracts.
- **The 12 constitution reasons that described slice 1** now say what construction has to check.

### Gate: PASSING
- `regression.sh --clean` passed 296 of 296 on its second run.
- Genesis `d98da997…`. Collatz's bindings snapshot is `fd952fe4…`.

### Open
- **The kind vocabulary is shared, yet A-2 can differ by platform.** A platform that admits fewer
  kinds will need its own vocabulary, generated from A-2.
- `CLAUDE.md` still names genesis `db9588c8…`. Its row-check loop must now read
  `../registry/platform-policy/PLATFORM_CONSTITUTION/*.md`.
- **Closing CR_0** still needs the steps of `CR0_PROCESS_CHECK.md` §3. The first is the owner's
  confirmation of webmail's two read operations and cases 20 and 21.

### Next session should start with
Close CR_0, starting with the owner confirmations and R10.

## SOTU Handoff — 2026-11-25 · Change requests fold into CR_0

### What changed
- **In development, a fix or an enhancement changes `CR_0` in place.** Change requests start once a
  platform or domain is released.
- **Each dossier now holds one full ledger, `CR_0_FULL_…`.**
  - Both platforms' CR_1 (template V1) and CR_2 (the request log) fold into their CR_0, which
    answers template V2.
  - Webmail's CR_1 (list groups and review activity) folds into its CR_0. X-2 again parks mail for
    CR_1 and CR_2.
  - The diff files and the later full ledgers are deleted.
  - The decision logs keep every entry as written.
- **The seeds record the new ledger digests.** Nothing else changes, and the genesis stays
  `49795f8d…`.
- The regression and the runbook read `CR_0_FULL_…` and platform template V2.

### Gate: PASSING after commit
- `regression.sh --clean` passed 283 of 285. Only the two seed checks fail, and they compare
  against git, so they pass once the new seeds are committed.

### Next session should start with
Close CR_0: the egress messages (R10), the check record shape (R9), the execution rows (R11), the
remaining ledger laws (K1, K3 to K5, G2), then freeze the genesis and update `CLAUDE.md`.

## SOTU Handoff — 2026-11-25 · M7: runtime enforcement and the address book page

### What changed
- **A run makes only the changes its operation declares (K2, K5).** The runtime works out a grant
  from the intent's `affects`, and the store door refuses any other create, update or remove. An
  operation that declares no change only reads.
- **The intent contract gains `link: adds | ends`** for a link target, since a link has no state.
  The ledger's model view and both generators read it from O-1 through one function,
  `model_view.link_change`. The genesis reseals.
- **The store keeps its declared rules at commit.** Before each commit, the runtime checks required
  fields, `unique_within` and link ends over the whole store. A breach stops the run, and its
  message names no value.
- **A guard beside the store names its last commit.** `records.guard` holds the store's digest
  before and after each commit. A store changed by hand stops the next run before any step. KISS:
  no platform CR_3 and no new evidence field.
- **Five planted defects prove the rules.** They cover an undeclared field, an undeclared change, a
  read that writes, a skipped uniqueness check, and a removal that keeps its links. Each fails its
  case with the runtime's own message (`fails_with`). `tools/tests/plant_module.py` makes each one
  by one exact edit, and `run-cases` takes any number of them.
- **Webmail CR_1 adds `list groups` and `review activity`.** It answers P-3, B-5, B-6, O-1, O-5
  (cases 20 and 21), M-1 and T-1, and moves the mail work parked in X-2 to CR_2 and CR_3. The decision
  log has 157 entries. `review activity` reads the caller's own request log entries, newest first,
  through the door's new `log` command. A query now joins a link from either end.
- **Generated modules read true and false,** which the log's decisions hold.
- **The web edge serves a page per person,** `/home?caller=<name>`. The edge builds the page from
  the snapshot alone:
  - it runs each view (an operation that finds the account, takes no input and only reads) and
    shows the view as a table;
  - every other operation is a form that carries the caller's name.
- **`run-cases` checks a list field by field** with `gives_each`, for a list whose times differ from
  run to run.

### Gate
- `regression.sh --clean` passed 285 of 285 on its second run.
- Genesis `49795f8d…`. Collatz's bindings snapshot is `ed43c257…`.
- The runtime has 28 tests. Webmail's 21 cases pass, and the runtime catches all 5 planted defects.

### M7 is complete
No undeclared or unauthorized change reaches a domain's records. That holds through a module, a
planted defect, the page and a hand edit of the store.

### Open
- **A domain outcome's message is not declared.** The egress maps outcomes to result classes only,
  so the page shows "Refused email address already used". The object type's `refuses_with` holds
  the message.
- **Each page view runs three reads,** so the activity view lists the page's own views.
- **Removing an account's entries** waits on account closing (webmail X-1).
- `CLAUDE.md` still names genesis `db9588c8…`.

### Next session should start with
Plan M8: one command builds a domain into its sealed, running snapshot.

## SOTU Handoff — 2026-11-25 · Platform CR_2: the request log

### What changed
- **The owner placed C-5's operation record in the domain, not in platform evidence.** The account
  owner reviews it, and the service removes it when the account closes, which evidence never allows.
  The plan is `doc/PLAN_C5_REQUEST_LOG.md`.
- **Platform ledger template V2 adds C13 · request log.** C13-1 asks whether the platform keeps a
  request log for a domain that asks for one. C13-2 asks how an entry commits.
- **Both platforms answer it in CR_2:** yes, with the run's changes, in one transaction. Their seeds
  regenerate.
- **`PBST_LOCAL_UNSIGNED_V0` gains the store `request_log`,** an append-only log that commits with
  `domain_records`. The state-and-storage contract lets a store name the store it commits with.
- **The domain profile contract gains `request_log`.** The policy generator writes it from C-5, so
  webmail's profile asks for the log. Collatz asks no C-5, and its profile is unchanged.
- **The runtime settles each run's store, then appends the entry.**
  - A run that ends in a declared outcome keeps its changes.
  - Any other run discards them.
  - An entry joins the same commit, which meets `atomic_with: [sign in]`.
  - A request refused before the domain runs leaves no entry.
  - The store names a run's net changes by type and identifier.
  - 23 runtime tests pass.
- **`run-cases` checks the log in every webmail case:**
  - one entry for each run that reached the domain;
  - the case's entry names its operation, its outcome and exactly the records it changed;
  - the log holds no content.

### Gate: PASSING after commit
- `regression.sh --clean` passed 247 of 249 on its second run. Only the two seed checks fail, and
  they compare against git, so they pass once the new seeds are committed.
- Genesis `eb7f02c5…`. Collatz's bindings snapshot is `f02216a3…`.

### Open
- **Reading the log** is the account owner's review, a read operation, and arrives with M7's page.
- **Removing an account's entries** waits on account closing (webmail X-1).
- `CLAUDE.md` still names genesis `db9588c8…`.

### Next session should start with
Plan M7: the web page for contacts, with the account owner's review of the request log.

## SOTU Handoff — 2026-11-24 · M6 step 6: the operation record holds no content; M6 closes

### What changed
- **The runtime names each captured input by digest.** The caller and each request entry appear in
  `captured_inputs` as the digest of the input's name and its value (`captured_input`). The record
  never writes the value, so a checker that knows a value can match two requests (C-5, EV-18).
- **The evidence constitution declares `captured_inputs` as digests,** not identities. EV-18 names
  each captured input by its record, and records are named by digest. The genesis reseals as
  `652422c1…`.
- **`run-cases` checks every record a webmail case writes,** earlier requests included. Each record
  must name every entry sent by its digest, and must hold no value the requests sent and no caller's
  name. A runtime planted to write raw values fails 17 of the 19 cases.
- **The record store's error for a duplicate identity field no longer quotes the value.**

### Gate: PASSING
- `regression.sh --clean` passed 249 of 249 on its second run.
- Genesis `652422c1…`. Collatz's bindings snapshot is `869b1616…`.

### M6 is complete
`webmail` keeps contacts and groups in a platform-governed record store, through generated store
side effects and the platform's door. Its 19 cases run with state, every transition runs, a planted
defect fails its case, and its records hold no content.

### Open
- **C-5 asks for two things the record cannot hold yet.** They are the identifiers of the objects a
  request affects, and `atomic_with: [sign in]`, under which the record entry commits with the change.
  The evidence constitution writes no field it does not declare, so both need a platform change.
- `CLAUDE.md` still names genesis `db9588c8…`.
- M7: the web page for contacts.

### Next session should start with
Decide the C-5 platform change, then plan M7.

## SOTU Handoff — 2026-11-24 · M6 step 5e: webmail's cases run with state

### What changed
- **The owner confirmed the restated cases,** in `webmail/verification/CASE_REQUESTS_WEBMAIL_V0.md`:
  - each case names a person as its caller: ann, bob, or carol, who never signs in;
  - earlier requests reach its starting state, and `as` names what one creates;
  - each case lists every record its request changes.
- **O-5 gains four cases:**
  - case 16 runs remove contact from group;
  - cases 17 to 19 show rules WE-2, WE-5 and WE-3 refusing.
- **The ledger reader opens a quote only where a value starts.** Before, `Carol's identifier`
  swallowed the rest of its request. Five cases read differently now, with unchanged text, and
  are re-logged. No other ledger changed. The log holds 145 entries.
- **`generate_cases.py --requests` handles a domain that remembers state.** It works out where each
  request stops, in the runtime's order, and refuses unless:
  - every earlier request passes;
  - each rule, the account check and the record check refuse one case, and their removal
    changes one;
  - every lifecycle transition runs.
- **`run-cases` runs the earlier requests,** resolves `@name`, and checks the store changes exactly as
  each case says.
- **A planted add contact module writes an undeclared `phone` field.** The store refuses it, and
  case 3 fails as it must.

### Gate: PASSING
- `regression.sh --clean` passed 249 of 249 on its second run. All 19 webmail cases pass.
- Genesis `53b7bd69…` is unchanged.

### Open
- **Step 6:** the operation record keeps a digest in place of each content input (C-5).
- `CLAUDE.md` still names genesis `db9588c8…`.

### Next session should start with
M6 step 6.

## SOTU Handoff — 2026-11-24 · M6 step 5a to 5d: webmail runs end to end

### What changed
- **The owner chose: the caller is the person.**
  - The caller's name is the sign-in name, such as `ann`. B-5 admits any named caller.
  - Sign in takes no entry, and creates the account for the caller's name.
  - Every other operation refuses "Not authorized." when the caller has no account (case 15).
  - The ledger logs 14 entries for it.
- **Every webmail ingress names the account,** with `if_none: refuse`, or `admit` for sign in. The
  ingress contract gains `if_none`, so the genesis reseals as `53b7bd69…`.
- **The host links `pgc.store_records` into a domain side effect.** It runs the platform's store
  module under the same fuel.
- **The runtime keeps one scope over the store per run.** It:
  - writes each record's owner and the account's sign-in name;
  - hides other accounts' records;
  - refuses any type or field the domain never declares;
  - commits when the run ends in a declared outcome.
  Four new tests prove it, for 22 runtime tests in all.
- **`generate_modules.py` writes one Rust crate per operation** from O-1, C-1 and C-4. Nobody edits
  them.
- **`check-component` checks a store side effect** against input sets. Each set names a caller, a
  starting store, the request, the outcome and the exact store afterwards. The developer writes the
  sets, as `implementation/<operation>/INPUT_SETS.json`. All ten side effects pass.
- **The owner answered M-1:** all ten bind to `domain_records`. `WEBMAIL_BINDING_V0` seals.
- **A smoke run proves the door:**
  - ann signs in and adds Carol;
  - bob is refused before he signs in;
  - after bob signs in, he cannot view Carol.
- **Sign in gives no `id`.** The account's identifier stays with the platform.

### Gate: PASSING
- `regression.sh --clean` passed 243 of 243 on its second run.
- Genesis `53b7bd69…`. Collatz's bindings snapshot is `630fe0b5…`.

### Open
- **Step 5e: run cases with state.** The worker restates the 15 O-5 cases as request sequences, and
  the owner confirms each. `run-cases` runs the setup requests, the case's request and a state check.
  Every transition runs at least once. A planted store step that writes an undeclared field must
  fail its case.
- **Step 6:** the operation record keeps a digest in place of each content input.
- `CLAUDE.md` still names genesis `db9588c8…`.

### Next session should start with
M6 step 5e, as above.

## SOTU Handoff — 2026-11-24 · M6 step 4b: webmail's behavior lane is sealed

### What changed
- **The owner dropped three unreachable outcomes:** `details missing`, `email address not valid`
  and `group name missing`. A failed O-2 rule ends in `refused`, and the person still sees the
  rule's own message. The ledger logs 8 entries for it and checks clean under its laws.
- **The generator writes a lane for many operations** (`generate_behavior.py`, `lane`). For each of
  the 10 operations it writes an ingress, an egress, a workflow and one side effect. That makes 64
  artifacts with the actor, the intents and three check contracts.
  - Each side effect carries the operation's whole `affects`. It touches `domain_records` and
    imports `store_records`, the platform's door.
  - The ingress names the account by the one field unique within the service, `sign_in_name`.
    Each `on_record` input names the C-1 state of the same name.
  - No step names the caller. The runtime finds the caller's account through the ingress.
  - Collatz still takes its own path, and its artifacts regenerate byte for byte.
- **The ingress contract admits an empty `normalization`,** because list contacts takes no entries.
- **The genesis reseals as `bc2a39d0…`.** Collatz and `webmail` redraft on it, and
  `WEBMAIL_BEHAVIOR_V0` seals with no bindings.

### Gate: PASSING
- `regression.sh --clean` passed 200 of 200 on its second run. All 100 regenerated files reproduce
  byte for byte.
- Genesis `bc2a39d0…`. The bindings snapshot is `91310141…`.

### Open
- **Step 5:**
  - generate one module per operation, reaching records through `pgc.store_records`;
  - the host links that import to the platform door, and the runtime keeps one store per run and
    commits it when the run ends in a declared outcome;
  - the component checks and bindings;
  - the 15 O-5 cases restated as request sequences, which the owner confirms.
- **Step 6:** the operation record keeps a digest in place of each content input.
- `CLAUDE.md` still names genesis `db9588c8…`.

### Next session should start with
M6 step 5, as above.

## SOTU Handoff — 2026-11-24 · M6 step 4a: the store door is sealed

### What changed
- **The owner kept Architecture §15.** Each domain declares its own store side effects. The plan's
  decision 4 now says so, and `webmail` will generate one small module for each kind of change.
- **The platform declares a door to a domain's records, `PBCS_STORE_RECORDS_V0`.** It serves the
  import `store_records`, binds the store module `8210c24f…`, and touches the new store
  `domain_records` (class `mutable_record`) in `PBST_LOCAL_UNSIGNED_V0`.
- **`catalogs/CAPABILITY_MAP_V1.md` implies that door from C3-1 · mutable record,** as C6-1 implies
  the effect module. Every other store class still implies no platform capability. The platform
  ledger already answered C3-1, so no change request was needed.
- **The ingress contract admits `account` and `on_record`,** the fields record authorization reads.
- **The genesis reseals as `5c4d097b…`** (96 leaves). Collatz and `webmail`'s policy redraft on it.

### Gate: PASSING
- `regression.sh --clean` passed 141 of 141 on its second run, and all 44 regenerated files
  reproduce byte for byte. The capability map check agrees with the genesis.
- Genesis `5c4d097b…`. The bindings snapshot is `5efc9cdc…`.

### Open
- **Step 4b:** the host links `pgc.store_records` into a domain side effect and runs the door
  beneath it. The runtime keeps one store per run and commits it when the run ends in a declared
  outcome. The generator writes `webmail`'s store modules and its whole behavior lane.
- `CLAUDE.md` still names genesis `db9588c8…`.

### Next session should start with
M6 step 4b, as above.

## SOTU Handoff — 2026-11-24 · M6 step 3: record authorization

### What changed
- **The runtime checks records before any step** (G3). When an ingress's authorization names
  `on_record`, the runtime:
  - finds the caller's account by the identity the caller gives, through the ingress's `account`
    (an object type and the field that holds the identity), never by an identifier in the request;
  - refuses with the ingress's message unless that account owns every record the request names.
- **An unknown record, and a caller with no account, get the same refusal** as another account's
  record.
- **The runtime refuses a plan whose authorization names an object type the snapshot lacks,** or one
  with no `object_owner`, when it opens the snapshot.
- **The record store gains `get` and `find`.** `find` refuses a field value that more than one record
  holds, since an identity field must be unique.
- **Five unit tests prove it,** on a test snapshot and a real store. A mutation that drops the owner
  comparison makes one of them fail.
- **The owner chose option 1: the platform serves the store** (plan §5, decision 4).

### Gate: PASSING
- `regression.sh` passed 78 of 78 in scratch mode, with 18 runtime tests.
- Genesis `8e2c7730…` and bindings `6bb3d5ca…` are unchanged.

### Open
- **Step 4 starts with one genesis reseal,** which carries:
  - the ingress contract's `account` and `on_record`, so construction admits them;
  - platform `CR_2`: the capability map lets `mutable_record` imply the platform's store capability,
    with its state-and-storage store and its capability artifact.
- `CLAUDE.md` still names genesis `db9588c8…`.

### Next session should start with
M6 step 4: the reseal above, then the `webmail` behavior lane for many operations.

## SOTU Handoff — 2026-11-24 · M6 step 2: the record store

### What changed
- **The runtime keeps a record store per domain** (`pgc-ri2-execution/crates/runtime/src/records.rs`).
  One canonical JSON file holds every record by type and identifier. It answers `create`, `read`,
  `update`, `remove` and `list`, and stages every write in memory.
- **A commit is whole or absent.** The store writes a new file beside itself and renames it over
  the old one. A run that never commits leaves the file as it was.
- **The store assigns identifiers from a counter it keeps,** per type, and never reuses one. The same
  commands give the same identifiers and bytes, so a replay assigns what the first run assigned. A
  link is named by its ends, and is created once.
- **The host links one primitive, `pgc.record`, into the platform's store module alone**
  (`Host::run_store`). A module run any other way cannot reach a store.
- **`local_unsigned/implementation/store_records` is that module.** It hands each command to the
  store, and replies with the store's reply.
- **Seven unit tests and seven end-to-end checks prove it.** `check-store` runs the real module through
  the host against a real store. The regression builds the module and runs the checks.

### Gate: PASSING
- `regression.sh` passed 78 of 78 in scratch mode.
- Genesis `8e2c7730…` and bindings `6bb3d5ca…` are unchanged. Nothing new is sealed.

### Open
- **Declaring the store capability needs the owner's choice.** The platform ledger template says a
  store class implies no platform capability, because each domain declares the capabilities that
  write its own stores. The plan has the platform serve the store. Either the capability map lets
  `mutable_record` imply the platform's store capability, as a platform change request, or each domain
  declares a store capability bound to the platform's module.
- `CLAUDE.md` still names genesis `db9588c8…`.

### Next session should start with
M6 step 3: record authorization and the account lookup, so that a request for another account's
record is refused before any step.

## SOTU Handoff — 2026-11-24 · M6 step 1: the genesis admits object types and link types

### What changed
- **`tools/ledger/change_request.py apply` applies change requests.** A diff names its predecessor's
  exact bytes and its baseline, and lists each changed question whole. The tool refuses a wrong
  predecessor, a gap, a foreign template, a misquoted question and a dropped answer. It reports the
  reach, and writes the full ledger with the diffs it merges.
- **Platform `CR_1` admits `DPOT` and `DPLT`.** `catalogs/PLATFORM_LEDGER_TEMPLATE_V1.md` offers them
  in A-2. The owner confirmed `local_unsigned`'s new answer (`CR_1_DIFF_ADMIT_OBJECT_AND_LINK_TYPES`).
  `signed_federated` moved to V1 with no answer changed. Both seeds regenerate.
- **The genesis reseals as `8e2c7730…`** (95 leaves), and seals:
  - the vocabulary, with `object_type` and `link_type`;
  - `PPAU_DOMAINS` governing both kinds;
  - `PPKC_OBJECT_TYPE_V0` and `PPKC_LINK_TYPE_V0`;
  - `PPKC_INTENT_V0` with `affects` and both sides of K2, folded from the staged V1;
  - `PPKC_KIND_CONTRACT_V0` allowing `conditions`, folded from the staged V1.
- **Both readers apply a kind contract's conditions** to the artifacts of its kind (Python
  `condition_language.py`, Rust `conditions.rs`). Construction refuses a law breach by itself.
- **Construction found three defects in the new kinds, now fixed:**
  - `PPAU_DOMAINS` did not govern the new kinds;
  - the object type's `identity` field hid its envelope identity, so it is now `identified_by`;
  - `store_owner` referred from a definitional kind to a normative one, so it is gone. The
    envelope's `governed_by` names the owning domain, and K2 matches on it.
- **`webmail`'s policy seals** with its three object types and its link type. The regression seals it
  in every mode, and regenerates it in `--clean`.
- **A one-word domain name gives a two-letter rule prefix:** `WE-1` for `webmail`.
- **Builds no longer depend on the machine.** The `rust-src` component, installed on Nov 23, made
  rustc write local library paths into the Collatz transform. The regression and runbook now map them
  back to `/rustc/<commit>`, which restores the module digest `40c35645…`.

### Gate: PASSING after the seeds are committed
- `regression.sh --clean` passed 136 of 138, and all 44 regenerated files reproduce byte for byte.
  The two failures compare the regenerated seeds with git's copy, and pass once the new seeds are
  committed.
- Genesis `8e2c7730…`. The bindings snapshot is `6bb3d5ca…`.

### Open
- `CLAUDE.md` still names genesis `db9588c8…` and the `CR_0` platform ledger.
- Collatz stays on domain template V0 until it takes its own change request.
- A refusal of `declaration_value_misfits_contract` cites the rows that name it, including `DP-4`,
  which reads oddly for an object type.

### Next session should start with
M6 step 2: the record store and its platform capability, with unit tests that a commit is whole or
absent and that a replay assigns the same identifier.

## SOTU Handoff — 2026-11-24 · M5: law breaches stop at the ledger

### What changed
- **`tools/ledger/model_view.py` defines the neutral model view.** It maps each identity to its
  kind and declaration, in the artifacts' shape without provenance. `from_ledger` works it out from
  C-1, C-4 and O-1. `from_blocks` reads it from machine blocks.
- **`ledger.py check --laws <kind contract>...` applies the same laws to the ledger** that judge the
  artifacts: each contract's fields, then its conditions. Each finding names the question to fix,
  such as `C-1, O-1  DPOT_GROUP_V0: K2: …`. The laws are stated once, in the kind contracts.
- **`ledger.py` drops the relation checks that the laws now state:** owner fields, lifecycle states,
  link ends and the states in `affects`. It keeps the plain references: `written_by`, transitions'
  operations, `on_record` and `atomic_with`.
- **Derivation compares the two views.** `ledger.py view` prints the ledger's view, and
  `check_models.py --view` prints the artifacts' view. For `webmail` they are equal byte for byte.
- **`webmail/verification/defects/LEDGER_DEFECTS_V0.json` holds 10 one-edit mutations** of the real
  ledger, covering S1, S2, S3, S4, G1 and K2. `ledger_cases.py --laws` finds all 10 at the ledger.

### Gate: PASSING
- `regression.sh` passed 74 of 74 in scratch mode.
- Genesis `db9588c8…` is unchanged. The bindings snapshot is `d9c352e3…`.

### Open
- **The original 11 Collatz mistakes still need K3, K4, K5 and G2.** Four of them (R3, R4, R5 and R8)
  still stop nowhere. Those laws judge workflows, endings, routes and roles, which `webmail` does not
  declare yet.
- **The generators still check the ledger without `--laws`.** A designer or the regression runs the
  laws. Once the reseal seals the contracts, the generators can read them from the baseline.
- The reseal, K1, K6 and G3 stand as before.

### Next session should start with
M6. Add the governed domain store, atomic commit and record authorization to the platform, then run
the `webmail` `CR_0` model with run cases that assert the resulting state.

## SOTU Handoff — 2026-11-24 · M4: the laws live in the kind contracts

### What changed
- **The staged kind contracts state their laws as conditions** in the condition language. Each
  breach reports `declaration_value_misfits_contract`, and its message names the law:
  - `PPKC_OBJECT_TYPE_V0`: S1, five parts of S4, G1, and K2's side that every transition belongs to
    an intent;
  - `PPKC_INTENT_V1`: K2's side that every declared state change is a transition, and that a link
    carries no state.
  - S2 and S3 stay in the field language: a closed type list, and references to object types.
- **`PPKC_KIND_CONTRACT_V1` succeeds V0 as a staged contract.** It allows `conditions`. The staged
  contracts drop `code`, `lane`, `category` and `laws`, which V0 would refuse and which belong to the
  vocabulary.
- **`check_models.py` holds no law.** It fits each artifact to its contract, then evaluates the
  contract's conditions. It also checks the three staged contracts against `PPKC_KIND_CONTRACT_V1`.
- **The condition language gains `reachable(edges, starts)`,** which S4 needs. Both readers
  implement it, and 7 shared cases test it. `doc/CONDITION_LANGUAGE.md` lists it.
- **13 planted defects** now cover every condition. Two are new: a non-final state that nothing
  leaves, and a creation outside the initial states.

### Gate: PASSING
- `regression.sh` passed 72 of 72 in scratch mode, with 58 condition-language cases.
- Genesis `db9588c8…` is unchanged. The bindings snapshot is `d9c352e3…`.

### Open
- **Laws still to state:** K1, K3, K4, K5, K6, G2 and G3. K6 has its data in `affects`, and G3 in
  B-5's `on_record`, but neither reaches an artifact yet.
- **The reseal takes in four staged contracts:** `PPKC_KIND_CONTRACT_V1`, `PPKC_OBJECT_TYPE_V0`,
  `PPKC_LINK_TYPE_V0` and `PPKC_INTENT_V1`. The vocabulary must list `object_type` and `link_type`.
- M5's work remains: a neutral model view built from the ledger and from the artifacts, compared by
  derivation, and the ledger's hard-coded relations moved into conditions.

### Next session should start with
M5. Build the neutral model view from the ledger answers, and have the ledger check refuse a breach
of S4 or K2 before anything is generated.

## SOTU Handoff — 2026-11-24 · M3: intents name what they change

### What changed
- **`PPKC_INTENT_V1` succeeds `PPKC_INTENT_V0`** as a staged kind contract with no prose. It adds
  `affects`: the object types and links an operation changes, with each state change. It carries
  law K2.
- **`generate_behavior.py` writes every intent through one function.** Its new `intents` mode writes
  only `DBIN`, one per operation, for a domain whose other behavior it cannot write yet. `webmail`
  gets 10 intents. Collatz's whole behavior lane regenerates byte for byte.
- **`check_models.py` judges law K2 in both directions.** Each state change an intent declares is a
  transition its object type declares, by that operation. A link carries no state. Every transition
  belongs to its operation's intent.
- **Four more planted defects** test K2 and the references, so the 11 cases cover M2 and M3.
- **The Collatz derivation record changed one line,** the digest of `generate_behavior.py`. No
  sealed artifact names that record.

### Gate: PASSING
- `regression.sh` passed 72 of 72 in scratch mode. It checks 14 `webmail` artifacts and their 11
  planted defects.
- Genesis `db9588c8…` is unchanged. The bindings snapshot is `d9c352e3…`.

### Open
- **Construction admits none of the new kinds yet.** The genesis reseal must add `DPOT` and `DPLT` to
  the vocabulary, and replace `PPKC_INTENT_V0` with V1. It joins R9 to R11 and the renames.
- The runbook does not yet list the `webmail` commands.

### Next session should start with
M4. Confirm that the condition language can state each law, and move S1 to S4, G1 and K2 from
`check_models.py` into the kind contracts as conditions.

## SOTU Handoff — 2026-11-24 · M2: the webmail semantic model, before the reseal

### What changed
- **Two kind contracts define the semantic model,** as machine blocks with no prose:
  `PPKC_OBJECT_TYPE_V0` (`DPOT`) and `PPKC_LINK_TYPE_V0` (`DPLT`), in the `local_unsigned`
  registry. Each lists the laws it carries: S1, S2, S4 and G1 for an object type, S3 for a link.
- **`tools/generator/generate_models.py` writes them from a V1 ledger:** one `DPOT` per C-1 state,
  one `DPLT` per C-4 link. `webmail` gets `DPOT_ACCOUNT`, `DPOT_CONTACT`, `DPOT_GROUP` and
  `DPLT_GROUP_MEMBERSHIP`, and they regenerate byte for byte.
- **`tools/checker/check_models.py` judges them independently.** It reads only the contracts and
  the artifacts, never the ledger, and uses the reference checker's reader and field language.
- **`tools/tests/model_cases.py` plants 7 defects** from `webmail/verification/defects/`, and the
  checker refuses each one with its law or condition.
- **S4 found a real gap, and the owner decided it.** The account had no end, because closing waits
  for a later change request. In `CR_0`, `open` is the account's final state.
- **The regression checks the `webmail` model** in four new checks.

### Gate: PASSING
- `regression.sh` passed 71 of 71 in scratch mode.
- Genesis `db9588c8…` is unchanged. The bindings snapshot is `d9c352e3…`.

### Open
- **Construction cannot admit `DPOT` or `DPLT` yet.** The kind vocabulary `PPKV` must list both
  kinds, and `PPKC_INTENT` must gain `affects` (M3). Both change the genesis, so both join the one
  genesis reseal, with R9 to R11 and the renames.
- Collatz stays on template V0 until the change request tools exist.
- X-1: closing an account, for a later change request.

### Next session should start with
M3. Extend `DBIN` with `affects`, generate it, and check that it names only the declared object
types, links and states.

## SOTU Handoff — 2026-11-24 · the webmail CR_0 ledger is answered under template V1

### What changed
- **The domain owner answered the `webmail` `CR_0` ledger** with the worker, one question at a
  time, in `pgc-ri2-domains/webmail/dossier/`. All 23 questions are answered, and
  `DOMAIN_DECISIONS_WEBMAIL.md` holds 103 confirmed entries, each with an `origin`.
- **The owner holds both roles,** domain owner and designer. The scope is §6 of
  `doc/WEBMAIL_PROBLEM_STATEMENT.md`, and the owner kept the plan unchanged.
- **`catalogs/DOMAIN_LEDGER_TEMPLATE_V1.md` asks what the semantic model needs.** The owner
  approved it as template steward:
  - C-1 gives each field a type, a role, `required` and `unique_within`, and each state an
    `object_owner` and a lifecycle. It seeds `DPOT`;
  - C-4 declares links, and seeds `DPLT`;
  - O-1 gains `affects`, the complete set each operation changes, committed atomically;
  - B-5 gains `on_record`, the inputs that name a record the caller's account must own;
  - C-5 declares the request record, and the requests the platform records at the boundary.
- **`ledger.py` checks the V1 references** among states, lifecycles, links, `affects`,
  `on_record` and `atomic_with`. It refuses an unknown `origin`, and counts the entries with none.
- **The ledger declares 10 operations, 3 states, 1 link, 5 rules, 15 cases and 10 terms.** The
  owner decided every open point of §6: assigned identifiers, unique email addresses and group
  names within an account, many groups per contact, atomic removal and first sign-in, "Not
  authorized." for unknown records, and identifiers only in the operation record.

### Gate: LEDGER CHECKS PASSING
- `webmail` under V1: 0 findings, 23 of 23 answered, nothing unplaced.
- Collatz under V0: 0 findings, and its 11 ledger defect cases pass. The platform ledger: 0
  findings. Collatz and the platform have no `origin` on any entry.
- The regression did not run. No generator or construction code changed.
- Genesis `db9588c8…` is unchanged. The bindings snapshot is `d9c352e3…`.

### Open
- **Collatz stays on template V0.** Its `CR_0` is sealed, so it moves to V1 only by a change
  request, once the change request tools exist (M2 and M3). Moving it also changes the template
  digest in its derivation record.
- X-1: closing an account waits on the owner, for a later change request. Until it closes, the
  `webmail` declaration measure is not full.
- X-2: the owner's Gmail and IMAP description waits for `CR_1` and `CR_2`.
- The earlier open items stand: §11 item 6, R10, C12-1 of `signed_federated`, and Collatz on
  `1e228c0e…`.

### Next session should start with
M2. Write the meaning and kind contracts of `DPOT` and `DPLT` and the extended `DBIN`, then
generate them from the `webmail` ledger. Decide with the owner whether account closing joins
`CR_0`.

## SOTU Handoff — 2026-11-24 · three decisions join the genesis reseal

### What changed
- **The owner decided three changes, and `doc/TODO_REFACTOR_CONSTRUCTION.md` records them.** Each
  one rides the single genesis reseal of M2 and M3, beside R9 to R11.
- **Artifacts carry no version** (§1 item 12). The snapshot is versioned, so an artifact keeps its
  name when its content changes. A declared standard revision of `2c`, `4c`, `4e` and KV-8 comes
  first. The reseal drops the `_V<n>` suffix from 576 names, and retires three refusals. This closes
  the former open item 5 of §11.
- **Each platform constitution takes the name of the standard document it restates** (§9). The name
  is the document's file name without its code, in capitals: `4c_identity_and_addressing` gives
  `PPCN_IDENTITY_AND_ADDRESSING`. Thirteen of the 23 names change, across 35 files. The census will
  refuse a name that breaks the rule.
- **Every platform shares one set of platform constitutions** (§1 item 13). They move to
  `pgc-ri2-platforms/registry/platform-policy/PLATFORM_CONSTITUTION/`, and their identities stay the
  same. The draft tool gains a second root, and the 12 rows that describe slice 1 are rewritten
  to describe what construction checks.
- **The constitutions map exactly to the standard.** The 23 constitutions restate the 24 documents
  of Parts I to VI. The profile leaves out `1a`, `7a` and `7b`.

### Gate: PASSING
- `regression.sh` passed 67 of 67. Only documents changed.
- Genesis `db9588c8…` is unchanged. The bindings snapshot is `d9c352e3…`.

### Open
- §11 item 6: whether to merge the constitutions into one per part of the standard, six in all. The
  recommendation keeps 23 and renames them. The owner decides before the genesis reseal.
- R10 waits on the owner.
- `signed_federated`: C12-2 requires C12-1, and C12-1 holds no answer.
- The owner decides whether Collatz should build on the evidence change `1e228c0e…`.
- After the reseal, `CLAUDE.md` and the runbook still show `_V0` names and per-platform constitution
  paths. Both need updating.

### Next session should start with
Milestone M1, unchanged. The owner reviews `doc/WEBMAIL_PROBLEM_STATEMENT.md`. The worker then opens
the `webmail` ledger and asks its questions for `CR_0`, one at a time. Build no new kind or tool
before the owner confirms the ledger.

## SOTU Handoff — 2026-11-22 · the construction refactor is planned

### What changed
- **`doc/TODO_REFACTOR_CONSTRUCTION.md` holds the agreed plan.** Design defects stop at the ledger,
  and construction keeps its independent refusal authority and its sealing.
- **The semantic and kinetic models become first-class governed objects:** `DPOT` (object type),
  `DPLT` (link type) and an extended `DBIN`. Thirteen coherence laws judge them.
- **`webmail` proves the direction, and grows into a complete sample domain beside Collatz.**
  `doc/WEBMAIL_PROBLEM_STATEMENT.md` holds its problem and its plan of change requests. The mail
  provider keeps the mail, and the service keeps what is personal. `CR_0` is accounts and an address
  book. The domain owner considers each later change request once the slice before it meets its evidence gate.
- **Two design reviews are reconciled into the plan.**
- **The owner chose:** the change request tools and R9 to R11 join this refactor, in one genesis
  reseal. New artifacts start with no prose.
- **Every repository carries the tag `pre-refactor`,** the rollback point. No code changed.

### Gate: PASSING
- The last `--clean` passed 108 of 108 and reproduced every file. Only documents changed after it.
- Genesis `db9588c8…` is unchanged. The bindings snapshot is `d9c352e3…`.

### Open
- R10 waits on the owner.
- `signed_federated`: C12-2 requires C12-1, and C12-1 holds no answer.
- The owner decides whether Collatz should build on the evidence change `1e228c0e…`.

### Next session should start with
Milestone M1. The owner reviews `doc/WEBMAIL_PROBLEM_STATEMENT.md`. The worker then opens the
`webmail` ledger and asks its questions for `CR_0`, one at a time. Build no new kind or tool before
the owner confirms the ledger.

## SOTU Handoff — 2026-11-21 · a clean rebuild reproduces every file (D30)

### What changed
- **The runbook builds from nothing.** Sections 0a to 0c clean the workspace to ground zero, then
  build a platform and a domain from their dossiers, step by step.
- **The clock no longer reaches a snapshot.** Each check record's name hashed its time and duration.
  The runtime bindings stored that name, so every rebuild sealed a new bindings snapshot.
- **Sealed artifacts now name a record by the digest of its determinative part (D30).** The
  generator, the derivation record and the `run_cases` record all use it. Evidence files keep their
  whole-record names, so each run keeps its own time.
- **`run_cases` lists its execution files in its observational part.** `record_shapes.py` checks that
  each file has the determinative digest its case names.
- **`regression.sh --clean` now requires every regenerated file to match.** The exception for the
  bindings, the binding proposal and the derivation record is gone.

### Gate: PASSING
- Two `--clean` runs in a row. The first changed exactly the four expected files. The second passed
  108 of 108 and reproduced those files byte for byte.
- Genesis `db9588c8…` is unchanged. The bindings snapshot is `d9c352e3…`.
- `.github/INSTANCES.md` keeps `a6a3fcb8…`: it records the `instance-1` tag, whose code still names
  whole records.

### Next session should start with
Build the change request tools (apply a diff, merge), then run R11 as the first platform change
request.

## SOTU Handoff — 2026-11-21 · tools by role, and construction proposals (D29)

### What changed
- **`tools/` holds four role folders:** `ledger/`, `generator/`, `checker/` and `tests/`. Each tool
  imports its neighbours through the four folders, named one by one.
- **Each system's `proposals/` is now `construction_proposals/`.** Construction is its only reader.
- Provenance prose and records now name the new tool paths. No sealed leaf names a tool, so every
  snapshot identity stays.

### Gate: PASSING
- The second `--clean` passes 108 of 108. Scratch passes 67 of 67, and `--live` 68 of 68.
- Genesis `db9588c8…` is unchanged. The bindings snapshot is `a6a3fcb8…`.

### Next session should start with
Build the change request tools (apply a diff, merge), then run R11 as the first platform change
request.

## SOTU Handoff — 2026-11-21 · one dossier process for every platform and domain (D28)

### What changed
- **`doc/DOSSIER_PROCESS_V0.md` is the one process** every platform and every domain follows. The
  designer decides, a worker asks and records, and the machine checks and generates.
- **Two templates share one grammar:** `catalogs/PLATFORM_LEDGER_TEMPLATE_V0.md` and
  `catalogs/DOMAIN_LEDGER_TEMPLATE_V0.md`. The platform ledger replaces the checklist.
- **Every dossier holds a ledger `CR_0_FULL_<TYPE>_LEDGER_<SYSTEM>.md` and a decision log.** The
  ledger's identity carries no version. A change is a diff, `CR_<n>_DIFF_<NAME>.md`, and a merge
  writes `CR_<n>_FULL_…`.
- **X-3 holds unplaced ideas**, and keeps a ledger incomplete. The platform designer stewards the
  templates, and a domain designer co-signs when a second voice is needed.
- **Tools:** `ledger.py` reads both templates and adds `next`. `platform_seeds.py` replaces
  `checklist_seeds.py`. `implied_set.py` reads the platform ledger.
- The converted decision logs mark every answer `carried`, naming the checklist commit it came from.

### Gate: PASSING after the commit
- Genesis `db9588c8…` is unchanged. The bindings snapshot is `5d752f95…`.
- The second `--clean` reproduced every generated file. Its only failures are the two seed checks,
  which compare with git and pass once `pgc-ri2-platforms` commits the new seed headers.
- Scratch passes 65 of 67 and `--live` 66 of 68, with the same two seed checks.

### Open
- `signed_federated`: C12-2 requires C12-1, and C12-1 holds no answer. The designer decides.

### Next session should start with
Build the change request tools (apply a diff, merge), then run R11 as the first platform change
request.

## SOTU Handoff — 2026-11-21 · one-command regression, and a clean-slate rebuild

### What changed
- **`.github/process/regression.sh`** rebuilds everything and runs every check (runbook §0). It has
  three modes:
  - no flag seals into a scratch folder;
  - `--live` seals into the live set and fails if a new snapshot appears;
  - `--clean` deletes every generated file and build folder, moves the live set aside, and
    regenerates all of it from the checklists, the ledger, the authored platform registry and the
    component source.
- **D5 fixed.** `generate_behavior.py --before-checks` writes the behavior without runtime bindings,
  so the chain can start from nothing. Runbook §8a uses it.
- **The derivation record sorts its component checks**, so its bytes no longer depend on the order
  of `--checks`.

### Gate: PASSING
- `--clean` reproduced every generated file byte for byte: seeds, proposals, the Collatz registry and
  the run cases. Only the files that name the new check records changed: two runtime bindings, the
  binding proposal and the derivation record.
- Genesis `db9588c8…` is unchanged. The new bindings snapshot is `050ebf76…`.
- Scratch mode passes 65 of 65. `--live` passes 66 of 66.

### Next session should start with
Decide R10 with the owner, then batch R9, R10 and R11 into one genesis reseal. Run
`regression.sh --clean` after it.

## SOTU Handoff — 2026-11-21 · slice 3.2: execution hardening (D27)

### What changed
- **Every run leaves a full record.** The runtime turns fuel run out, a trap, an unrouted outcome, a
  missing module and a rule fault into a closure failure with a record (EV-3, EN-9). A step may
  route `budget_exhausted` (P13). The runtime refuses an undeclared request field.
- **The plan is checked.** `Snapshot::open` checks the plan's structure (EX-5, EX-14), and six unit
  tests plant broken plans. The plan also names the debug log and each operation's actors.
- **The record fits its shape.**
  - `governing_ref` is the claimed profile, `subject_ref` the interaction, and `input_ref`
    `<request>@<snapshot>`.
  - `closure` lists each artifact the run read, with its authority. The path records each step's
    continuation and its `effect_module`.
  - `environment_readings` names the evaluator.
  - The path shape in `PPCN_EVIDENCE_V0` grew to match, and `tools/record_shapes.py` checks records.
- **No naming guess.** `PBCS_MUTATE_EXTERNAL_V0` declares `serves: mutate_external`, and
  construction links each import by it.
- **The web edge** refuses a foreign `Host` or `Origin`, and offers the actors' names.
- **Platform policy changed:** `PPCN_EVIDENCE_V0`, `PPKC_PLATFORM_CAPABILITY_SIDE_EFFECT_V0`,
  `PPPJ_EXECUTION_PLAN_V0` and `PBCS_MUTATE_EXTERNAL_V0`. The genesis resealed, and the Collatz chain
  regenerated.

### New identities
| Snapshot | Identity |
|---|---|
| Genesis | `db9588c820750f4e8e1af3ce9e3620906a1d0b44299d8cdec86b15f36d0fe3b0` |
| Evidence change | `1e228c0e…` |
| Collatz policy | `d2efee6d…` |
| Collatz behavior | `16a3c93a…` |
| Collatz bindings | `0a122c20f552f880013eb941ab3880226b0afa78f678d58408001008b18f44be` |

Component checks `50e16701…` and `cfc3e374…`. Run cases `14be1f68…`. All three module digests are
unchanged.

### Gate: PASSING
- **Builds and tests.** The snapshot, construction and execution builds pass. Runtime: 6 unit tests.
- **Platform.**
  - `check_lanes` refuses 0 of 16 candidates.
  - The case suites pass: parity 41, baseline 14, acceptance 5 and CEL 51.
  - Census places every requirement once. The 23 constitutions check clean.
  - All five snapshots are accepted.
- **Collatz.**
  - The defect suites pass: ledger 11, case 6, behavior 7 and derivation 7.
  - Derivation is complete.
  - `run-cases` passes 24 of 24.
- **Records.** 5 construction records and 24 execution records fit the shape, with 0 misses.
- **Probes.**
  - Fuel run out, an undeclared field, an unknown caller and a missing module each give the right
    refusal or closure failure, and a conforming record.
  - The web edge refuses a foreign Host and Origin with 403, and serves its own post.

### Open
- R9: `component_check` and `run_cases` records miss the record shape.
- R10, which is D1: the egress needs the ledger to link `sees` to outcomes. This is the owner's
  call.
- R11: rows EX-5, EX-14 and EN-9 can now name their proof.
- R9 to R11 each reseal the genesis, so take them as one batch.

### Next session should start with
Decide R10 with the owner. Then batch R9, R10 and R11 into one genesis reseal.

## SOTU Handoff — 2026-11-21 · one folder shape for every platform and domain (D26)

### What changed
- **Five folders per system.** Each platform and domain folder now groups its files by who writes
  them: `dossier/`, `registry/`, `implementation/`, `proposals/` and `verification/` (architecture
  D26, §21 rule 3). `components/` became `implementation/`. `cases/` became `verification/defects/`.
  The ledger, decision log, checklist and seeds moved into `dossier/`.
- **Snake_case system folders.** `local-unsigned` became `local_unsigned`, and `signed-federated`
  became `signed_federated`.
- **Run cases renamed.** The file is now `verification/RUN_CASES_COLLATZ_CONJECTURE_V0.json`.
- **D9 fixed.** `derivation.py` and `derivation_cases.py` take the run cases by `--cases <file>`. The
  derivation record names each input by file name and digest, never by folder.
- **Docs.** The architecture (D26, the dossier section, Part VII), the runbook (every path, and a
  table of the five folders), CLAUDE.md, both content READMEs, the domain design and the review.

### Gate: PASSING
- **Identity.** All five proposals reseal from the new folders to the same identities: genesis
  `f31bd77c…`, evidence change `d628d5cd…`, policy `8d628910…`, behavior `34204e71…` and bindings
  `dcc761ff…`. All three modules rebuild to the same digests.
- **Platform.**
  - `check_lanes` refuses 0 of 16 candidates.
  - The case suites pass: parity 41, baseline 14, acceptance 5 and CEL 51.
  - Census places every requirement once. The 23 constitutions check clean.
  - Both checklists regenerate their seeds unchanged.
- **Collatz.**
  - The ledger checks clean.
  - The defect suites pass: ledger 11, case 6, behavior 7 and derivation 7.
  - The run cases regenerate byte for byte.
  - Derivation is complete. Absolute and relative paths give the same record.
  - `run-cases` passes 24 of 24.
- **Derivation record diff.** Exactly two lines changed: the run cases file name, and the template's
  path, which became its file name.

### Next session should start with
The review's first group: every run leaves a full record (R1, R2, R3, R8, D2).

## SOTU Handoff — 2026-11-21 · slice 3.1: Collatz runs from the web

### What changed
- **The web edge.** `pgc-ri2-execution/crates/http` builds the `serve` binary. It reconciles state
  when it starts, listens on `127.0.0.1:7879` only, and offers each operation in the execution plan
  as a form. A run shows the outcome, the result class, the refusal text, the outputs, a chart of the
  sequence with its largest value marked, the path, and the execution record. The runtime gained
  `Snapshot::operations()` for it. Runbook §8c gives the command.
- **The architecture matches the build.** Slice 3 has its own section (§7a). Part III records the
  closure choice and the two new record types. Part VIII keeps two open decisions and lists the
  five the work closed. The domain policy codes are `DPNP` and `DPCN`.
- **The architecture review.** `doc/ARCHITECTURE_REVIEW.md` lists what to strengthen next: gaps in
  what runs (R1 to R8), gaps in the design (D1 to D11), and the order to take them in.

### Gate: PASSING
- **Build and tests.** Snapshot 8 tests pass, and construction 1 test. Execution builds.
- **Platform.**
  - `check_lanes` refuses 0 of 16 candidates.
  - The case suites pass: parity 41, baseline 14, acceptance 5 and CEL 51.
  - Census places every requirement once. The 23 constitutions check clean.
  - Genesis `f31bd77c…` is accepted with 93 leaves.
- **Collatz.**
  - The ledger has 0 open questions and 137 log entries.
  - The defect suites pass: ledger 11, case 6, behavior 7 and derivation 7.
  - Derivation is complete, and the committed record reproduces byte for byte.
  - `run-cases` passes 24 of 24 on bindings snapshot `dcc761ff…`.
- **Web.** A run of start 27, sent as an HTTP post, shows the sequence with largest value 9232. It
  writes the result log, an intent and its receipt, the debug log and one execution record.

### Next session should start with
Rename the domain's folders for readability. The platform reads names only from inside each
artifact (ID-1), so every snapshot identity must stay the same. Any identity that changes points to
a defect. Then take the review's first group: every run leaves a full record (R1, R2, R3, R8, D2).

## SOTU Handoff — 2026-11-21 · slice 3 closed: execution, and Collatz complete

### What slice 3 delivered
- **Execution (D20–D25).** `pgc-ri2-execution` holds the wasmi host, the component checks and
  `run-cases`, and the runtime. Components are core modules with one interface. Side effects reach
  the world only through `platform::PBCS_MUTATE_EXTERNAL_V0`. The runtime dispatches by address
  from the snapshot's execution plan.
- **Governance.** Workflow steps declare their inputs (EX-7, D24). Runtime bindings name the passing
  check as provenance, and construction never reads evidence (AI-15). The record types are
  `component_check` and `run_cases`. One condition evaluator, `pgc-ri2-snapshot/crates/conditions`,
  serves construction and the runtime.
- **Collatz is complete** on all three measures, on genesis `f31bd77c…`.

### Gate at close: PASSING
Snapshot and construction tests, execution build. Platform: check_lanes 0 refused, parity 41,
baseline 14, acceptance 5, census, CEL 51, every constitution's rows, genesis accepted. Collatz:
ledger 21 of 21, derivation complete, and the committed derivation record's measures reproduce.
The detailed entries below hold each step.

### Next session should start with
Choose slice 4. The candidates are the HTTP edge (`crates/http`), which translates names at the
boundary and judges what a case shows, and recording the evaluator's identity in each snapshot.
Open items: a derivation case for a hand-edited `run_cases` record; EN-3 and EN-4; 14 rows that
need only a condition; 25 `by_construction` rows that name `test to write`.

## SOTU Handoff — 2026-11-20 · slice 2 closed, the repository split, slice 3 begins

### Changes made
- **Slice 2 closed** in `pgc-ri2-transformation`, `pgc-ri2-construction` and `pgc-ri2-snapshot`,
  each tagged `slice-2`. Steps 5 to 7 are in it: the behavior route, the fold of invariants into
  constitution rows (D16), the derivation record and three measures, and the run cases.
- **D17, repositories follow the people who do the work** (Architecture Part VII, §20 to §22).
  - New repository `pgc-ri2-platforms`: `local-unsigned/` holds the checklist, seeds, registry,
    proposals and `cases/`, and `signed-federated/` the checklist and seeds.
  - New repository `pgc-ri2-domains`: `collatz_conjecture/` holds the ledger, log, generated
    registry, proposals, run cases, derivation record and `cases/`.
  - `pgc-ri2-transformation` keeps only `tools/`, `catalogs/` and `doc/`.
  - Each new repository started on `dev/1` with a `start` tag.
  - The move changed no byte of any artifact.
- **The prerequisites for the split.**
  - `tools/baseline.py` reads a sealed snapshot through the inspector's declared reads. Both domain
    generators now read the claimed profile and the one interaction binding from the genesis. The
    derivation record lists each read with the digest of its answer.
  - The planted defects left the tools for JSON case files beside their content, and
    `tools/plant.py` applies their steps. Every tool takes its registry, proposal and case file as
    arguments, and holds no content.
- **The runbook** (`.github/process/RUNBOOK.md`) runs every check from a platform or domain folder,
  and reaches the tools through `$T`. Its slice-close and setup loops include the two new
  repositories.

### Build and test status: PASSING
Run on 2026-11-20 from the new folders; every repository is committed and clean.

| Check | Result |
|---|---|
| `check_lanes` on the genesis | 69 policy artifacts admitted, 14 candidates, 0 refused |
| Parity | 38 cases, 0 failed |
| Baseline | 14 cases, 0 failed |
| Acceptance | 5 cases, 0 failed |
| Census | every requirement belongs to exactly one place (325 rows) |
| CEL | 51 cases, 0 failed |
| `cargo test` | construction 1 passed; snapshot 8 passed |
| Collatz ledger | 19 of 21 answered (P-4 open, M-1 not asked), 131 log entries, 0 unconfirmed |
| Ledger, case and derivation defects | 11, 6 and 5 cases, 0 failed |

Snapshots: genesis `4436c3fe…` (86 leaves), evidence change `23aa17cd…`, Collatz policy `340745e9…`
(88), Collatz behavior `d5c2f0f7…` (98). The genesis seals to the same identity from the new
folders.

### Open issues
- **P-4 is answered** (2026-11-20). Collatz relies on the platform's debug log and writes nothing
  of its own to it. The ledger checks clean: 20 of 21 answered, nothing open, 133 log entries.
- **Parked for the platform session (D18, D19).** The designer asked for "a platform facility such
  as dmsg in unix os that simply creates a system debug log with time stamp", "valid for all
  domains". Confirmed shape: for every run of any domain, the platform writes a timestamped line
  when the run starts (the public operation) and one when it ends (the outcome and result class).
  The end line marks an error on a failure outcome or when the platform cannot finish the run. The
  log holds no inputs, results or caller names. Still to decide on the platform's checklist: the
  ring size or how long lines are kept, the timestamp form, and who may read the log. The log stays
  outside snapshots, records and run cases, because its timestamps differ on every run.
- **M-1 is not asked.** The binding question waits for the machine to find more than one place a
  capability may run or keep its state. It blocks `DBRB`.
- **External effects are decided, not built.** C6-1 and C6-2 allow mutating effects under intent,
  receipt and reconcile. `PBEF`, `PBCS_MUTATE_EXTERNAL_V0`, its component and its store are owed,
  so `tools/implied_set.py` reports the capability as missing.
- **EN-3 and EN-4 are `pending`.** Nothing yet checks that a condition refuses only what its
  requirement forbids.
- **The evaluator stays in each reader.** It moves to its own crate, with its identity recorded in
  each snapshot, when execution arrives.

### Strategic decisions for the first two items of slice 3 (confirmed: D18, D19, D20)
1. **P-4: the console log is a platform facility, not a domain capability.**
   - P-4 is the back office's platform question, and it seeds "requests to the platform lanes".
     Each domain would otherwise write its own log through its own `DBCS`, with its own retention.
   - The leaning: the platform offers one governed operational log, declared in its checklist with
     what it keeps and for how long. A domain only says what it contributes.
   - The standard keeps evidence apart from what merely occurred (`3e` §2). The log is
     observational, so it never becomes a determination record.
   - **Batch the platform changes.** The log, the owed external-effect support (`PBEF`,
     `PBCS_MUTATE_EXTERNAL_V0`, the intent and receipt store) and a `conformance` record type
     should arrive as one platform change, sealed in one genesis reseal. Every reseal forces each
     domain to redraft its proposals in another repository.
2. **Conformance runs outside construction, as `pgc-ri2-conformance`.**
   - Construction holds as a property that it never runs a component. Running conformance inside
     it would break that.
   - D10 asks for an independent checker. The checker runs each component against its contract and
     the domain's run cases (proposal §9: interface, imports, budget, determinism, cases, identity),
     and writes a conformance record named by its digest. Construction admits a `DBRB` only when a
     passing record names the component's digest.
   - The component host, the WebAssembly runtime, should be one crate that execution and
     conformance share. Then conformance tests the same host that runs the component.
   - This needs a `conformance` record type in `PPEC_V0` and `PPCN_EVIDENCE_V0`, which goes into the
     batched platform change above.

### The batched platform change (D19), sealed
- **The platform architect chose:** a new kind `debug_log` (`PBDL`) for the log; the newest
  10,000 lines; UTC, ISO 8601, to the millisecond; the operator only reads it; and intents survive
  a crash in a durable append-only store, so C4-1 stays "no".
- **Checklists:** both gain section C12, the debug log (C12-1 to C12-4), and `PBDL` in A-2.
  `local-unsigned` chooses "append only log" in C3-1. `signed-federated` leaves C12 undecided.
- **Policy:** `PPKV_V0` lists `debug_log` (35 kinds), with `PPKC_DEBUG_LOG_V0` and the platform
  authority governing it. `PPEC_V0`, its contract and `PPCN_EVIDENCE_V0` add the `conformance`
  record type.
- **Behavior:** new `PBDL_LOCAL_UNSIGNED_V0`. `PBEF` now allows mutating effects under intent,
  receipt and reconcile. `PBST` offers append-only logs and declares the `intents_and_receipts`
  store.
- **Left for step 8:** `PBCS_MUTATE_EXTERNAL_V0` must name its component's digest, so it arrives
  with its component as a behavior change against the genesis, with no reseal. The platform writes
  the debug log itself, as it writes evidence, so the log implies no capability.
- **Parity** gains three planted defects (a debug log counted as evidence, one that keeps the
  caller's name, a store of an unoffered class), and two cases re-anchor on the new `PBEF`.
- **Sealed:** genesis `9bb1ac48…` (88 leaves), evidence change `5e7719ba…`, Collatz policy
  `41e8fed9…` (90), Collatz behavior `2d7627c9…` (100). Parity 41, baseline 14, acceptance 5,
  census, CEL 51; ledger 11, case 6, derivation 5. The generated Collatz elements did not change.
  `tools/implied_set.py` still reports `PBCS_MUTATE_EXTERNAL_V0` missing, as expected.

### D20 amended: component checks, not conformance
- Collatz is an ordinary domain. Standard conformance waits for a declared set of domains (D10),
  and no domain gets a design of its own for it. `pgc-ri2-conformance` moves to "Later".
- The checks proposal §9 lists (interface, imports, budget, determinism, cases, identity) are part
  of running any domain. They are now **component checks**, and run in `pgc-ri2-execution`, in the
  WebAssembly host that runs components. Construction still never runs a component, and binds one
  only when a passing record names its digest.
- Renamed: proposal §9 is "Component checks", step 8 is "Component checks", and the third measure
  is **verification** (`tools/derivation.py`; Collatz: 0 of 2 components, 0 of 24 cases).
- **Parked for the next platform batch (D19):** the record type `conformance`, sealed in genesis
  `9bb1ac48…`, should become `component_check`. Renaming it is a policy change, so it waits for
  the next reseal.

### Execution design (confirmed: D21, D22)
- **The designer chose KISS.** RI-2 meets the standard and supports token execution, and leaves
  silicon hosting and other hosts to later work.
- **D21: a tokenized snapshot, as in RI-1.** Construction seals two more projections at sealing.
  `PPPJ_VOCABULARY_V0` gives every name an integer address, in sorted name order, with reserved
  ranges for kinds and outcomes. `PPPJ_TOKENIZED_V0` holds the execution plan in addresses only,
  and names each handler by its component digest. RI-1 still keyed routing on names and pointed
  handlers at Python modules. RI-2 uses integers and digests throughout. Both contracts join the
  next platform batch, with the `component_check` rename. Construction builds them in step 9.
- **D22: core modules.** Components are core WebAssembly modules, run in `wasmi 2.0.0` with fuel
  metering. Each exports `memory`, `alloc(len)` and `run(ptr, len)`, and takes and returns
  canonical JSON. A transform imports nothing. A side effect imports only its contract's host
  functions. Rust builds each one for `wasm32-unknown-unknown` with a pinned toolchain, without
  wit-bindgen or wasm-tools.
- **Layout.** Component source sits beside its owner, in `pgc-ri2-domains/<domain>/components/`
  and `pgc-ri2-platforms/<platform>/components/`. `pgc-ri2-execution` is a Cargo workspace:
  `crates/host` and `crates/checks` now, with `crates/runtime` and `crates/http` later.

### Step 8 built: the host, the checks and the Collatz transform
- **The interface.** `run` returns the address and length of canonical JSON,
  `{"outcome": …, "outputs": {…}}`, packed into one 64-bit number. Modules never see tokens. At
  step 9 the runtime maps outcome names to vocabulary addresses (D21).
- **`pgc-ri2-execution`** is a Cargo workspace:
  - `crates/host` runs a module on `wasmi =2.0.0` with fuel, a fresh instance for each run and no
    host functions linked;
  - `crates/checks` builds `check-component`, which reads the declaration and the workflow from a
    sealed snapshot, runs every case that no rule stops first, and writes a `conformance` record
    to `evidence/` named by its digest.
- **The Collatz transform** lives in `pgc-ri2-domains/collatz_conjecture/components/work_out_the_sequence/`.
  It is a 32 KB module that imports nothing. A clean rebuild gives the same digest, `9a5da0bb…`.
  The `planted_loop` feature makes each step return to the start, and `PLANTED_LOOP.json` gives
  case 9 its request.
- **Result:** 6 of 6 checks hold, and 7 of 7 cases that reach the component pass (cases 1, 3, 4,
  9, 14, 19, 20). Each run used 46,630 to 245,771 units of fuel. The checker refused each planted
  defect: too little fuel (budget), no planted module (cases), the planted module as the component
  (cases and identity), and a side effect (refused).
- **Confirmed by the designer:** for a start past 9,007,199,254,740,991, no run starts, so the
  transform replies `number_too_large` with `sequence: []` and `largest_value: 0`. This is fine
  because the boundary shows "Number too large to continue." (case 20), so the user knows the input
  passed the algorithm's operating limit.
- **The checks read no new dependency.** A small JSON reader in `crates/checks` reads the case
  files, which are indented and hold nulls.

### The verification measure reads the component checks
- `tools/derivation.py` takes `--checks <record>...` and reads only those records. It refuses a
  record whose bytes do not match its name, or one that checks no component of the domain. A
  record counts when it passed, and when the declaration it checked, asked of the inspector in the
  record's own snapshot, equals the registry's. The derivation record lists each check with its
  module digest, snapshot, cases and inspector reads.
- Verification now has three counts. Components pass their checks: 1 of 2. Cases pass at their
  component: 7 of 24. Cases pass their run: 0 of 24, because the runtime runs a case end to end.
- `tools/derivation_cases.py` passes the records through, and plants defects in a copy named
  `check/<n>`. The new case "a component-check record edited by hand" makes 6 cases, 0 failed. A
  failed record, tried by hand, does not count.

### Side-effect design (confirmed: D23, D24)
- **D23.** The host's only I/O is two primitives: append to `intents_and_receipts`, and append to
  the `DBRB`'s place. It links them only into `PBCS_MUTATE_EXTERNAL_V0`, a module that writes the
  intent, performs the effect and writes the receipt. `DBCS_APPEND_THE_RUN_V0` imports only
  `pgc.mutate_external`. The intent id is the intent's position in the log. The runtime reconciles
  at start (step 9). Collatz's result log lives in `state/collatz_conjecture/`, and M-1 answers
  `place: result_log`.
- **D24, a gap found:** workflow steps declared no inputs, and EX-7 requires declared references.
  Each step now names `request.<field>` or `<contract>.<output>` for each input. Collatz's
  transform also outputs the start and step budget it used (ledger C-2).

### Side effects built (D23, step 1 of 4)
- **The host** links `pgc.mutate_external` into a domain side effect, and the two primitives
  `pgc.log_append` and `pgc.target_append` only into the platform's effect module. A module that
  imports a primitive directly fails to start. The host adds the platform module's fuel to the
  caller's run, and refuses a run whose total passes its limit.
- **Fuel is now exact.** wasmi compiled each function on its first call and charged that work to
  the run, so the fuel a run used changed with its limit. The host now compiles eagerly, and a run
  passes with a limit equal to the fuel it reports. The transform's case 1 dropped from 245,771 to
  106,443 units.
- **`PBCS_MUTATE_EXTERNAL_V0`'s module** lives in `pgc-ri2-platforms/local-unsigned/components/mutate_external/`,
  digest `fdaa36fe…`. It writes the intent, appends `{"entry", "intent"}` to the place, and writes
  the receipt.
- **`DBCS_APPEND_THE_RUN_V0`'s module** lives in `collatz_conjecture/components/append_the_run/`,
  digest `df41baa9…`. It checks the request and hands it on as the entry. Both modules rebuild to
  the same digest.
- **Side-effect checks** run the owner's `INPUT_SETS.json` on fresh scratch stores. Each run must
  write one intent and one receipt, and the place must hold the entry once exactly when the receipt
  says `mutated`. The checks caught each planted defect: a module that bypasses the platform, a
  wrong expectation, a transform posing as the side effect, a domain module posing as the platform
  module, no platform module, and too little fuel.
- **Verification:** 2 of 2 components pass their checks, 7 of 24 cases pass at their component, and
  0 of 24 pass their run.

### Step 2: the transform gives the start and step budget it used (D24)
- **Ledger C-2** now gives `[start, step budget, sequence, largest value]`, all whole numbers. The
  designer confirmed it when choosing D24. The log holds 135 entries. Ledger 11 cases and case
  defects 6 cases pass.
- **Regenerated:** only `DBCC_WORK_OUT_THE_SEQUENCE_V0` and `DBCT_WORK_OUT_THE_SEQUENCE_V0` changed.
  The run cases came out identical.
- **Sealed:** the Collatz behavior snapshot `d6af775c…` (100 leaves), against the policy
  `41e8fed9…`. The runbook names it.
- **The transform module** replies with `start` and `step_budget`. A start past
  9,007,199,254,740,991 gives `start: 0`. A step budget past that number counts as that number.
  The new digest `40c35645…` rebuilds the same.
- **Checked:** the old module fails the new declaration (`required output start is missing`). The
  new one passes 6 of 6 checks and 7 of 7 cases. The side effect passes again on the new snapshot.
  The old record no longer counts, because it checked a declaration that differs from the
  registry's. Verification: 2 of 2 components, 7 of 24 cases at their component.

### Step 3: the platform batch, sealed as genesis `1d4cf3df…` (89 leaves)
- **Step inputs (D24).** `PPKC_WORKFLOW_V0` gives each step `inputs`: `{input, from, field}`, where
  `from` is `request` or a contract. `platform::PPCN_EXECUTION_V0#EX-7` now refuses under
  `step_input_unresolved`: a missing required input, a reference that resolves to nothing, a step
  that does not route here, an output the earlier step does not give, or a value that holds
  something else. Rows: 83 refuse, 149 pending.
- **`PBCS_MUTATE_EXTERNAL_V0`** binds `fdaa36fe…`, touches `intents_and_receipts`, and replies
  `mutated` or `not_mutated`. `implied_set.py` finds it. The side effect's check now requires the
  platform module to be the one the `PBCS` binds.
- **Rename:** the record type is `component_check`.
- **`PPKC_RUNTIME_BINDING_V0`** gains `check: {record}`, the passing record as provenance.
- **Construction never reads evidence (AI-15, EV-4).** The designer's first choice, construction
  reading the record, would make evidence an input to a determination. D20 is amended: the generator
  writes a `DBRB` only from a passing record, and the derivation measure proves the match.
- **Platform checks:** parity 41, baseline 14, acceptance 5, census, CEL 51, every constitution's
  rows. One parity anchor followed the rename.
- **Collatz resealed:** policy `aa1c49b0…`, behavior `11d6acab…` with generated step inputs. The
  new `tools/change_cases.py` plants step-input defects against the sealed policy: 7 cases, 0 failed.
- **D21 moves to step 9's batch.** A projection contract with no builder would seal an empty
  projection.

### Step 4: M-1 and the runtime bindings
- **M-1:** `work out the sequence` runs in `host`, and `append the run` keeps its state in
  `result_log`. The ledger answers 21 of 21 questions, with 137 log entries.
- **`generate_behavior.py --checks`** writes one `DBRB` per M-1 answer from the one passing record
  for that capability. The behavior proposal leaves the bindings out, and they seal as
  `COLLATZ_CONJECTURE_BINDING_V0`, snapshot `08a79aed…`.
- **Derivation:** declaration 21 of 21, full. Derivation 14 of 14, full. Verification: 2 of 2
  components pass, both bound to the record that passed them, 7 of 24 cases at their component,
  and 0 of 24 through their run. Derivation cases: 7, with a binding edited to another module.

### Step 9a: the runtime, by name (D25)
- **One evaluator.** The condition language moved from construction into
  `pgc-ri2-snapshot/crates/conditions` (`pgc-ri2-conditions`), and construction and the runtime
  share it. Construction's rule runner stayed. Nothing changed in behavior: CEL 51, parity 41,
  baseline 14, acceptance 5, behavior cases 7.
- **`crates/runtime`** (the `run` binary) runs a request through the sealed workflow:
  - it checks the ingress's authorization first;
  - the check step evaluates the domain's rules;
  - each component runs the module its binding names, loaded from `modules/<digest>.wasm`. Bytes
    whose digest differs are refused;
  - each step takes its declared inputs and routes by outcome to an end.

  A side effect's `pgc.<name>` is `platform::PBCS_<NAME>_V0`. The runtime reconciles intents
  without receipts at start, keeps the debug log (D18, 10,000 lines), and writes one execution
  record with the run's `path`. An input the request leaves out arrives as empty text.
- **`canonical_value`** in the format crate writes run-time values without the YAML refusals of
  `SPECIFICATION.md` §1.3, which §1.5 now states. The request `start=007` showed the need.
- **`run-cases`** (in `crates/checks`) runs every run case end to end on fresh state: **24 of 24
  pass their run**, including the planted loop. It catches a missing planted module, a missing
  module and a module whose bytes differ from its name. Reconcile, tried on a planted crash,
  writes `mutated` for an intent whose entry the place holds and `not_mutated` otherwise.
- **Still open:** derivation's "cases pass their run" still reads 0, because nothing yet carries
  the run-case results to it as a record. Step 9b's batch can add that record type.

### Step 9b: the tokenized snapshot (D21), and Collatz is complete
- **Two projections, one platform batch.** The checklist's A-5 selects `addresses`, a new answer
  in every checklist, and `execution plan`, which already existed. `PPPJ_ADDRESSES_V0` and
  `PPPJ_EXECUTION_PLAN_V0` describe them, and `SPECIFICATION.md` §3.2 states them. The name
  "vocabulary" would collide with the kind vocabulary, so the projection is `addresses`.
- **Construction builds both at sealing** (`src/plan.rs`):
  - identities in force get addresses from 1, and the plan's words from 100001, all in sorted
    order;
  - the plan lists operations, and workflows with each step's inputs, handler and routing, in
    addresses only. Module digests stay as written, and `0` means none.
- **The runtime reads only the plan for structure.** It turns the public name into an address,
  routes every outcome by address, and reads names only at the edges: the request, a module's
  JSON, rule text, and records. An unbound component is refused (3d §6), as the behavior snapshot
  shows.
- **New record type `run_cases`.** `run-cases` writes one, and `derivation.py --runs` counts the
  cases that held, when the record ran the very cases file beside the ledger.
- **Resealed:** genesis `f31bd77c…` (93 leaves), evidence change `d628d5cd…`, Collatz policy
  `8d628910…`, behavior `34204e71…`, bindings `dcc761ff…`.
- **Results:** platform parity 41, baseline 14, acceptance 5, census. Collatz ledger 11, case
  defects 6, behavior cases 7, derivation cases 7, and **24 of 24 run cases through the plan**.
- **Derivation: `collatz_conjecture is complete`.** Declaration 21 of 21, derivation 14 of 14,
  verification 2 of 2 components bound and 24 of 24 cases through their run.

### Next session should start with
Close slice 3 (runbook §9, with `pgc-ri2-execution` in the loop). Then pick the next slice: the
HTTP edge (`crates/http`), which translates names at the boundary and judges what a case shows,
or recording the evaluator's identity in each snapshot.

## SOTU Handoff — 2026-11-20 · the interaction boundary, and the first ledger sessions

### Decisions
- The ledger has four parts: problem, boundary, operations and capabilities. The problem splits
  into a front office, the end user's view, and a back office, what support staff need.
- The worker parks anything the designer says early (X-2), and brings it back at its question.
  Log entries match answers by question and digest together.
- The platform selects the interaction boundary: HTTP, callers declare who they are, reach is this
  host only (127.0.0.1), and the result classes are accepted, refused and unavailable. Interaction
  forms and protocol bindings are governed artifacts. New checklist item C7-3, undecided in
  `signed-federated`.
- An operational artifact names the contract it realizes, never the reverse (GO-5). `DBCT` and
  `DBCS` gain `realizes`; `DBCC` drops `realized_by`. Ingress names no actor: its authorization
  condition says whom it admits. The genesis holds only the platform lanes; each domain arrives as
  a change.
- Each rule is one row of its constitution (D16, replaces D11). The row's requirement is the
  obligation and its condition the assertion, which is what `2f` §3 and §4.1 ask. The 325 platform
  invariants, the 2 domain invariants, the kinds `PPIV` and `DPIV` and their contracts are gone. A
  refusal names `<constitution>#<requirement>`, and a record lists rows in `rules_supplied`.
  `tools/check_rows.py` replaces `tools/derive_assertions.py` and writes no artifact.

### State
- Genesis reseals `1c1e75f2…` (386 leaves). The change `EVIDENCE_HASH_CHAIN_LOCAL_UNSIGNED_V0`
  seals `354820b5…` on top. Parity 39 of 39, baseline 12 of 12, acceptance 5 of 5.
- `PPCN_INTERACTION_BOUNDARY_V0` restates `5a`: 14 rows pending, IB-15 `by_construction`. 22
  constitutions restate 314 requirements. New: `PPKC_INTERACTION_BINDING_V0`,
  `PBBD_LOCAL_UNSIGNED_V0`.
- The `collatz_conjecture` ledger: problem, boundary (part), operations and capabilities
  confirmed; 20 cases; 60-odd log entries. P-3 and B-4 to B-6 are now unblocked.

### Next
1. Owed, decided: the platform allows mutating external effects under intent, receipt and
   reconcile (C6-1, C6-2), so the Collatz result log stays files with hand cleanup. The checklist
   and seeds hold the decision. `PBEF`, the implied `PBCS_MUTATE_EXTERNAL_V0`, its WebAssembly
   component and its intent and receipt store arrive together with execution, in one reseal.
   Until then `tools/implied_set.py` reports the capability as missing, and the sealed genesis
   stays as it is.
2. Finish Boundary for Collatz: the interface (P-3), actors, authorization, public operation.
   Define the missing terms: result log, largest value, loop, number too large. P-4 stays open.
3. Done, step 1: 14 domain kind contracts (the component digest lives only in `DBRB`), the
   vocabulary at 36 kinds with `PPIV` and every domain kind derived, and `PPCN_DOMAIN_PROFILE_V0`
   restating `6c` (DP-4, DP-9 and DP-11 refuse; the rest wait for a domain). Genesis reseals
   `0684f482…` (412 leaves), the change `e440032e…`. 23 constitutions restate 325 requirements.
   Parity 39, baseline 12, acceptance 5.
   Step 2 so far: `tools/ledger.py` checks a ledger against its template and its log (template,
   shape, terms, references, decisions), and digests answers; `tools/ledger_cases.py` plants 10
   defects and finds each. The Collatz ledger checks clean: 19 of 21 answered, 0 unconfirmed,
   124 log entries. The paper dry run on RI-1's book catalog (`doc/LEDGER_DRY_RUN.md`) found the
   template weak on state. The operation question now asks what it does (create, change, read,
   query or compute) and to which thing. Reads and queries, relations, identity rules and what
   follows a change of identity wait for the first domain that keeps state. Step 2 is done.
   Step 3 is done: both readers gain `matches`, with a pattern subset of RE2 they implement
   themselves, and a budget of 1,000,000 steps per evaluation. `pgc-ri2-construction/tests/
   cel_cases.txt` holds 51 shared cases; `cargo test` and `tools/cel_cases.py` both pass them. The
   ledger checker checks types: `matches` only on text. The evaluator moves to its own crate, and
   snapshots record its identity, when execution arrives.
   Step 4 is done. A new authority, `PPAU_DOMAINS_V0`, constituted by the owner, governs every
   domain kind, because the owner judges the profile and may not also govern candidates. Collatz
   is now a concern of it (B-2 reconfirmed). `tools/generate_policy.py` writes `DPNP`, `DPCN` (two
   rows, two CEL conditions) and `DPIV_CC_1`, `DPIV_CC_2` from a clean ledger, byte for byte.
   Construction now admits domain policy in a change that carries no domain behavior: a domain
   arrives policy first. Parity 39, baseline 14, acceptance 5, CEL 51.
   Step 5 is done. `tools/generate_behavior.py` writes ten behavior artifacts from a clean ledger,
   byte for byte: actor, intent, ingress, egress, three capability contracts, the transform, the
   side effect and the workflow. Construction first refused four under GO-5, so three domain kind
   contracts changed (see Decisions). All ten behavior artifacts admitted. No `DBEV` (O-4 is
   empty) and no `DBRB` (it waits for conformance).
   Step 5a is done: the fold (D16). The vocabulary holds 34 kinds. Three enforcement conditions
   now range over rows: `obligation_without_assertion` (EN-1), `row_form_and_evidence_disagree`
   (EN-5) and `condition_has_no_home` (EN-11). EN-3 and EN-4 became `pending`: nothing yet checks
   that a condition refuses only what its requirement forbids. Genesis reseals `4436c3fe…` (86
   leaves, from 413); the evidence change `23aa17cd…`; Collatz's policy `340745e9…` (88 leaves);
   its behavior `d5c2f0f7…` (98 leaves). Parity 38 (one case only an invariant could show is
   gone), baseline 14, acceptance 5, CEL 51, census 325.
   Step 6 is done. `tools/derivation.py` regenerates both domain lanes into a scratch folder,
   refuses an element that differs, one no generator wrote and one missing, and writes
   `dossiers/collatz_conjecture/DERIVATION_COLLATZ_CONJECTURE_V0.json`. The record is provenance,
   so it sits beside the ledger, not in `evidence/` (`3e` §2). It reports Collatz as not complete:
   declaration 19 of 21 (P-4 open, M-1 not asked), derivation 12 of 12 with P-4 and M-1 blocking,
   conformance 0 of 2 components and 0 of 24 cases. `tools/derivation_cases.py` passes 4 of 4.
   Owed: the generators read the binding from the registry, not from the sealed baseline through
   the inspector, so the record lists no inspector read yet. Step 7 is done. `tools/generate_cases.py` checks each
   of the 24 cases against the generated rules and the ingress's authorization, both evaluated in
   CEL, and writes `dossiers/collatz_conjecture/CASES_COLLATZ_CONJECTURE_V0.json`: 24 run cases,
   one of them (the loop) against a planted defect in the transform, and a removal defect for each
   of the three rules. CC-1 holds in 14 cases and refuses in 9; CC-2 holds in 19 and refuses in 4;
   the authorization holds in 19 and refuses in 4. `tools/case_defects.py` plants 5 mistranslated
   rules and the tool refuses each. The derivation record now covers the run cases too.
   **Slice 2 is complete** and ready to close (runbook §9). Steps 8 to 10 (conformance, execution
   and the HTTP adapter, a delta) are slice 3, with D6, D8, D9 and D14.
4. Decided after the slice closed (D17, Architecture Part VII): repositories follow the people
   who do the work. `pgc-ri2-platforms` holds every platform, `pgc-ri2-domains` every domain, each
   in its own folder with its registry, proposals and cases. `pgc-ri2-transformation` keeps the
   neutral tools, the shared catalogs and `doc/`. A content repository reads another only through
   a sealed snapshot. The plan replaces `pgc-ri2-platform-policy`, `pgc-ri2-platform-behavior`,
   `pgc-ri2-platform-capabilities` and the per-domain repositories; `pgc-ri2-conformance` becomes
   the checker alone. The move waits for two things: the domain generators read the platform
   binding from the baseline, and the planted defects leave the tools for case files (§22).
   Both prerequisites are done. `tools/baseline.py` asks the sealed genesis through the inspector,
   and both generators read the claimed profile and the one interaction binding from it; the
   derivation record lists the three reads with their answer digests. The planted defects moved
   to JSON case files: `dossiers/local-unsigned/cases/` (parity 38, baseline 14, acceptance 5, and
   a frozen domain fixture) and `dossiers/collatz_conjecture/cases/` (ledger 11, case 6,
   derivation 5). `tools/plant.py` applies their steps. Every generated element and the run cases
   came out byte-identical. The move is done (§22): `pgc-ri2-platforms/local-unsigned/` and
   `signed-federated/` hold the checklists, seeds, platform registry, proposals and cases;
   `pgc-ri2-domains/collatz_conjecture/` holds the ledger, log, generated registry, proposals,
   run cases, derivation record and cases; `pgc-ri2-transformation` keeps `tools/`, `catalogs/`
   and `doc/`. No byte of any artifact changed: the genesis seals to `4436c3fe…` again, and the
   seeds, generated elements and run cases regenerate identically. Every check passes from the new
   folders (runbook §4 to §8a).

## SOTU Handoff — 2026-11-19 · the domain ledger

### Decisions
- A domain owner answers one ledger, and a machine generates both domain lanes from it
  (Architecture D13). The ledger has four parts: problem, boundary, operations and capabilities. Every
  rule is one question, answered in CEL. A rule only refuses, and an operation's routes choose.
- Every ledger starts as a copy of `dossiers/LEDGER_TEMPLATE_V0.md`, so every domain gets the same
  questions, whoever answers them. Each question traces to the standard, mostly `6c` §5.
- The ledger is the complete source. The domain-policy constitution is generated whole.
- A `DBCT` reads only its inputs and gets no host imports. Every other effect is a `DBCS`.
- The machine reports three measures of completeness apart: declaration, derivation and
  conformance.
- A change is a delta against a pinned predecessor (D14). Once sealed, a chain may be consolidated.
- The domain kinds arrive by reopening and resealing the genesis, not as a change proposal. A
  formal change waits until one domain has run end to end.

### State
- `doc/DOMAIN_DESIGN_PROPOSAL.md` holds the design, reconciled with an expert review.
- `dossiers/collatz_conjecture/LEDGER_COLLATZ_CONJECTURE_V0.md` answers every question. Collatz is a concern of the
  platform owner's authority.
- Nothing is built yet for slice 2.

### Next
1. Step 1 of the proposal's build order: the domain kinds, their contracts and vocabulary, and the
   constitution for `6c`. Then reseal the genesis.
2. Then steps 2 to 10.

## SOTU Handoff — 2026-11-19 · the snapshot inspector

### Decisions
- Domain design reads the baseline it changes: the closed loop. The inspector reads the sealed
  snapshot and the evidence folder directly, and never asks a running platform. Construction and
  execution stay apart, and the runtime stays thin.
- `pgc-ri2-snapshot-format` becomes `pgc-ri2-snapshot`, a Cargo workspace of two crates. The format
  crate keeps its name and holds the canonical form, the digest, the layout and acceptance checks
  1 to 5. The inspector crate depends on it, never the reverse, so a split moves one folder.
- Acceptance check 6, the composition rules, stays in construction with the rule evaluator.
  `construct --show` moved to the inspector as `inspect --show`.
- The inspector answers only the reads the snapshot declares (`PBRO_*`), using only the
  projections each read declares. Rust, with no new dependency. The web page listens on 127.0.0.1
  and answers GET only, as the profile's read surface requires.
- The pages show declarations only, because the snapshot holds no prose.

### State
- `inspect` answers all five declared reads on the genesis `5baa320e…`, and refuses an undeclared
  read, a missing or undeclared input, an unknown kind or identity, a records read without the
  evidence folder, and a forged snapshot.
- The web page serves the snapshot, the kinds map, each kind, each artifact, each constitution's
  rows linked to their invariants, and the records about an identity. `?json` on a page shows the
  answers it used.
- Construction, parity, baseline and acceptance pass against the moved format crate.

### Next
1. The closed loop's step 5: transformation records each question it asks, by snapshot, read,
   inputs and answer digest.
2. Then the slice 2 backlog, starting with the domain lanes.

## SOTU Handoff — 2026-11-18 · slice 1 closes

### Decisions
- Slice 1, platform behavior and policy for the genesis snapshot, closes. Its exit test holds:
  genesis refuses every planted defect and names the right invariant for each (Architecture §6).
  What remains is proof and coverage work, and it moves to slice 2.
- Slices 2 and 3 merge into one smaller slice 2, domain implementation (Architecture §7). The first
  domain is `collatz_conjecture`, and slice 2 runs it. No domain has a special role: a domain's
  README states its purpose, and testing conformance is a purpose a set of domains may serve later.
- The master checklist and the generator wait until a second platform needs them.
- `main` starts in each repository as one commit holding `dev/1`'s tree, tagged `slice-1`.
  Development continues on `dev/1`.

### State
- Genesis seals `5baa320e…` (368 leaves) and passes acceptance against its profile. The change
  `EVIDENCE_HASH_CHAIN_LOCAL_UNSIGNED_V0` seals `14e8c08e…` on top of it.
- 21 constitutions decide all 299 requirements they restate. A tool generates the 299 invariants.
  The profile leaves out the other 65 of the standard's 364 requirements, each with a reason.
- 79 rows refuse under a condition, 127 are `pending`, 89 `by_construction`, 4 `not_platform`.
- 18 conditions live in ten constitutions as data. Both readers evaluate them, and their reports
  agree on all 39 planted-defect cases. Baseline 12 of 12, acceptance 5 of 5.
- Every determination leaves a record in `evidence/`.
- `doc/REVIEW_SLICE_1.md` lists what a reader accepts. Its boxes stay open for the review.

### Slice 2 backlog, in order
1. The domain lanes: the domain policy and domain behavior kinds, their contracts and vocabulary
   entries, and the domain profile (`6c`, which the platform profile leaves out as `domain_side`
   today).
2. `collatz_conjecture` through both domain lanes, as a governed change against genesis, with a
   planted defect for each domain rule.
3. Its capability: a WebAssembly component declared under `DBCT`.
4. The minimum execution to run it: `pgc-ri2-execution`, a runtime that accepts the sealed
   snapshot and runs the domain, and a record of each run.
5. Carried from slice 1, done where the domain touches them: the four construction tests
   (construct twice, move and rename every file, reorder the proposal, forge the evidence folder),
   which prove 11 of the 23 rows whose proof says `test to write`; the 14 rows that need only a
   condition; the 10 "Check" rows and the 80 shared titles; acceptance records; the `5a` audit; and
   experiments A and B.
6. Parked: requirements for domain policy written as a domain standard. Revisit once
   `collatz_conjecture`'s domain policy exists.
7. Later: the master checklist and the generator, when a second platform needs them; which domains
   serve conformance; and the notes for the standard's v2.

## SOTU Handoff — 2026-11-18 · the invariant compiler, rolled out

### Decisions
- A tool generates each invariant from one row of its constitution's decision table (D11). People
  write the row, and nobody edits the invariant. A generated invariant is named after its
  requirement, in capitals (`PPIV_TR_15A_V0`), and carries a title, its gap and its provenance.
  It copies no text from the standard. `doc/INVARIANT_COMPILER.md` records the why, the results
  and what is open.
- Constitutions state every rule that spans artifacts as data, in a subset of CEL (D12,
  `doc/CONDITION_LANGUAGE.md`). Both readers evaluate the same data, and their code holds no rule.
- A row with no condition names its gap: `pending`, `by_construction` or `not_platform`.
- Every condition has one home: construction's own steps, or exactly one constitution.
  Construction refuses an orphan under `condition_has_no_home`, which `PPCN_ENFORCEMENT_V0` states
  as data (EN-11). Each reader exposes the conditions its code reports as the binding `built_in`.
- A constitution lists neither its obligations nor its invariants. Its rows state both, and each
  invariant's `constitution` holds the other side of the relation (`2a` §3.2). The vocabulary keeps
  its `registry`, a concept the standard names (`2d` §2).
- Every determination leaves a record. Construction refuses to judge a proposal without
  `--evidence <dir>`, and fails when it cannot write the record (AI-14).
- A row may carry `proof` and `reason`. A `by_construction` row must name its proof: the test that
  would fail, or `test to write`. The review sheet retired once its rows reached the constitutions.
- The genesis proposal stays provisional until slice 1 closes. It was redrafted on the experiment
  branch, without `PBEV_LOCAL_UNSIGNED_V1`. It now seals `5baa320e…` (368 leaves).
  The change `EVIDENCE_HASH_CHAIN_LOCAL_UNSIGNED_V0` seals `14e8c08e…` on top of it. The snapshots sealed before the conditions existed
  apply none of them, so they were retired.
- The snapshot format reads `0x`, `0o` or `0b` as a number prefix only when every later character
  is a digit of that base. A digest starting `0b5f…` is now a word.
- The domain-standard idea (requirements for domain policy, mirroring the PGC standard) is parked
  until slice 2.

### State
- The experiment merged into `dev/1`. The tag `design-checkpoint-1` marks the design before it.
- All 21 constitutions hold their decision tables. `tools/derive_assertions.py` generates all 299
  invariants, `PPIV_<REQUIREMENT>_V0`, and they replaced 147 hand-written ones. People now write
  7,456 words of rows instead of 40,543 words of invariants. Regenerating gives identical bytes.
- 79 rows refuse under a condition, 127 are `pending`, 89 `by_construction` and 4 `not_platform`.
- 18 conditions live in ten constitutions. Parity agrees on 39 of 39 cases, and every condition
  refuses at least one planted defect. Baseline 12 of 12, acceptance 5 of 5.
- `tools/census.py` places all 364 requirements: 299 in the 21 constitutions, 65 left out by the
  profile with a reason. It passes.

### Next
1. Write the 14 conditions that rows still need, and the 23 tests that `by_construction` rows name
   as `test to write`.
2. Confirm the 10 rows whose reason starts with "Check", and give the 80 shared titles their own
   words.
3. Audit the 15 inspection-boundary requirements of `5a` one by one.
4. Run experiment A (construction refuses a hand edit of a generated invariant) and experiment B
   (a change after genesis).
5. Slice 2 starts with the master checklist and per-platform instances. Run the census on the
   master, and trace every item by requirement identity.

## SOTU Handoff — 2026-11-17 · the genesis rules begin

### Decisions
- Every machine block has two parts. The `envelope` holds `identity`, `version`, `kind` and
  `governance`, and nothing else. The `declaration` holds what the kind defines. Each artifact
  declares its version. The `_V0` at the end of a name is only a naming pattern.
- A machine block names its kind by its full name, such as `platform_invariant`. The four-letter
  code starts the identity as a naming pattern, and construction never reads a kind from it (KV-4).
- `PPKC`, the kind contract, joins the platform codes. `PPPJ`, the projection contract, joins
  them later on the same test, which makes 21. A contract changes when its
  own kind changes, so it earns its own kind. `PPKV` lists the kinds and names each kind's contract.
- A kind whose contract is still pending admits nothing. Construction refuses its artifacts until
  someone accepts the contract.
- Each invariant names how conformance proves it, using the standard's four discharge classes:
  observational, structural, comparative and derivational (`7a` §7, D4). This replaces "obligation
  class". A rule that says something *cannot* happen needs structural evidence.
- `provenance` is a trace field. It points at a seed, and construction never resolves it. Each kind
  contract declares this.
- A registry entry that names a refused contract is an unresolved reference, so construction
  refuses the vocabulary, and with it everything else (ID-14, no fallbacks). Genesis seals all or
  nothing, so one bad contract blocks the build either way. The checker prints its first round of
  findings, so authors still see each original defect.
- An invariant takes one of two forms. A **refusal** names a condition construction refuses, and
  needs the full observational case. A **property** says how construction itself behaves, and needs
  structural, comparative or derivational evidence (`7a` §7). `checked` now names the obligations of
  `4a` §5, plus `construction.throughout` for properties.
- Construction reads a **proposal**, never a folder (GC-4). Each entry names an identity, a file
  and a byte digest. `tools/draft_proposal.py` drafts one from the lanes, and the proposer reviews
  it. The proposal lives in `proposals/`, outside the lanes, and its digest is the construction
  record's `subject_ref`.
- A proposal has two parts, following spine rule 4 and Semantic Model §11. The **closure** holds the
  claimed profile and every policy artifact: the `C` that judges. The **candidates** hold the
  behavior being judged: the `π`. Construction establishes the closure first. If any part fails,
  it refuses the whole proposal and judges no candidate (SM-4). A candidate of a policy kind is
  refused (SN-7). The first version of the proposal mixed the two, and this corrects it.
- `checked` also names `sealing`, `acceptance`, `execution` and `transformation`.
- Each constitution lists its **obligations**: every requirement of the part it restates. The
  checker refuses a constitution whose obligation no admitted invariant cites (EN-1). A refusal
  invariant covers an obligation about proposals. A property invariant covers an obligation about
  the platform's own mechanism, which no proposal can violate. Either form counts as coverage
  (accepted 2026-11-17).
- `PPAU`, the authority, is a platform policy kind (22 platform codes). An authority exists only
  by a declared act that answers the five questions of `2e` §3.2. Every envelope's
  `governance.authority` is a reference to an admitted authority. At genesis the owner,
  `PPAU_OWNER_V0`, is the one root authority: it accepts the two profiles and constitutes
  `PPAU_PLATFORM_V0`, which governs every other platform kind.
- A constitution states its scope as a set of lanes in `applies_to`, never as everything (CA-7).
  Each invariant's `checked` says when its rule runs.
- The vocabulary gives each kind one semantic category (definitional, normative, contractual,
  operational, participatory or evidential) and the provenance values it permits, in
  `provenance_values`. Every kind today is `authored`. The vocabulary's `categories` holds each
  category's contract as data: which categories it may refer to, whether it carries authority, and
  how it stands toward execution. Only normative elements govern.
- A successor declares supersession in an optional `supersedes` field of its envelope's
  governance. The envelope stays closed (`2c` §6), and only the successor records the relation.
- Construction searches each artifact's prose for a superseded identity, only to refuse it
  (`4e` §4). Prose still decides nothing. An artifact that names a real identity in its prose must
  be re-pointed when that identity is retired, so examples inside rule artifacts use placeholder
  names such as `PPIV_X_V0`.
- `PPPJ`, the projection contract, is a platform policy kind. Each contract states one
  projection's source, what it carries and leaves out, its derivation, and when the derivation
  refuses. The profile only selects projections. Construction refuses a profile that selects a
  projection with no contract.
- Everything we write follows the plain, active style in the workspace `CLAUDE.md`.

### State
- A constitution may define a structure its invariants check, in a `defines` field written in the
  kind contracts' field language. `PPCN_MACHINE_BLOCK_V0` defines the machine block this way, so no
  rule hides in code.
- `registry/platform-policy/` holds 205 drafts, and `registry/platform-behavior/` holds 13. None is
  accepted yet. `proposals/GENESIS_LOCAL_UNSIGNED_V0.yaml` puts the 205 in its closure and the 13
  among its candidates. `tools/check_lanes.py` admits all of them. Every obligation of the
  twenty-one constitutions has an invariant: 152 invariants (41 refusals) cover all 299 obligations.
  Every part the local profile needs now has a constitution.
  Parts I and II of the standard are complete.
- 12 invariants are checked at execution. Two of them are refusals: UNROUTED_OUTCOME_REFUSED and
  RESULT_FITS_CONTRACT. The checker stands in for construction only, so these wait for the
  runtime.
- Eight category assignments are judgment calls for review: `placement`, `platform_evidence` and
  `change_and_versioning` as operational; `budget` and `authority` as normative;
  `projection_contract` and `intent` as contractual; `domain_event` as definitional.
- The checker holds no fixed identity. It finds the vocabulary through the claimed profile's
  `refers_to.kind_vocabulary` (KV-1), and the machine-block definition through the one
  constitution whose `defines` holds `machine_block`. The drafts:
  - the profiles `PPNP_LOCAL_UNSIGNED_V0` and `PPEP_LOCAL_UNSIGNED_V0`, and the placement
    `PBPL_LOCAL_UNSIGNED_V0`;
  - the identity constitution with seven invariants covering ID-1 to ID-15, with ID-5, ID-11 and
    ID-15 cited by invariants of the supersession, construction and snapshot constitutions;
  - the machine-block constitution with nine invariants covering MB-1 to MB-15, with MB-3, MB-6,
    MB-7 and MB-13 cited by invariants of the identity and construction constitutions;
  - the construction constitution with eleven invariants covering GC-1 to GC-15: four refusals
    (CANDIDATES_DECLARED, COPIES_AGREE, OUTCOME_ANSWERED, CARRIED_MATCHES_DETERMINED) and seven
    properties (NO_EXECUTION, OBLIGATIONS_ORDERED, NO_PARTIAL_OUTPUT, REFUSE_NEVER_REPAIR,
    NO_ORIGINATED_MEANING, REPRODUCIBLE, WHOLE_OVER_WHOLE);
  - the snapshot constitution with eight invariants covering SN-1 to SN-14: two refusals
    (PROFILE_EXTERNAL, ACCEPTANCE_VERIFIES) and six properties (IMMUTABLE, IDENTITY_DERIVED,
    SELF_DESCRIBED, EXECUTION_CLOSURE, PORTABLE, NO_GENESIS_EXEMPTION);
  - the projection constitution with seven invariants covering PJ-1 to PJ-12: three refusals
    (PROJECTION_CONTRACTED, PROJECTION_DETERMINED, NOTHING_OMITTED) and four properties
    (DERIVATION_PURE, FAITHFUL, SOURCE_GOVERNS, PROVENANCE_CARRIED);
  - the supersession constitution with eight invariants covering SU-1 to SU-12: two refusals
    (REFERENTIAL_CLOSURE, AMENDMENT_KEEPS_SEMANTICS) and six properties (NOT_REDIRECTION,
    DECLARED_ON_SUCCESSOR, UNREACHABLE_BUT_RETAINED, NO_MECHANISM_DELETES, BLAST_RADIUS_DETERMINED,
    NO_RETROACTIVE_CLAIMS). The checker shows REFERENTIAL_CLOSURE refusing a dangling reference, in
    the block and in prose. AMENDMENT_KEEPS_SEMANTICS waits for a baseline;
  - the enforcement constitution with nine invariants covering EN-1 to EN-14: one refusal
    (OBLIGATION_COVERED) and eight properties;
  - the evidence constitution with ten invariants covering EV-1 to EV-19, with EV-3, EV-4 and
    EV-11 cited by invariants of the enforcement and construction constitutions. It `defines` the
    determination record, split into determinative and observational fields: the standard's floor.
    One refusal, EVIDENCE_FIELDS_CLASSIFIED, refuses a `PPEC` that leaves out a field, adds one,
    or marks a determinative field observational. The checker enforces it. This replaces the
    `PPEC` contract's semantic constraint `every_record_carries_the_fields_of_3e_3_1`;
  - the kind-vocabulary constitution with five invariants covering KV-1 to KV-10, with KV-2,
    KV-4, KV-5 and KV-10 cited by invariants of the machine-block constitution. Two refusals the
    checker enforces: VOCABULARY_NAMED (the profile names the one vocabulary in force) and
    VOCABULARY_CONSISTENT (the vocabulary and its registry agree). VOCABULARY_CONSISTENT replaces
    the vocabulary contract's four semantic constraints;
  - the closure-and-authority constitution with nine invariants covering CA-1 to CA-12, with
    CA-12 cited by CAUSE_DISTINGUISHED. Four refusals the checker enforces: AUTHORITY_CONSTITUTED,
    JURISDICTION_EXCLUSIVE, AUTHORITY_HAS_JURISDICTION and PROFILE_AUTHORITY_DISTINCT;
  - the governance constitution with six invariants covering GS-1 to GS-9, with GS-9 cited by
    CONCEPTS_SEPARATE. Its refusal BOTH_ENDS_AGREE checks four two-sided pairs: constitution and
    invariant, environment profile and platform profile, kind contract and registry, and a
    contract's governance assertion and the vocabulary's. It refuses both ends of a disagreement.
    It retires six semantic-constraint names; 11 remained on six contracts;
  - the ontology constitution with five invariants covering GO-1 to GO-12, with GO-10, GO-11 and
    GO-12 cited by invariants of three other constitutions. Two refusals the checker enforces from
    the vocabulary's category contracts: CATEGORY_CONTRACT_KEPT and AUTHORITY_FROM_NORMS_ONLY;
  - the semantic-model constitution with five invariants covering SM-1 to SM-12, with SM-5a,
    SM-7a and SM-7b. Seven invariants of other constitutions also cite SM-3, 4, 5, 5a, 7, 8, 10
    and 12, because they already enforced them;
  - the architectural-invariants constitution, covering AI-1 to AI-17. Sixteen were already
    enforced by invariants of other constitutions, which now cite them. It holds one new invariant,
    EFFECTS_THROUGH_DECLARED_SURFACES (AI-13), and a table of where each AI rule lives;
  - the execution constitution with seven invariants covering EX-1 to EX-18, with six EX rules
    cited by five invariants of other constitutions. Two refusals at execution
    (UNROUTED_OUTCOME_REFUSED, RESULT_FITS_CONTRACT) and five properties (ROUTING_IS_DATA,
    NO_IMPROVISATION, STORE_WRITTEN_BY_OWNER, EVENTS_TRIGGER_NOTHING, BOUNDARY_NEUTRAL);
  - the runtime constitution with three invariants covering RT-1 to RT-13, with nine RT rules
    cited by seven invariants of other constitutions. New: RUNTIME_DOMAIN_FREE,
    NOTHING_CARRIED_FORWARD and RUNTIME_ESTABLISHES_NO_CLOSURE, all properties;
  - the capability constitution with five invariants covering CP-1 to CP-13, with five CP rules
    cited by invariants of other constitutions. One refusal, NON_EFFECTING_STAYS_PURE: a transform
    may call only transforms;
  - the governed-transformation constitution with sixteen invariants covering TR-1 to TR-25, with
    TR-3a, TR-5a and TR-15a. Four invariants of other constitutions also cite TR-1, TR-3a and
    TR-15a. All sixteen new invariants are properties checked at transformation. They read the
    checklist as the register-bearing phase and the seeds as its projected phase. No new kind:
    registers, rules and check kinds are declaration elements (`4d` §5);
  - the inspection constitution with nine invariants covering IN-1 to IN-16, with IN-6 and IN-12
    also cited by CLAIMS_GROUNDED and AUTHORITY_FROM_NORMS_ONLY. One refusal at inspection,
    UNANSWERABLE_REFUSED. `PPKC_PLATFORM_INVARIANT_V0` gains `inspection` as a `checked` value.
    A second refusal, READ_SURFACE_REACH_STATED, refuses a profile with no interaction boundary
    that leaves `read_surface.reach` at `not_applicable` (IN-15);
  - the platform-profile constitution with five invariants covering NP-1 to NP-12, with NP-7 and
    NP-9 cited by PROFILE_EXTERNAL and AMENDMENT_KEEPS_SEMANTICS. All properties. The profile
    contract's domain lists and `genesis_discharge.pending` hold free words, so nothing yet stops
    a value that defers a decision to the system (NP-12);
  - the environment-profile constitution with two invariants covering EE-1 to EE-8, with EE-1,
    EE-6 and EE-7 cited by PORTABLE and CLOSURE_FIRST, and the refusal
    PLACEMENT_WITHIN_ENVIRONMENT: a placement uses only the roles in the environment profile's
    `allows_roles`, from the new checklist item B-13;
  - two authorities, `PPAU_OWNER_V0` and `PPAU_PLATFORM_V0`, and their contract `PPKC_AUTHORITY_V0`;
  - four projection contracts, for the projections the local profile selects: canonical form,
    identity index, kind index and store index. Nothing defined `store_index` before. Its
    contract reads it as the list of every snapshot leaf by digest, which acceptance uses to
    recompute each digest from the bytes;
  - the kind vocabulary `PPKV_V0`;
  - the record field classification `PPEC_V0` and the admissibility table `PPAD_V0`;
  - fifteen kind contracts: `PPKC_KIND_CONTRACT_V0` (which checks every contract, itself
    included), and one each for invariants, constitutions, the vocabulary, platform profiles,
    environment profiles, placement, the record field classification, the admissibility table,
    projection contracts, authorities, state and storage, capability transforms, capability side
    effects and read operations. Each `provenance` field is a trace field.
- Governed environment inputs follow option A (EE-5). The environment profile declares no inputs.
  Each non-deterministic capability declares its captures, and `PPAD` names `declared_capture` as
  the one source of a captured input. Checklist item B-10 now seeds `PBCT` and `PBCS`.
- The field language gains `unique` and `listed_in`. With `either`, they turn seven semantic
  constraints into field definitions, which `DECLARATION_FITS` enforces. Three new refusals take
  three more: INVARIANT_FORM_KEPT, READ_SURFACE_REACH_STATED and PROJECTION_CONTRACT_NAMED. Planted
  defects confirm each one. INVARIANT_FORM_KEPT found two properties proven only by observation,
  CAUSE_DISTINGUISHED and AMENDMENT_NEVER_NARROWS. Both now carry structural evidence.
- Kind contracts keep no `references` list. The field definitions name the reference fields, so no
  second list can disagree with them.
- The four newest contracts cover state and storage, capability transforms, capability side effects
  and read operations. A transform's `calls` points only at transforms, so NON_EFFECTING_STAYS_PURE
  checks each call directly. A capability captures only `clock`, `random`, `region` or `tier`. The
  profile's read surface decides who may call a read operation. The field language gains `digest`,
  and `to_kind` may name a list. Sample artifacts of all four kinds pass, and six planted defects
  are refused.
- One semantic constraint remains: `touched_store_is_declared` on the side-effect contract. It
  becomes an invariant with the first side effect.
- `registry/platform-behavior/` holds the first hand-written behavior targets: placement, state and
  storage, and five read operations. Together the read operations answer the four questions of
  `5b` §10, and one of them answers about a named artifact. READ_SURFACE_SUFFICIENT is now a
  refusal that checks this, confirmed by two planted defects. The platform declares no store of its
  own yet: each store comes with the capability that needs it.
- The answer-to-capability mapping is a dossier-side rule set, `dossiers/CAPABILITY_MAP_V0.md`,
  shared by every platform checklist. It is a transformation rule, not a lane artifact (`4d` §5), so
  the platform kind codes stay closed. A store class implies no platform capability, because each
  domain declares the capabilities that write its stores (Architecture §15). Both checklists' C5
  and C8 notes now say so. `tools/implied_set.py` applies the map to a checklist and compares the
  result with a proposal. For the local platform it implies the five read operations and no
  capability, and the proposal matches. The federated answers imply two more: evidence expiry,
  because they keep evidence for five days.
- Six more kind contracts and their local artifacts: scheduling, recovery, external effects,
  evidence, budget, and change and versioning. Where two answers depend on each other, the field
  definition joins them with `either`: a restart rule exists only where attempts are recorded, and
  an effect on the outside world always runs under intent, receipt and reconcile. Planted defects
  confirm both. Every local behavior kind with an answer now has an artifact. Interaction binding
  has none, because the local platform has no interaction boundary.
- `pgc-ri2-construction` holds the first Rust: the `construct` binary. It ports
  `tools/check_lanes.py` rule for rule, reads the same YAML subset with its own reader, and depends
  only on `sha2`. `tools/parity.py` plants 30 defects and runs both readers on each, plus the clean
  genesis. All 31 reports match byte for byte (TR-24).
- `pgc-ri2-snapshot-format` holds how artifacts become a snapshot and how anyone checks one: the
  value model, the canonical form (canonical JSON, RFC 8785, refusing any word with two readings),
  the SHA-256 digest, the layout and acceptance. Its `SPECIFICATION.md` fixes each byte for byte.
  The root's digest is the snapshot's identity. The repository holds no snapshot.
- Snapshots live in `snapshots/` at the workspace's top, outside every repository. Nobody commits
  them: git keeps the lanes and the proposal, and anyone can reseal to the same identity. A proposal
  names its baseline by identity.
- `construct <proposal> --seal ../snapshots` seals the local genesis as snapshot `5664ff0a…`: 218 artifact
  leaves, the identity index, the kind index and the store index. Sealing again, or after a prose
  edit, gives the same identity. `construct --accept <dir>` recomputes every digest and refuses a
  tampered leaf, an extra file and an edited root.
- `lanes/` is now `registry/`, with one folder per lane and inside it one folder per kind, named by
  the kind's full name in capitals. The snapshot files its leaves the same way:
  `registry/platform-behavior/PLACEMENT/PBPL_LOCAL_UNSIGNED_V0.md` becomes
  `artifacts/platform/PLACEMENT/PBPL_LOCAL_UNSIGNED_V0.json`, and projections sit in
  `projections/`. Each artifact's root entry names its kind, so the genesis identity is now
  `5664ff0a…`. Acceptance still trusts only the recomputed digest, and checks each leaf's kind. The
  draft tool refuses a file filed under the wrong kind. `construct --show <snapshot> <name>` checks
  one leaf and prints it indented.
- Construction judges a change against a baseline: `--snapshots <dir>` finds the baseline by
  identity, construction accepts it first, and its admitted policy is the closure. A change lists
  only what changes; a changed artifact takes a new identity that `supersedes` the old. Construction
  now enforces AMENDMENT_KEEPS_SEMANTICS and VERSION_FOLLOWS_MEANING, refuses references to a
  superseded artifact, and refuses policy candidates after genesis. A successor snapshot keeps each
  superseded artifact as a leaf marked `superseded_by`, outside every projection.
  `tools/baseline_cases.py` runs 12 cases through construction alone, and all pass. The Python
  checker now refuses baseline proposals and stays the second reader of genesis only. The draft
  tool writes a change proposal with `--baseline <identity> <file>...`.
- The first real change ran through the dossier end to end. Checklist item C9-2 now answers
  `hash chain`: each evidence record carries the digest of the one before it, which needs no key.
  The seeds were regenerated, `PBEV_LOCAL_UNSIGNED_V1` supersedes V0 in the registry, and
  `proposals/EVIDENCE_HASH_CHAIN_LOCAL_UNSIGNED_V0.yaml` lists that one candidate against baseline
  `5664ff0a…`. Construction sealed the successor `4154a2fa…`: 222 leaves, V0 kept and marked
  `superseded_by`, and only V1 in the identity index. It is now the latest snapshot. The genesis
  proposal is frozen, and both test harnesses start from the files it lists.
- Acceptance passes over hidden files such as Finder's `.DS_Store`. No leaf path starts with `.`,
  and nothing reads a file the root does not list (SPECIFICATION.md §3.4).
- `tools/check_lanes.py` stands in for construction until the Rust construction exists. It reads
  its rules from the artifacts. For each refusal it names the condition, then the invariant whose
  `refuses_when` holds that condition. A condition with no invariant is reported as a gap. In a
  planted-defect run, it names the right invariant for every defect.
- `PPIV_DECLARATION_FITS_V0` closed the one gap that run found: a declaration value that misfits
  its kind contract. It cites MB-11 and AI-5, because Machine Block §16 gives the condition no
  number of its own.
- `PPEC_V0` lists every field of the determination record and gives each one class. It adds two
  determinative fields the architecture lacked: `captured_inputs` (EV-18) and, for execution only,
  `path` (EV-1). Architecture §10 now shows both.
- `PPAD_V0` names the allowed sources for four roles. Policy supplies every rule. A rule parameter
  comes from policy or governed state. The requester supplies only proposal content. A captured
  input comes only from an environment input the environment profile declares. Evidence and
  observational content fill no role.
- The profile's `refers_to` now uses the kind names `record_field_classification` and
  `admissibility_table`, so each thing has one name.
- The checker drops each refused artifact from its index and checks again, so a refusal spreads
  to every artifact that refers to it. A reference inside an `either` now reports a resolution
  finding instead of a shape finding.
- Both checklists list `PPKC`, `PPPJ` and `PPAU` under A-2. Their seeds are regenerated.
- The architecture records a seventh open decision: the domain family leaves out `DBCS`, although
  §14 and §15 give each domain one.

### Next — what slice 1 still needs

Architecture §5 and §6 define slice 1: both platform lanes to a sealed genesis, admission and
refusal of planted defects, and acceptance against the claimed profile. Work against a baseline
went past slice 1. In order:

1. **Done: each planted defect names its invariant.** Each parity case names the file it plants
   and the invariant that must refuse it. `tools/parity.py` fails a case whose report refuses the
   file under any other invariant. A closure failure now names the invariant behind each reason,
   in both readers. All 31 cases name the right invariant.
2. **Done: acceptance against the claimed profile.** Acceptance checks that each selected
   projection is a leaf, and performs each `genesis_discharge` check: it recomputes integrity, and
   it runs the composition rules again over the leaves with the snapshot's own policy. It refuses
   a discharge it cannot perform, and reports `externality` as pending. `tools/acceptance_cases.py`
   forges snapshots whose digests all agree and checks each refusal. Both snapshots on disk pass.
3. **Done: construction records.** With `--evidence`, construction writes one determination
   record per proposal, in the shape `PPCN_EVIDENCE_V0` defines, with the proposal's digest as
   `subject_ref`. A refusal record marks the violated invariants and names each refused artifact,
   so one record per proposal covers §6. Every parity case checks its record. `evidence/` holds
   the records for the genesis and its successor. Records carry no hash chain yet: the chain
   arrives in slice 2, when the platform runs under the snapshot in force.
4. **Readability review and acceptance by a person.** Slice 1's first acceptance test (§5).
   `doc/REVIEW_SLICE_1.md` lists every item with one question and a box to tick. The architect's
   ticks are the acceptance. No artifact is accepted yet.
5. **Moved to slice 2 by decision: through transformation.** People wrote both platform lanes by
   hand. Slice 2 starts by building the generator against them and declaring the gates
   (Architecture §5 and §7).
6. **Close.** One squashed commit of `dev/1` onto `main` in each repository, tagged `slice-1`.

### Later than slice 1
- Finish the records. A change's record should name its baseline snapshot as `governing_ref`, but
  `PPCN_EVIDENCE_V0` types that field as an identity, so the fix waits for the policy-change gate.
  Write an acceptance record too. Record each gap condition. Chain the records in slice 2.
- Teach `tools/implied_set.py` to judge a change against the latest snapshot plus the change.
- Design the gate for policy change after genesis.
- Start `pgc-ri2-conformance`, move the cases there, and retire `tools/check_lanes.py`.
- Capabilities and their components (the local platform needs none; the federated answers imply
  two), then execution and evidence of runs in slice 2.
- Turn `touched_store_is_declared` into an invariant with the first side effect, and test a
  baseline artifact that names something being superseded once behavior artifacts refer to each
  other.
- Contracts for the four federated projections: execution plan, boundary table, read surface and
  closure table.
- Close the profile contract's free-word fields (NP-12).
- The 2026-11-16 items still standing: the `why` field on policy answers, and the shared catalog
  (P23).

## SOTU Handoff — 2026-11-16 · the start

### Decisions
- RI-2 starts with the human side. People define the platform in readable artifacts, and we build
  the machine side to read them. Rust is the default language, and WebAssembly components are the
  default form of capability code.
- `doc/RI-2_ARCHITECTURE_DISCUSSION.md` holds the architecture: six principles, the four-lane spine,
  the determination contract, four-letter kind codes (`PP`, `PB`, `DP`, `DB`), the Merkle snapshot,
  three slices, the open decisions and the parking lot.
- A dossier is the set of documents that fully defines what a system requires. The designer owns one
  document per platform: a checklist. A machine writes two seeds from it, one per platform lane.
  Nobody edits a seed.
- Nobody chooses capabilities, read operations, or the platform's constitutions and invariants. The
  machine selects them from a checklist's answers. Every invariant of the standard applies (`6a` §4).
- The platform kind codes are closed. A concept earns its own kind only through a separate owner, a
  separate rhythm of change, or reuse. The trust root and read policy are sections of `PPNP`.
- Configuration items feed no kind. The machine writes them to a separate deployment file, outside
  the snapshot.
- The hand-written lane artifacts `PPNP`, `PPEP` and `PBPL` passed the readability review. The
  generator must produce their format.
- Two parties accept a profile change: the platform architect and a domain-side party. While one
  person holds both roles, a profile records that a second person still has to accept it.

### State
- All development happens in `pgc-ri2-transformation`. `.github` holds only what applies to every
  repository, and is empty for now.
- `dossiers/local-unsigned/` is slice 1's dossier: one machine, no signing key, evidence kept on the
  machine. Its checklist has 59 items. One is undecided: A-2 waits on the domain policy codes.
- `dossiers/signed-federated/` answers the same 59 items for a signed federated platform.
- `tools/checklist_seeds.py` writes each dossier's seeds into its `seeds/` folder, using only the
  Python standard library. It writes configuration items to a separate deployment file, outside the
  snapshot. It refuses a `one` item with two answers, a `requires` that names a missing item, and an
  item that feeds two lanes.

### Next
1. Write the platform constitutions (`PPCN`) and invariants (`PPIV`), starting with what
   construction checks at genesis.
2. Declare the mapping from answers to capabilities, and the gate declarations, as kinds, so neither
   becomes code.
3. Require a `why` field on every policy answer, so the checklist keeps its reasons. A generator can
   copy a reason, but it cannot invent one.
4. Hand-write the remaining platform behavior targets, then build the generator for both platform
   lanes against the accepted format.
5. Parked until the first happy-path run, and needed before anyone writes a new checklist: a shared
   catalog, `dossiers/CATALOG_PLATFORM_V0.md`, holding the items, their answers and the coherence
   rules. Each checklist names the catalog version it answers. The rules live in the catalog, not
   in the checklists (parking lot item P23).
