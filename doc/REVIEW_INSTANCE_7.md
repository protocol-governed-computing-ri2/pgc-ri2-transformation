# Instance 7 review · Slice 1 · 16 December 2026

**Hold federation integration.** Keep the native state steps, the sealed artifact chain and the single-store commit. A member relying on verification today can accept a missing address, an event can carry an email, and two callers can both commit under one request identity. The suite does not yet establish the eight-workflow claim.

## Fix these three things first

1. **Make contacts safe to call.** Validate typed input, enforce one reservation across both email fields, evaluate guards on every applicable path and return only declared results. Require the member's trusted identity before enabling federation. Add the negative cases in F1–F4.
2. **Make the commit authoritative.** Check the request binding in the transaction that writes it. Commit a recoverable result, event and evidence together. Rebuild views from the latest committed revision. Exercise races, failures and restart before adding delivery.
3. **Prove the release and workflow model.** Bind readiness to an authorized successor. Demonstrate repeated creates with rollback, a real type read and a retirement through construction. Make those tests and the actual defect counts release criteria.

## Evidence and scope

Reviewed dev/7 at transformation cb41ccb, platforms 6a1f6bb, construction eee7d5e, snapshot 4ea26d1, execution ccaf7ef, conformance 9068a05 and .github 0c3e382. The rule references below are to the local designs, platform contracts, slice plan and CR_0. This is a reference implementation review, not certification against an external standard.

Ran `bash pgc-ri2-conformance/conform.sh --clean` twice from the workspace root. **23/24 both times**, 44 s and 45 s. Both execution builds succeeded. Nine mail tests could not open local sockets in this sandbox (`execution/crates/mail/src/tests.rs:18`, OS error 1). Three mail tests passed. Separately, `cargo test --release --workspace --exclude pgc-ri2-mail` in execution passed 4 host and 46 runtime tests. The two fully green runs required by checkpoint 3 remain unverified. Original data, evidence and snapshots were restored after testing.

- Both genesis seals and proposal checks passed. The two local snapshot trees compared byte for byte equal. Both runs gave local genesis `b2b35f87b8022a4a2c2094711849712d31352946e74e7bc25fd87418890eedb5`, signed genesis `e6668ec01a20d390fd163a846a6e5b6c4ed11906b9d96550a8ce1d2a43808bed` and behavior `dc81108139af082b8b4e284fcf428c39b796b2c60be85696947a328ea0256ced`. The inspector verified the first release package, 194 members and five snapshots.
- CR_0 had zero problems and six notices. All 26 run cases, seven build cases, 11 directly executed state cases and 14 scenario steps passed. The scenario reached six operations and eight of 14 outcomes. TEST_CR_1 migrated five contacts. The generated-file comparison passed twice. The printed measures were 4/47, 7/7, 10/10 and zero unplanned escapes. See F13 before relying on them.
- Additional probes used isolated copies and synthetic contacts. For CLI reproductions use execution's `target/release/ready SNAP --data DATA`, then `target/release/run SNAP contacts.OP --caller NAME --data DATA --evidence EVIDENCE --fuel 1000000 [--request ID] field=value ...`. SNAP is `snapshots/local_unsigned.0/web_contacts/releases/0/behavior`. Start each example with fresh data unless specified. Register with first_name=Test, current_email set to the caller and web_wallet omitted unless specified. Contact IDs start at 1.

Paths omit the common `pgc-ri2-` prefix. R means `execution/crates/runtime/src/lib.rs`, Store means its sibling `records.rs`, CLI its sibling `main.rs`, G means `transformation/tools/lanes/ledger_to_behavior.py`, and W means `platforms/registry/platform-policy/KIND_CONTRACT/PPKC_WORKFLOW.md`. CR means `conformance/web_contacts/dossier/change_requests/cr_0/CR_0_REQUEST_WEB_CONTACTS.md`.

## Findings in priority order

### Blocks a guarantee

**F1 · Verify matches an absent address and discloses an ID. Confirmed.** CR:646–659, G:306–310, R:1511–1517, 1450–1467, CLI:76–79. Register one person. As `member domain` call verify with no current_email, empty text or spaces. Each returned `person_verified` with `[{id: 1, record: {}}]`. An unknown nonempty address returned the same outcome with an empty list. RN-25 intentionally uses that outcome for a negative answer. The bug is the positive row for missing input and the identifier even on valid matches. The generator drops `when_none_given: lists nothing` and the registered-state filter. Runtime treats blank as a wildcard. Q4.23 permits only a registration answer. Enforce the filter policy and expose a boolean. Test missing, blank, unknown, registered and forgotten addresses with exact responses.

