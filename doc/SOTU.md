# SOTU Handoff — RI-2

Newest entry first. Read it before you start work, and update it before you stop. Entries before
instance 2 live in the history of this repository, at the tag `instance-2`.

## SOTU Handoff — 2026-11-26 · Events with one operation, removal, rebase and the release tag

### What changed
- **The single-operation generator announces events.** It writes one DBEV per O-4 event and an
  `announces` line in the workflow. It refuses an event that carries states, because such a domain
  keeps none. The runtime now announces an event that carries nothing in a run with no record
  store. The regression gives a copy of Collatz an event, and every run's record names it.
- **A change request may remove an artifact.**
  - A proposal against a baseline may list `removes`. Construction drops each identity from the
    baseline and judges the whole package again.
  - Construction refuses a removal the baseline lacks, a platform artifact, one the change also
    proposes, and one that something still names.
  - The build removes each artifact the ledger no longer implies, and deletes its registry file.
  - `draft_proposal.py --removes` writes the list.
  - The regression removes an event in a change request 2 on crypto_wallet. The chain of three
    releases verifies.
- **`ledger.py rebase`** points a change request at its rebuilt predecessor release after a platform
  change. It rewrites only the header line. The build's refusal names it.
- **`tools/release/tag.py`** prints the signed tag command that publishes a release's identity
  (RP11). The owner runs it.
- **`tools/tests/answer.py`** changes one answer of a test copy of a ledger, or writes a diff, and
  confirms it in the copy's log.
- **The owner decisions close on KISS defaults** (ROADMAP §3, §4, §6, §8):
  - policy and behavior seal separately;
  - each domain keeps its own chain;
  - the case requests, input sets and planted defects stay authored;
  - a domain's package carries no platform prose.

### Gate
- scratch: 205 of 205.
- The four measures:
  - 13 of 13 laws have a planted defect;
  - 372 of 372 planted defects are refused;
  - 43 of 43 removed rules are noticed;
  - no unplanned escape.
- Genesis `32129a78…`.

### Open
- `signed_federated` waits on seven answers from its designer.
- The independent conformance checker, `pgc-ri2-conformance`.
- Standard revision `v2`.

## SOTU Handoff — 2026-11-26 · The runtime checks identities and links before every commit

### What changed
- **The runtime refuses a commit that breaks a declared identity or link.** Before this, only the
  generated module enforced them.
  - **Identity:** an object type identified by fields admits no two records with one identity,
    within one owner. It compares them exactly, or ignoring case and repeated spaces, as `same_when`
    says.
  - **Links:** each record at the `to` end of a one to many link holds one link. In a one to one
    link, so does each record at the `from` end.
  - Each refusal names the type and its fields, never a value.
- **The object type declares `same_when`.** `PPKC_OBJECT_TYPE` gains the field. The model generator
  and the model view write it only when it is not `exactly`.
- **Two planted modules now fail at the runtime itself:** book_library's
  `PLANTED_SKIPPED_SAMENESS_CHECK` and crypto_wallet's `PLANTED_SECOND_WALLET`. Each `fails_with`
  names the runtime's refusal.
- **Two new runtime unit tests:** 31 of 31 pass.
- **CR_1_DIFF_WALLET's baseline is rewritten** to the new head of the first release, `49901ba8…`,
  as each platform change requires.

### Gate
- scratch: 194 of 194.
- The four measures:
  - 13 of 13 laws have a planted defect;
  - 372 of 372 planted defects are refused;
  - 43 of 43 removed rules are noticed;
  - no unplanned escape.
- Genesis `32129a78…`.

### Open
- The single-operation generator still refuses O-4.
- A change request may not remove an artifact.
- Each platform change still forces every change request's baseline line to be rewritten.

## SOTU Handoff — 2026-11-26 · P5: crypto_wallet's two releases, and the release chain

### What changed
- **crypto_wallet replaces webmail CR_1 as P5's first change request.** It takes its requirements
  from the earlier blockchain domain, read only. Its scope fits a wallet service, not a chain.
  - **CR_0:** participants. A person registers, and the operator accepts or rejects them. 20 run cases.
  - **CR_1:** wallets. An accepted participant creates one wallet at the address their public key
    gives. 30 run cases, the first 20 included.
- **A change request builds on its predecessor release.**
  - `ledger.py apply` writes `CR_1_FULL_…` from `CR_0_FULL_…` and `CR_1_DIFF_WALLET.md`.
  - `build.py --change <diff> --predecessor <release>` seals each lane against the snapshot before it.
  - Each proposal lists only the artifacts that changed: 4 in policy, 10 in behavior, 6 in bindings.
- **The release chain holds.** A later release names its predecessor and the predecessor's head.
  - The verifier works out `changed` from the two heads.
  - It verifies the predecessor beside it, so altering a past release breaks every later one.
  - A release carries its requirements as they stood at its change request.
- **Each system has one head.** Construction keeps one successor of each snapshot in a domain's
  chain, in `snapshots/successors/`, and refuses a second.
- **The address comes from a transform a developer wrote.**
  - O-1 gains `works_out` and `ends … goes on`.
  - The intent declares `works_out`, and law K1 admits an input the computation reads.
  - The address is 40 hexadecimal digits without `0x`. The canonical form refuses `0x…`, which some
    readers take as a number.
- **Other template growth:**
  - `finds … in`, for a record the operation does not change;
  - `refuses` may name a one to one link;
  - a restated case names its change request with `cr`.
- **Four fixes found on the way:**
  - The content check matches whole words, and skips the run's own outcome and result class.
  - A record that keeps its lifecycle in a field stays when it reaches a final state.
  - The ledger refuses a `matches` pattern outside the subset.
  - The case generator fills `when_empty` values before it checks the rules, as the runtime does.

### Gate
- scratch: 194 of 194. The build-defect check first failed on a stale anchor. After the fix it was
  rerun on its own: 6 of 6.
- The four measures:
  - 13 of 13 laws have a planted defect;
  - 366 of 366 planted defects are refused;
  - 43 of 43 removed rules are noticed;
  - no unplanned escape.
- Genesis `d51ff58d…`.

### Open
- **The runtime's own checks.** It enforces neither an identity of several fields nor a one to one
  link. Only the generated module does, and `PLANTED_SECOND_WALLET` passes the runtime.
- **Removal.** A change request may not remove an artifact.
- **Platform changes.** Each one re-identifies the genesis, and a change request's baseline line
  must then be rewritten.
- **Change requests in a shared store.** While one is being drafted, build it in a scratch store.
  The live store refuses a second draft as a second head.
- **Live mode.** The first `--live` run sees `snapshots/successors/` as one new folder.

## SOTU Handoff — 2026-11-26 · The breadth test passes: book_library

### What changed
- **book_library builds from its ledger.** It is a library catalog of works, books and copies, with
  ten operations. Every side effect is generated, and no developer writes a component. 40 of 40 run
  cases pass, the domain is complete on all three measures, and its release package passes the 16
  release cases. `doc/BREADTH_TEST_PLAN.md` §7 gives the verdict and its evidence.
- **The domain template grows by four fields.**
  - C-1 `same_when`
  - O-1 `finds`, `filters` and `shows`
  - O-1 `refuses` may name a state's identity.
  - O-4 names each event once, and `carries` lists C-1 states.
  - Each ledger copies the new field lines. Collatz, address_book and webmail regenerate their
    models, intents, modules and run cases byte for byte.
- **The generators close six gaps:**
  - records with no owner;
  - a create of several records and their links;
  - a read that shows linked records;
  - a filtered query;
  - a lifecycle state kept in a field;
  - events.
- **The platform fixes a latent defect.** The event kind referred to its workflow, which the
  category rule (GO-5) forbids. The workflow now names its events in `announces`.
- **The execution record gains `announced`.** The evidence constitution and the record field
  classification both declare it. A run names each event it announced, with the records the event
  carries. Run cases check the events in `announces`.
- **A domain with no accounts gets a named trail.** Its request log names each caller by the digest
  of their name.
- **`as` names each record a request creates.** A later request writes `@name.<type>` for it.
- **Ledger cases take lookalikes** (`finding: null`). book_library plants 13 ledger defects, 6
  lookalikes and 3 module defects.

### Gate
- scratch: 171 of 171.
- The four measures:
  - 13 of 13 laws have a planted defect;
  - 322 of 322 planted defects are refused;
  - 34 of 34 removed rules are noticed;
  - no unplanned escape.