**F2 · Arbitrary text reaches the permanent event trail through a boolean. Confirmed.** R:1518–1523, 1149–1158, Store:614–624. Register `probe@example.org` with `web_wallet=probe@example.org`. The accepted contact and `log[-1].announced[0].carries[0].fields.web_wallet` both contained the address. The execution evidence for that run held digests and a record reference, with no literal address. The conversion leaves invalid strings unchanged. Required-field checking accepts them. This breaks Q4.7, Q6.14 and design 3b §§3.2, 6.2. Reject invalid values before rules run and check stored and carried values against their sealed types. Check event values as well as field names.

**F3 · An email change can take another contact's permanent address. Confirmed.** R:1419–1421, 1481–1484, Store:600–607, 651–665. Register A at person@example.org, move A to second@example.org, register B at third@example.org, then have B change contact 2 to PERSON@example.org. It succeeds. The old address is still A's key. Each field has its own uniqueness set and an update supplies only current_email. Q4.21 and Q5.1 require checking both. Declare one shared reservation across the fields, compare normalized values across different records at commit and test both directions under contention.

**F4 · Step data bypasses the declared public result. Confirmed for current fields, suspected for future private values.** R:1489, CLI:76–79, `execution/crates/http/src/main.rs:547–548`. Change contact 1's email. Its egress `DBTE_CHANGE_CONTACT_EMAIL.yaml:18` declares an empty normalization list, yet the CLI prints the entire updated contact. The update branch copies the full stored row. A populated KYC or wallet field would travel with it. The web page instead looks for a component, which a native state step lacks. Design 3d §4 requires one declared result. Return an explicit egress value to both clients. Test with a populated hidden field and assert the complete result. Separately R:1027–1032 copies full rows to contacts.json. Q6.12 authorizes a local database view, so restrict its readers and specify its fields before sensitive data arrives.

**F5 · Two different requests can commit under the same identity. Confirmed with controlled scheduling.** R:1544–1563, 1375–1378, 1321–1332. In a temporary build, added a pause immediately before authorization after the identity lookup. Start registration A with `--request same`, pause, commit registration B with that ID in the stock binary, then resume A. Both succeeded with IDs 1 and 2. Retrying B was refused. A opened its working store after B committed, so its revision was current and its insert replaced B's binding. D107 and design 3b §8 require one winner. Use the same opened store for identity lookup and mutation, or conditionally insert and resolve the winner under the commit lock. SW-06 is sequential.

**F6 · Failure and commit can report opposite facts. Confirmed.** R:844–855, 1278, 1339–1351, 1959–1975, Store:201–208. Use a separate ready store for each probe.

- Create a directory named `DATA/web_contacts/records.next` before registering. No contact commits, yet the CLI returns a provisional ID and refused closure evidence contains an announced registration. The durable trail has no such event.
- Instead create a directory named `contacts.next` beside records.json. Register with a request ID. The result is unavailable but the contact, event and binding committed. Remove the directory and retry. The saved success returns and the view still omits the contact.
- Supply a regular file as the evidence directory. Registration returns a file error after committing. A retry with a valid directory recovers success without the original execution record.

Design 3b §§5.1, 6.2, 9 and D107–109 require consistent outcomes and recoverable evidence. Clear provisional results on abort. Persist the decision and pending evidence/view work in the commit, publish idempotently and serialize view publication by revision. A shared `.next` path after unlocking also risks stale concurrent publication (suspected).

**F7 · An old release can migrate a store backwards. Confirmed.** R:949–985, `execution/crates/runtime/src/ready.rs:18–31`. Copy the completed TEST_CR_1 data and run ready with release 0's behavior snapshot. It reports updated, type revision rises from 2 to 3 and five phone fields become zero. The test values were empty. Ordinary release 0 requests correctly refused the migrated store. Readiness accepts any different declaration as a successor. Design 3b §3.1 requires authorized succession. Check predecessor, expected revision and administrative authority before migration. Require explicit approval for a destructive rollback. R:902–923 also skips a namespace after its last type disappears and ignores surplus stored types (suspected). Test the last-type case in TEST_CR_2.