- Genesis `df14f43e…`.

### Open
- The runtime's check before each commit knows only single-field uniqueness, not an identity of
  several fields or `same_when`.
- The content check matches a caller's name inside a field name.
- The single-operation generator still refuses O-4.
- The owner accepts the book_library answers as they stand.

## SOTU Handoff — 2026-11-25 · 31 lookalikes; P6 runtime attestations; RP12 public copies

### What changed
- **Lookalikes cover 31 of 34 conditions.** Both readers admit each one. The last three have no
  permitted variant, because the requirement allows exactly one configuration:
  - one vocabulary the profile names;
  - one profile authority;
  - one contract per projection, from a closed list.
- **Two lookalikes first failed on their own fixtures.** A projection name lies outside the closed
  list, and a `supersedes` must name an artifact that exists. The projection one is gone. The
  supersession one now plants its predecessor. The EN-3 and EN-4 rows stay pending: a lookalike
  samples the permitted side, and a proof needs the independent conformance checker.
- **P6: each package attests its runtime.** `attestations/<runtime digest>.json` names the head, the
  run record and its result. The verifier's sixth check requires at least one, and checks each
  against its record.
- **RP12: `tools/release/public_copy.py` withholds the decision logs.** The copy keeps
  `release.json`, and so the release identity, and lists the withheld paths in `withheld.json`. The
  verifier accepts an absent member only when that file names it, and only under `requirements/`. A
  trace from a public copy names each question, with the confirmation withheld.
- **The release cases grow to 16.** The new cases cover the attestation, a false attestation, a
  public copy, and two forged public copies.
- **The twelve address_book outcomes without a run case are dropped.** address_book is a frozen test
  domain.

### Gate
- scratch: 154 of 154.
- The four measures: 13 of 13 laws, 284 of 284 planted defects refused, 16 of 16 removed rules
  noticed, and no unplanned escape.
- Genesis `fffee9e4…`. Bindings: Collatz `54e276c6 03a20357 9ecfb86e …`, address_book `…`, webmail `…`.

### Open
- RP11, a signed tag that publishes each release identity.
- P5 needs a first change request: what webmail CR_1 should do.
- Decisions: whether policy and behavior seal together; whether platform prose goes in the
  package; a structured `given` in O-5.

## SOTU Handoff — 2026-11-25 · P4: the trace; no-effects platforms; planted modules in the package; 20 lookalikes

### What changed
- **A platform with no external effects builds.** When C6-1 chooses `none`, the lane map writes
  `effects: none`. The map gains one rule form, `when` with `then` and `otherwise`.
- **The build leaves out each door and read that no answer implies.** It does so at stage 3, from
  the capability map, and the rest must then match the map. `PLATFORM_BUILD_CASES.json` builds a
  platform with no effects, and its genesis leaves out both mail doors.
- **The C6-1 rule changes.** It now refuses `none` only beside another option.
- **A package carries its planted modules.** Each module a run case plants sits in
  `verification/planted/`. The Collatz package reruns all 24 cases from an empty folder.
- **P4: `inspect --release <package> --trace <identity>`.** It follows an artifact of the head to
  each ledger question behind it, and shows who confirmed the answer and the designer's words. The
  release cases trace every domain artifact: 33 of 33 for webmail and 14 of 14 for Collatz.
- **The domain constitution carries provenance.** It names one answer per O-2 rule, as the decision
  log confirms them. Its kind contract gains the field.
- **Lookalikes for EN-3.** Eleven more are admitted by both readers, covering 20 of 34 conditions.
  One planted transform first failed for its own reason: YAML read its all-zero digest as the number
  0. It now carries a real digest.
- The roadmap's stale drift line is gone.

### Gate
- scratch: 152 of 154. The two seed checks compare with git, and pass once the new C6-1 rule's seeds
  are committed.
- The four measures: 13 of 13 laws, 264 of 264 planted defects refused, 16 of 16 removed rules
  noticed, and no unplanned escape.
- Genesis `f553698b…`. Bindings: Collatz `a0249bd4 aa1aba9e fad9b54e …`, address_book `…`, webmail `…`.

### Open
- Lookalikes for 14 more conditions. Most concern authorities, supersession and governing
  relations.
- P5 needs a first change request: what webmail CR_1 should do.

## SOTU Handoff — 2026-11-25 · P3: the release package and its verifier

### What changed
- **The build packages a domain.** `build.py domain … --package <dir>` adds stage 8. It writes
  `<dir>/<release identity>/`, holding:
  - the chain of seals back to the genesis;
  - the dossier and the ledger template;
  - the run cases and the derivation record;
  - the reading views;
  - the record of each seal, component check and run.
- **`tools/release/package.py` builds the package from named inputs.** The build hands it each
  record it caused. Each seal now keeps the record that construction prints.
- **`release.json` lists every member by digest.** An evidence member is named and digested by its
  determinative part, so two builds give the same release identity (RP6).
- **`inspect --release <package>` verifies a package.** It checks, in order: identity, members,
  totality, snapshots and their chain, and `changed`. It refuses at the first failure and writes
  nothing.
- **Dot files are no members.** Finder had left `.DS_Store` files in the live snapshot folders. The
  builder skips them, and the verifier ignores them, as acceptance does.
- **`tools/tests/release_cases.py`:**
  - the webmail package verifies and runs all 19 cases from an empty folder;
  - seven forged copies are each refused under the check they plant for;
  - a copy that changes only a record's observational part still verifies.
- Runbook §8e shows how to release a domain. `doc/RELEASE_PACKAGE.md` describes the package as
  built.

### Gate
- scratch: 152 of 152, with the release package, its ten cases, and a second build that reproduces
  its identity.
- Webmail release `116580c9…` on binding `20e9a72e…` and genesis `57000835…`.

### Open
- A run case that plants a defective module needs that module beside the package, so Collatz and
  address_book rerun only partly from their packages.
- A platform's own release waits for P5, the release chain.
- `CLAUDE.md` lists the tool roles without `build/` and `release/`. That file is the owner's.

## SOTU Handoff — 2026-11-25 · Refactor: the doors declare their requests, platform ledger rules, lookalikes

### What changed
- **Each door to an outside system declares the requests it answers.** `PBCS_OBSERVE_EXTERNAL`
  declares `list` and `open`, and `PBCS_MUTATE_EXTERNAL` declares `mark` and `send`. Each request
  names its blocks, whether it repeats safely, and its request and output fields.
- **The domain generators read the doors from the sealed genesis.** `ledger.ASKS` and the
  generators' tables of blocks and successes are gone. `generate_modules.py` now takes the
  inspector and the baseline.
- **Construction refuses a side effect that asks what no door it imports declares.** Webmail's new
  behavior defects plant two such side effects.
- **The kind contract of kind contracts declares the field language,** the 16 value types a field
  may hold. `refusal_coverage.py` checks that the checker implements exactly those.
- **No platform prose names what its block lacks.** The reading-view comparison now finds 0 of 82.
- **The platform refusals are sorted.** Of the 48 refusing parity cases, 27 plant in shared
  artifacts that people write, and 13 are defects of form that the lane map rules out. Of the 8 an
  answer can produce, the lane map already rules out 4. Four new `when` rules on the platform
  template rule out the rest (A-11, C1-1, C6-1, C6-2). A planted breach of each is refused.
- **C6-1's option `none` cannot build.** The lane map always writes an `effects` mapping. The C6-1
  rule now refuses `none` at the ledger.
- **Lookalikes start to prove EN-3.** A lookalike changes what a condition reads and stays within
  its requirement. Parity holds 9, and both readers admit each one. An admitted case with steps used
  to fail parity, and now passes.

### Gate
- scratch: 147 of 149. The two seed checks compare with git, and pass once the new seeds are committed.
- The four measures: 13 of 13 laws, 230 of 230 planted defects refused, 16 of 16 removed rules
  noticed, and no unplanned escape.
- Genesis `57000835…`. Bindings: Collatz `2f4a8646 b5a1889e 20e9a72e …`, address_book `…`, webmail `…`.
- `snapshots/` holds only these ten: the genesis, and each domain's policy, behavior and binding
  seals. Each passes acceptance. The 34 older snapshots are deleted.

### Open
- Lookalikes for the other 25 conditions (EN-3, EN-4).
- Approve or amend the P3 design (`doc/RELEASE_PACKAGE.md`).
- Decide whether the lane map should write `effects: none`, so C6-1 `none` can build.