**F8 · The decisive multiple-create transaction cannot be expressed. Confirmed contract restriction, execution of a five-create domain untested.** W:115–117, 290–293, `construction/src/plan.rs:106–110`, G:273–285, 488, 545–547, R:1645–1657. Design 3b §§1, 6 and 14 call CREATE_RECORD five times. S6 prohibits the second call. Step routing and prior results use the contract address, and the generator emits one state action. SW-02 duplicates a single contact before staging it. Give each call its own identifier, generate every read and affect, and fail the last create after four successful stages. Check all rows, reservations, event and request outcome.

**F9 · Guards are skipped for creates and selections. Suspected from control flow.** G:316–322, R:1404–1418, 1432–1472. Give a query a caller_is guard that excludes an otherwise authorized actor. The selection branch filters inputs only. A create likewise never calls guard_holds. Point reads, updates and deletes do call it. This contradicts D105 and W:101–104. Enforce applicable guards before staging or returning rows and refuse unsupported combinations at construction. Include a guarded query and a denied create in the suite.

**F10 · The second event identity depends on wall time. Confirmed.** R:1164, 1263–1267, 1961–1975. In two fresh stores register test@example.org then change it to next@example.org. The second writer run prefixes were `616e5db8` and `1d49cb85`, and event prefixes `4966c7b1` and `d151c442`. The prior head hashes time, duration and other observations. A fixed saved head is reproducible, but replaying the same history regenerates a different head. Design 3c §§4, 6 and invariant 6 require stable replay identity. Keep the D52 evidence chain and derive causality from a committed deterministic sequence and inputs. No snapshot path leak was observed.

**F11 · The domain build accepts a stale CR projection. Confirmed.** `transformation/tools/build.py:447–450, 465–473, 482–487`. In a copy change “Please check your current email” to “Changed message” throughout CR_0 only. Direct domain build still declared completion, passed 26 cases and sealed the original identity. The clean script separately runs check_cr.py at `conformance/conform.sh:107`. Direct build trusts the existing ledger. Designs 4a and 4b make the accepted CR authoritative. Reproject and compare at build entry, bind owner acceptance to the package digest and document where to verify it. A request path alone does not demonstrate sign-off. No claim about whether an owner signed outside the workspace.

### Wrong but contained

**F12 · Read and update report revision 1 forever. Confirmed.** R:1447, 1489. After the first email change the envelope held revision 2, the update and next view both returned 1. This violates the PBSW read/update revision outputs and design 3b §2.2. Return the actual read and committed revisions. The whole-store digest check operates independently.

**F13 · The measures overstate what ran. Confirmed.** `transformation/tools/tests/measures.py:40–89`, `catalogs/COHERENCE_LAWS.md:17–19,31`, `tools/lanes/ledger_to_run_cases.py:327–356` in transformation, and `conformance/web_contacts/verification/defects/BUILD_DEFECTS.json:1–14`. Seven cases include one clean build. The six negatives are workflow contract defects. S2, S3, S4 and S8 match unrelated catalog IDs by spelling. For example workflow S3 tests intent scope while catalog S3 tests link ends. The 10 kills are predictions from the Python model. D111 needs separately reported controls, six actual refusals, explicit catalog references and observed runtime mutant results. The four credited laws lack proof from those defects. Zero escapes applies only to the measured set.

**F14 · The two readers assign different types. Confirmed.** `construction/src/yaml.rs:35–65,73–87` and `transformation/tools/lanes/check_lanes.py:136–151`. Ran the Rust reader in a temporary crate and the Python parser on identical text. For `at_most: 9223372036854775808` and `at_most: ١`, Rust returned strings and Python integers. For `- é: x`, Rust read a mapping and Python a string. These are parser differences, with no claim that an entire malformed proposal sealed. Both readers strip quotes without decoding escaped quotes. Define a shared integer range, identifier alphabet and escaping tests. The design 4c Python condition suite passed 58/58 separately. Add that command and shared YAML fixtures to conform.sh.

**F15 · Email normalization differs between storage and authorization. Confirmed.** R:1407–1410, 1484, 1029. The uppercase address in F3 persisted as entered. A lowercase caller was refused while the exact spelling succeeded. Comparisons for uniqueness trim and lowercase, while a field guard uses exact equality. CR Q4.8 and Q6.6–7 require lowercase storage. Normalize at ingress using the declared rule and test a lowercase caller after a mixed-case change.