## SOTU Handoff — 2026-11-25 · Refactor: generators refuse, eight rows proved, reading views

### What changed
- **A generator that stops on its own defect refuses in one sentence.** The sentence names the
  tool and clears the ledger, and the tool exits 3. The build counts it as a generator cause.
- **Three prose rules became structured O-1 answers.** A link's change says `link: adds` or
  `link: ends`. In a stateful domain, `thing` names a C-1 state, a C-4 link or a C-5 record.
  `refuses` maps a refusal outcome to the C-1 field it reports. The address_book ledger moved to
  them with confirmed decisions, and its modules regenerate byte for byte.
- **A planted case builds a domain on a genesis its store does not hold.** The build names the
  baseline as the cause.
- **The eight pending `by_construction` rows are proved:** AI-3, CA-1, DP-5, EV-7, EV-15, GS-9,
  IB-15 and TR-3a. Construction cases grow from 6 to 12, and parity cases from 41 to 49.
- **`refusal_coverage.py` proves TR-3a.** Every condition a row refuses under has a planted defect,
  and every condition the checker reports has a row. It found two conditions with no row. MB-7 now
  refuses under `envelope_value_misfits_definition`, and MB-4 under `block_part_missing_or_unlisted`.
- **`reading_views.py` writes a view of each artifact from its machine block** into the gitignored
  `views/`. `--compare` finds two platform artifacts whose prose says more than their block:
  `PBCS_OBSERVE_EXTERNAL` (the mail asks `list` and `open`) and `PPKC_KIND_CONTRACT` (value types
  its block never uses). The regression pins that count.
- **`doc/RELEASE_PACKAGE.md` designs P3:** the package's layout, its root, the builder and the
  verifier. It waits for the owner's approval before any code.
- Every system was rebuilt on genesis `d136f5e1…`.

### Gate
- scratch: 146 of 146.
- The four measures: 13 of 13 laws, 213 of 213 planted defects refused, 16 of 16 removed rules
  noticed, and no unplanned escape.
- Genesis `d136f5e1…`. Bindings: Collatz `39f6de22…`, address_book `40a4904f…`, webmail
  `f9f04688…`.

### Open
- Approve or amend the P3 design, then build the builder, the verifier and their tests.
- Decide whether to move the two drifting prose passages into their blocks or retire them.

## SOTU Handoff — 2026-11-25 · Webmail starts again as a Gmail client

### What changed
- **The contacts domain is frozen as `address_book`.** Its folder, namespace, public names and files
  were renamed. Its ledger records each changed answer as an owner-confirmed decision. It is a
  regression-only test domain beside Collatz, and keeps its planted defects.
- **The platform reaches an outside system** (platform ledger C6-1, B-6 and the new C6-3 to C6-6):
  - an effect may read the outside as well as change it, and reach local places and mail servers;
  - credentials live in a local secrets file, `state/<domain>/<place>.secrets`;
  - evidence holds identifiers and outcomes only;
  - run cases reach a stand-in, and a call ends after 30 seconds.
- **Two doors.** `PBCS_OBSERVE_EXTERNAL` is new: it asks the bound place one question.
  `PBCS_MUTATE_EXTERNAL` gains `unchanged` and `unknown`. An `unknown` change gets no receipt, and
  the runtime reconciles it at the next start.
- **`pgc-ri2-mail`** holds the IMAP and SMTP client, over TLS (`rustls`), and a stand-in mail
  server. The `stand-in` binary serves one for an offline demo.
- **The domain template asks C-6**: which outside system an operation reaches, what it asks, and how
  each answer ends. The generators write the side effect, its contract, its module and its run cases
  from it. A run case's mailbox names what the stand-in holds before and after.
- **Webmail CR_0** lists the inbox, opens a message, marks it read, unread, flagged or unflagged,
  and sends plain text. It covers the old CR_1 and CR_2. Opening a message leaves it unread. The web
  page asks for the name, Gmail address and app password at first start, and writes the secrets
  file, readable by its owner alone.
- **Construction lists an intent's inputs in sorted order**, so acceptance derives the same
  execution plan from the canonical leaves (D32). Collatz and address_book had sorted inputs by
  chance.
- A platform door whose artifact binds a stale module digest now stops the build at stage 4.

### Gate
- scratch: 139 of 139 after the commit.
- The four measures: 13 of 13 laws, 198 of 198 planted defects refused, 16 of 16 removed rules
  noticed, and no unplanned escape.
- Webmail: 19 of 19 run cases against the stand-in, four component checks admitted, complete on all
  three measures. No execution record holds message content.
- A live probe reached Gmail over TLS: a wrong password ends in `mailbox_refused_the_password`.
- Genesis `7d1b3492…`. Bindings: Collatz `823d482e…`, address_book `bad06260…`, webmail
  `f9e8eb9b…`.

### Open
- The owner reviewed the KISS answers and ran the Gmail smoke test: the client reads, sends and
  flags messages in a real Gmail account, and no live record holds the address or the name.
- Gmail takes only a 16-letter app password. The setup page refuses any other password and says
  where to make one. When the inbox cannot be listed, the page offers "Set up again", which deletes
  the secrets file.
- The old contacts domain's three snapshots (`3755d660…`, `c8a7a1c0…`, `9c2960ae…`) are deleted,
  so one snapshot carries the proposal name `WEBMAIL_BINDING`. The runbook still picks it by the
  baseline its committed proposal names.
- A send's intent, in `state/platform/intents_and_receipts`, holds its addresses, subject and text,
  as an outbox would. It never reaches `evidence/`.

### Next session should start with
The owner's next webmail slice.

## SOTU Handoff — 2026-11-25 · Refactor sweep: renames, P1, P2, K6 and the construction proofs

### What changed
- **Each constitution takes its document's name** (`ROADMAP.md` §7). Thirteen were renamed, such as
  `PPCN_IDENTITY_AND_ADDRESSING`. The census now refuses a constitution whose name differs from its
  document's.
- **P1: the snapshot holds every module.**
  - Construction takes `--modules <dir>` when it seals. It keeps each module a binding names as a
    component leaf, and refuses one whose bytes differ from the digest.
  - Acceptance checks that every bound component has its leaf.
  - The runtime loads modules only from those leaves. `run`, `run-cases` and `serve` take no
    `--modules`, and refuse any flag they do not know.
- **P2: the runtime refuses a snapshot it cannot honor.** When it opens a snapshot, it reads every
  component leaf's imports, and refuses before running when one asks for an import the host lacks.
  A runtime unit test plants an unknown import.
- **K6 has its planted defect.** `PLANTED_HALF_A_CHANGE.json` fails `remove_contact` after it ends
  the contact's memberships. The run commits neither change. All 13 laws now have a planted defect.
- **Construction proves 14 more rows by test.** `tools/tests/construction_cases.py` covers:
  - the same proposal twice: the same snapshot, byte for byte;
  - a full evidence folder, shuffled candidates and moved files: the same result;
  - acceptance right after sealing;
  - a closure failure and a rule refusal: two different consequences.

  Construction now sorts the closure it records, so the order of a proposal changes no decision.
- **Acceptance derives each projection again**, and refuses an edited one even when every digest
  was recomputed. An acceptance case proves PJ-8 and PJ-9. Eight rows still name a test to write.

### Gate
- `regression.sh --clean` twice: 261 of 261 on the second run, which regenerated every file
  unchanged. The count fell because acceptance now checks every component leaf, and replaces the
  per-module store checks.
- scratch: 122 of 122. `--live`: 123 of 123.
- The four measures: 13 of 13 laws, 198 of 198 planted defects refused, 10 of 10 removed rules
  noticed, and no unplanned escape.
- Genesis `0b4a1995…`.
- Collatz: policy `1376f78b…`, behavior `56de1267…`, binding `7aa318eb…`.
- Webmail: policy `3755d660…`, behavior `c8a7a1c0…`, binding `9c2960ae…`.

### Next session should start with
CR_1, with the owner's new ideas. P3, the release package, is the next refactor stage.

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
- `regression.sh --clean`: 274 of 274 after the commit. Before it, the second clean run regenerated
  every file unchanged.
- Genesis `3a195bae…`.
- Collatz: policy `db2f6c8f…`, behavior `0638b0e7…`, binding `5a7278ce…`.
- Webmail: policy `a0324038…`, behavior `206c0e4a…`, binding `b080e963…`.

### Next session should start with
CR_1, with the owner's new ideas. The constitution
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