**F16 · Replay omits the reply data. Confirmed.** R:1321–1330, 1547–1553. Repeat a view with the same request ID. The second call returns contact_viewed without a row. A repeated registration loses its assigned ID. D107's outcome label survives. Design 3b §9 lost-reply recovery is incomplete for consumers needing the data. Specify which result survives, including retention and reauthorization after forget, and test the entire reply.

### Nit

**F17 · The runbook points to a retired script. Confirmed by file inspection.** `.github/process/RUNBOOK.md:110–132` still instructs designers to run the removed regression.sh. D111 replaced it. Link to the conformance README, document the two supported modes and show ready before the first request.

## Guarantee verdicts

| Guarantee | Verdict | Evidence and limits |
|---|---|---|
| Only state workflows change records | Holds with conditions | In the normal sealed run, R:1691–1709 dispatches four names, Store:709 onward limits commands, and the runtime import test passes. Readiness migrates separately. Legacy check hosts still wire storage. The eight declarations do not themselves enforce all behavior. |
| Commit is whole or absent | Breaks | Store:179–212 renames one staged image including trail and binding. F6 separates execution evidence and public result from that image. F8 prevents the decisive five-record proof. |
| Revision check | Holds with conditions | SW-03/04 and Store:186–194 reject a stale opened image. R:1196–1206 bounds attempts at three. Earlier independent reads are outside that check (F5). Output revisions are wrong (F12). Crash recovery of the create-new lock at Store:94–109 is unproved. |
| Uniqueness | Breaks | SW-02/03 cover normalized duplicates within fields. F3 violates the domain's cross-field rule. |
| Request identity | Breaks | SW-05/06 pass sequentially. F5 overwrites a concurrent winner and F16 loses the reply. |
| Readiness and migration | Breaks | SW-01 and TEST_CR_1 prove initial setup, mismatch refusal and adding optional text. R:877–878 rechecks the opened scope. F7 bypasses successor ordering. Retirement is a synthetic test only. |
| Read shows only visible fields | Holds with conditions | R:1422–1425 filters nested records. SW-11/11b constrain field names and count. The broader promise of only the authorized reply breaks in F1 and F4. Guarded selections remain unproved (F9). |

## Decisions, enforcement and proof

| Decision | Enforcing code | Passing case or check | Remaining gap |
|---|---|---|---|
| D104 · Eight exclusive workflows | Both genesis proposals, shared registry, R:884–1012, 1370–1492, 1691–1697 | SW-01 through 04, 09–11b, release test and R:2105–2137 | No READ_RECORD_TYPE response with definition and revision. ready.rs:28–35 prints three call names. No proof of all eight per profile, link steps, repeated creates or release evidence. R:1374 expects object even for a link. |
| D105 · Named routed steps | W:255–317, construction/src/plan.rs:105–145, R:214–229, 1645–1657, 1806–1822 | Component-free behavior seal and build defects S2/3/4/5/8/9 | Missing planted S1/6/7. S8 distinguishes create from noncreate only. S9 checks presence, runtime checks a positive selection bound. F8–9. |
| D106 · Lock, revision, retry and uniqueness | Store:179–212, 614–671, R:1196–1206 | SW-02/03/04, stale commit and held-lock unit tests | F3, F12. No three-consecutive-loss case. |
| D107 · Request binding | R:1321–1332, 1525–1562 | SW-05/06 | F5, F6, F16. No lost-acknowledgement recovery test with exact outputs. |
| D108 · Release alignment | R:913–1012, Store:248–270 | SW-01, conform.sh:136–142, R:2105–2137 | F7. Missing TEST_CR_2, type-read case, dependency and retention checks, and migration validation of new constraints. |
| D109 · Keyed view | platforms/registry/platform-policy/KIND_CONTRACT/PPKC_OBJECT_TYPE.md:118, R:1018–1044, 1340–1344 | SW-01 and SW-09/10 | F4, F6, F15. View checks compare keys, without checking full content or freshness after failure. |
| D110 · Component isolation | execution/crates/host/src/lib.rs:207–211, R:687–696 | R:2141–2155 supplies SW-07 | Unit test calls unmet directly. No recorded refusal assertion. Host methods at 250, 282 and 340 still support legacy check paths. |
| D111 · Regression | conformance/conform.sh:91–151, transformation/tools/tests/measures.py:40–98 | Two 23/24 runs, CR, both seals, run cases, scenario, release and regeneration passed | F13–14, F17. SW-07/08/12/13 are references printed by checks/src/run_state_cases.rs:259. No automated second-run identity comparison. |

**Rules still in code.** G:288–315 makes every transition to a final state a delete, selects the first refusal and missing-record mapping and hardcodes outcome routes. A final retained record and a deleted record have different meanings under design 3b §11. G:260–269 accepts two guard forms while R:1412 accepts lifecycle guards too. The state contract's checks list is vocabulary-checked (`PPKC_STATE_WORKFLOW.md:93–114`), but plan.rs:138–145 compiles a verb and step fields. It does not compile the checklist. Require a supported contract per native operation, explicit retention and filter policies, and refusal of unsupported declarations. Design 3b §12 and plan decision 1 also promise reply-based fuel. Native steps report zero fuel and R:1905–1912 records credit only for components. No mixed workload proves that promise.

## Three bugs the cases missed

I built a temporary execution copy with all three changes together. The modified binaries passed 50 non-mail unit tests, 26 run cases, 11 state cases, the scenario and the release test's scenario, refusal, migration and verify observations. These are combined mutation results. I did not run a separate full clean build for each mutant. Construction defects do not exercise those runtime branches.

| Change to R | Why it survived | Case to add |
|---|---|---|
| At 1447 return 77 for every point-read revision | SW-10 checks the stored envelope | Read before and after two changes. Assert returned revisions 1, 2, 3 against envelopes. |
| At 1465 reverse selection order before truncating | SW-11 counts 100 and checks allowed fields | Insert 101 distinguishable contacts. Assert IDs 1 through 100 in creation order, excluding 101. |
| At 1547 allow replay only for contacts.register | Both ID cases use registration | Retry an identified view and change. Compare the full result, one event and one committed revision. |

The state judge at `execution/crates/checks/src/run_state_cases.rs:84–111` permits every allowed field to be absent. Assert exact projected values with populated hidden fields and validate top-level keys too.

## Trust and privacy boundaries

A stranger's point read was refused. The administrator name alone returned the list. CR Q3.4 explicitly trusts test names. The HTTP handler at `execution/crates/http/src/main.rs:508–517` takes caller from the form. Anyone allowed to supply a trusted name can act as that person. Use an authenticated principal and a member-specific credential before network deployment. HTTP behavior was inspected statically because local listeners were blocked.

Snapshot acceptance checks root placement, name binding and leaf digests (`snapshot/crates/format/src/accept.rs:256–299`). R:81–87 additionally checks a trusted operator signature when the claimed profile requires it. Local unsigned integrity depends on trusted storage and the chosen profile. An external deployment must pin the expected profile and release. I found no demonstrated signed-snapshot forgery or raw secret return. R:872–878 reads a domain secret internally. Tests used synthetic values only. Ordinary sampled events carried IDs and the wallet choice, and caller inputs in evidence were hashed. F2 shows why field-name checks alone cannot establish privacy.

## A designer's walkthrough

1. Start with designs 4a and 4b and CR_0 as the example. Number the owner's requirements, record clarifications and connect Q lines to package blocks and RN cases. The conformance README gives the check_cr.py command. Add a short guide naming the approval artifact, signer, digest and verification command. F11 shows why a clean existing ledger cannot substitute for this step.
2. Project the accepted package with tools/change_request/package_to_ledger.py and inspect the full ledger, decisions and case requests. Record exact query behavior and examples for missing data. The first stall is a valid answer such as “lists nothing” that vanishes during generation. Generate a report mapping each answer to the emitted step or an explicit unsupported-feature error.
3. Build with tools/build.py domain using the domain, local_unsigned platform and workspace paths from conform.sh:108–109. Use the printed behavior head for this component-free domain. Verify the package with inspect --release. The old runbook assumes different repositories and bindings. Add one copyable contacts example from blank data through ready, register, view, verify and retry.
4. For a change, use conform.sh:116–142 as the worked predecessor example. Publish an approved migration and recovery procedure. A designer reaches a hard stop at retiring the last type. The SOTU acknowledges that later CRs cannot remove an element yet. Keep SW-12 partial until that path works.

## Simplifications worth keeping

| Remove or merge | Guarantee preserved |
|---|---|
| Remove Door, run_store, run_with_store, check-store and old storage generation together after porting the check at execution/crates/checks/src/main.rs:652. Keep the import rejection test. | One record access path and component isolation |
| Replace independent readiness, identity and transaction opens with one checked scope per attempt. | Whole-store concurrency control, readiness and one request binding |
| Replace CLI and HTTP searches through step outputs with one typed public response. | Visibility, replay consistency and declared result messages |
| Derive counts from structured case results with explicit law IDs and separate controls. Remove name parsing and duplicate proof claims. | Reproducible coverage and honest regression reporting |

## Extra Credit — Suggested strategic architecture improvements

**Start Slice 2 with one complete interaction between two authorities.** Use registration in web_contacts and a notice request to web_mail. Run both locally, with separate stores and independently accepted releases. Follow one request through a lost reply, a restart and a member upgrade. This tests the assumptions every later member will inherit while the cost of changing them is still low.

These are proposals for design review. They build on the existing outbox, service contracts and versioned manifest in designs 3c and 2a. They have not been implemented or tested.

### 1. Make the local commit the unit of recovery

**Decide first.** Extend the event outbox in design 3c to cover outgoing service requests. In one local transaction, commit the record changes, request binding, public outcome, determination and pending deliveries. Give each outgoing request a stable identity derived from the committed run and its distinct call site. Keep clocks and timing in observations. Rebuild evidence files and views from committed state after interruption. This gives Slice 3 a precise contract for replacing the file store (F5, F6, F8, F10, F16).

For the pilot, let registration commit with notice delivery pending. Record the mail reply in a subsequent authorized run. The owner must decide whether registration is complete before the notice succeeds. If delivery is mandatory, declare a pending business state and its failure path. Either choice makes pending work visible and adds recovery and retention obligations.

**Proof.** Stop the sender after commit and the receiver after accepting the request but before replying. Recover one contact, one accepted mail request and the original reply. Separately simulate a mail provider accepting a send and losing its acknowledgement. Without provider deduplication or reconciliation, record delivery as uncertain. A local transaction alone cannot guarantee a single external send.

### 2. Treat membership, personal identity and permission as separate decisions

The manifest establishes which member may call a service. The receiving domain still needs evidence of who is acting and which operation that person or member may perform. Bind the verified member, intended service, operation and applicable manifest version to each request. Let web_contacts issue an opaque reference scoped to the receiving member where continuity is needed. Keep mutable addresses local. A verification response can then disclose only the declared answer (F1–F4, F15).

This requires managing reference lifetimes. Define what happens on forget, re-registration and member exit. Keep replayable personal results in a governed store with explicit retention and access checks. Resolve the tension between original-reply recovery and erasure in design 2a §§7.4–7.5 before promising indefinite replay.

**Proof.** Change an email, forget the contact and register a new person at the same address. The new person must inherit no prior rights. A departed member must receive no fresh personal data, including through retries.

### 3. Make unsupported declarations fail at construction

Use the existing execution plan as a typed contract between construction and runtime. Give each step its own identity and require an explicit representation for every consequential declaration, including missing-input behavior, guard scope, shared uniqueness, lifecycle action and public outputs. Have the inspector trace a CR answer through the ledger and sealed plan to the enforcing operation and its cases. Refuse a build when a required behavior disappears in translation (F1, F3, F8, F9, F11, F14).

The cost is versioning the plan and supporting fewer declarations initially. Preserve independent Rust and Python judgments with shared input fixtures and expected decisions. This keeps a translation mistake from becoming both the implementation and its test oracle.

**Proof.** Change only the rule for an omitted verification address. The inspector should identify the affected plan and case, or construction should explain why it cannot represent the change. Exercise two calls to the same state workflow with distinct inputs and rollback after the second fails.

### 4. Separate release admission from store activation

Design 2a §7.7 allows releases to coexist. Record which releases may read and write each store revision and which predecessor a migration may replace. Make readiness inspection safe to repeat. Give migration a separate authorized operation with preconditions, a recorded result and a recovery procedure (F7). This adds compatibility decisions to releases but prevents an old worker from silently reversing a newer migration.

**Proof.** Start a notice under one manifest, upgrade web_mail, then retry the pending request. Require the original compatible reply or an explicit handover decision. Run an old worker against the migrated store and verify that it cannot drop fields.

### What to defer

Keep the single-store lock and local delivery for this pilot. Add partitioning, leases and distributed workers when measurements justify them. Before expanding to the remaining members, run the same failure scenarios against the reference store and any proposed replacement. Compare committed outcomes, event identities, authorized disclosures and per-record order. Report blocked cases separately and link each claimed guarantee to executed evidence (F13). That comparison gives Slice 3 a concrete definition of equivalent behavior.
