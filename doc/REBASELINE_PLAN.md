# Rebaseline plan — RI-2 implements the model

The model design is closed. This plan brings RI-2 in line with it, proves the result on the running
system, and makes RI-2 ready to publish. Section 8 of `model/DESIGN_SCOPE.md` lists each change the
model asks for, R1 to R37. This plan says when each one lands and how RI-2 proves it.

## 1. How the work runs

1. **Test first.** Each change to behavior starts with a test that fails on today's system. A test that
   passes today shows that RI-2 already keeps the rule, and the change falls away.
2. **Both readers change together.** Construction and the Python checker take each new check in one
   change, so `check_parity.py` still holds.
3. **Each piece of work ends the same way.** `conform.sh --clean` passes, and the owner gets one set of
   commit commands.
4. **A rule that fails reopens the design.** The work stops at that rule until the owner decides.
5. **A platform change moves every release.** `tools/release/rebase_on_genesis.sh` moves them, and then the
   regression runs.

## 2. The steps

| Step | What happens | Ends when |
|---|---|---|
| 1 · What slice 4 left open | The last four laws get their planted defects, and web_fun's scenario keeps its data | The measures report 50 of 50 laws |
| 2 · Two rules first | Unique values, then forgetting a person, on today's releases | Both failing tests pass |
| 3 · Cleanups and freeze | The owner's cleanups. After them, RI-2 changes only through this plan | The owner says so |
| 4 · Fold the releases | Each domain keeps one release, and web_contacts keeps a second | The folded contracts generate the registry RI-2 had before the fold |
| 5 · The other changes | Five groups, one after another | Each group's regression passes |
| 6 · Proof as built | RI-2 shows that it keeps the model's rules | Every row of Section 6 holds |
| 7 · Publish | The instance, then the standard, then the public repositories | The owner publishes |

## 3. Step 1 — what slice 4 left open

Step 1 is done. The regression proves every coherence law, each with a planted defect that RI-2 refuses.

| Was open | What proves it now |
|---|---|
| F4, a member takes only the events the manifest grants | TEST_CR_1 listens to web_wallet's `wallet opened`, and `MEMBER_EVENT_DEFECTS.json` plants a manifest with no subscription. The fault behind it: a behavior proposal that removed a policy artifact took the policy seal's name, and replaced its own baseline. Policy now goes in the policy proposal, and construction refuses a seal that names its own baseline |
| K6, a run's changes commit as one | `RUNTIME_DEFECTS.json` stops a commit after its first write, and the store keeps nothing |
| G3, a caller acts only on their own record | `RUNTIME_DEFECTS.json` names another person's contact, and the workflow's guard refuses it |
| M5, a workflow declares what it reads | `BUILD_DEFECTS.json` leaves out a read, and construction refuses the workflow |
| web_fun's data | Its scenario writes its result log to `data/web_fun/` |

## 4. Step 2 — two rules first

These two carry the most risk. They show early whether the design works on the running system.

### Unique values (R16, R19)

**The test.** One record ends in a final state, and a second record takes its unique value. Before this
step the store refused the second one. The shop avoided this by deleting each cancelled order, so it kept
no history of them.

| Part | Change |
|---|---|
| Record type | Names the states in which a record holds its unique value |
| The order | States the rule once, in `held_in` on its `unit` field. List 2 §4 places a rule about one record type on that type, so the constitution does not repeat it |
| Construction and the Python checker | Check three premises of the uniqueness proof on every release: a new record holds its value, every live state holds it, and no transition takes it back |
| The store | Frees the value in the commit that moves the record out of those states. Tests cover the proof's two premises about the store |
| The shop | Keeps a cancelled or expired order on record, and lets another order take its unit |
| The proof | Gains a delete. RI-2's store deletes records, and the proof leaves that out. It then moves beside the checks that rely on it |

### Forgetting a person (R20, R21, R22)

**The test.** A person's enrollment at web_wallet fails once, so the platform parks it. The person is
then forgotten, and the operator releases the parked enrollment. Before this step web_wallet then kept a
user for the forgotten person.

| Part | Change |
|---|---|
| web_contacts | Asks web_wallet to forget the person again when it reports an enrollment for someone already forgotten. Keeps a record of each request to forget until every bound member has answered |
| web_wallet | Closes a forgotten user's wallets, and erases their link to the person |
| web_shop | Erases the customer's reference to the person. The orders stay, and nobody can name their customer |
| The federation | States the duty to forget in a constitution of its own, which is a new kind: which members it binds, by when, and who answers for a missing reply |
| The federation cases | Gain a step that makes a delivery fail once, and a step that releases a parked one |

Each member answers "settled", whether or not it knew the person.

**Step 2 is done, apart from the proof's delete, which waits for a Lean checker.** The owner accepted four
change requests: web_shop's third, web_wallet's second, web_contacts' sixth and the federation's fifth.

| The test | What happens now |
|---|---|
| One record ends, and a second takes its unique value | The store accepts the second. web_shop keeps the cancelled order, and another order takes its unit |
| A parked enrollment is released after its person was forgotten | web_contacts asks web_wallet to forget the person again, and the three wallets close (SF-24) |

## 5. Steps 4 and 5 — the rebaseline

Step 3 is done. The owner's cleanups are in, and RI-2 now changes only through this plan.

**Fold first.** Every later change request folds into its domain's `CR_0`, except the one web_contacts
keeps. The federation keeps two manifest versions, one for each release of web_contacts, so the
upgrade cases still run. The folded contracts must generate the registry RI-2 had before the fold, file
by file, apart from provenance and identities. That check shows that the fold lost nothing. After the
fold, a change to the platform moves far fewer releases.

**Step 4 is done.** Each domain holds `CR_0` alone, except web_contacts. Its `CR_0` is the mail path, and
its `CR_1` the wallet and shop paths (D162). The federation seals version 0 on web_contacts' release 0,
and version 1 on its release 1.

| What shows that the fold lost nothing | Result |
|---|---|
| The elements | Every domain composes the same elements, with the same values, in the same order |
| The registry | 337 of its 344 files equal the files from before the fold, byte for byte. The other 7 bind a component each, and name its new check record |
| The snapshots | web_wallet, web_shop, and web_contacts built from scratch seal the identities they had |
| The cases | Every run case, state case, scenario, federation case and planted defect holds on the folded releases |

**Then five groups.** Each one ends with a clean regression.

| Group | Changes | What RI-2 gains |
|---|---|---|
| 5.1 · Kinds, bindings and rows | R12, R18, R23, R27 to R33 | The platform's own declarations say what the model says |
| 5.2 · Who may start a workflow | R1, R2, R3, R9, R11 | Each grant names the facts about a caller that the platform must prove |
| 5.3 · Late, repeated and failed work | R5, R6, R7, R10, R13, R24 | Every arrival gets an answer, and RI-2 neither loses nor repeats an outside change |
| 5.4 · What people may see | R4's marks, R17 | Each protected field is marked, and only a stated disclosure opens it |
| 5.5 · The machines and the documents | R14, R15, R25, R26, R34 | Construction judges whether a change is safe, and designs 1a to 4d state the model |

**Group 5.1 is done** (D163 to D172).

| What shows it | Result |
|---|---|
| The kinds | The vocabulary lists 57 kinds under 52 definitions. People or generators write 50 of them, and runs produce the other 7 |
| The rows | The constitutions hold 384 rows. 123 refuse under a condition. 205 hold by construction and name the test that shows it, and 19 say why nothing can break them. 33 wait with a reason, and 4 bind the standard alone |
| The planted defects | Each of the 76 conditions refuses one. Construction and the Python checker agree on all 103 parity cases |
| The releases | Every domain and both manifest versions build, and every approval still holds |

**R32 needed half its change.** NP-6 already named `placement_role_outside_environment`. The other half is
new: construction refuses a condition that no row names.

**Group 5.2 is done** (D173 to D176).

| What shows it | Result |
|---|---|
| The callers | Every actor of a domain has an identification, and every command grant names the facts it needs. A caller who only states a name starts nothing |
| The members | No member starts a workflow by command |
| The separations | Construction refuses a constitution that leaves out whether a role's holder may act on their own record. The runtime refuses the contacts administrator who accepts their own KYC, and the wallet operator who opens a wallet for themselves |
| The laws | Seven join the catalog and two say more. Each one refuses a planted defect or a planted run |

**Group 5.3 is done** (D177 to D181). It also took two rows this plan did not name, `circles_pause` and EX-17.

| What shows it | Result |
|---|---|
| Late arrivals | Construction refused web_contacts and web_shop until each waiting path answered for every state it can meet. web_wallet waits for no state, and needed no change |
| Repeats | A request identity lasts 30 days. The runtime refuses a later repeat, and the store stays as it was |
| Outside changes | Every attempt of a run shares one key. The game says so when nobody can tell whether its result was saved |
| Circles | No release and no manifest holds one. Construction refuses a planted circle inside a release, and a unit test plants one across members |
| The laws | W2, W3, X1 and X2 join the catalog, and each one refuses a planted defect |

**Group 5.4 is done** (D182 to D184). One stated disclosure remains wider than R17 asks: a registered person who changes their
email learns whether the new address is taken.

**Group 5.5 is done** (D185 to D189).

| What shows it | Result |
|---|---|
| A safe change | Construction compares each record type with the release before it, and refuses the planted changes that a stored record does not meet |
| The platform's own declarations | Construction refuses a domain's change that also edits one. Before this group it sealed such a change |
| The records | The regression checks every evidence record it writes. The check found two faults in the runtime, and both are fixed |
| The model's rules | `catalogs/MODEL_RULES.md` lists all 122. 106 hold, 9 hold in part and 7 wait, each for a named reason |
| The documents | Designs 1a to 4d, the architecture files and the runbook state the model. The working lists are gone, and design 3e holds what had no home |

## 6. Step 6 — the proof as built

**The paper tests checked the design. They prove nothing about RI-2 as built.** RI-2 proves the model when
every row here holds.

| What | Proved when |
|---|---|
| A rule on a specification | Construction and the Python checker both refuse its planted defect |
| A rule on a run | The runtime refuses or reports its planted run. The planted runs repeat, arrive late, commit in another order and stop halfway |
| A rule that rests on a proof or a search | Each premise holds in the sealed release, shown by construction or by a test of the state operations |
| The whole system | `conform.sh --clean` passes |

Each change adds its own planted defect or run, so this step gathers proof that already exists. The
measures list each of the model's 122 rules with what proves it, as they list the coherence laws today.

**Step 6 is done** (D191 to D195).

| What shows it | Result |
|---|---|
| The runtime's own choices | The federation's story leaves the same records in four ways: plain, turned round, repeated and late. The late way found a lost delivery, and the owner approved its repair |
| The records | A tool judges every decision again from its record and the sealed snapshot. It found records that left out a constitution, and the repair names it |
| The proof | It covers deletes, and Lean 4.37.1 checked it. One list names the law or the test behind each premise |
| The boundaries | The contract reader refuses a machine's identity, and a page decides nothing the runtime does not |
| The model's rules | 109 hold, 7 hold in part and 6 wait. Each open row waits for the standard's text, or for something RI-2 leaves until it is public |

## 7. Step 7 — publish

1. The owner cuts the instance (runbook §11).
2. The standard proposal gains the text of Changes 20 to 23, drawn from what RI-2 then does, and the
   owner cuts `v2`.
3. The repositories go public.

**What waits until RI-2 is public:** the mechanism behind R4's marks, the operator's stop (R8), the
records that evidence obligations ask for (R35), and the tests that need a second platform or a new
member (R36, R37). Each stays a named gap, and the standard proposal keeps its rule as planned.

## 8. Risks

| Risk | Guard |
|---|---|
| The fold loses a requirement | The folded contracts must generate the same registry as before |
| A rule holds on paper and fails as built | The two riskiest rules come first, and a failure stops the work at that rule |
| The freeze grows | Only this plan passes the freeze. Any other idea goes to `ROADMAP.md` |
| The two readers drift apart | They change together, and `check_parity.py` compares every report |

## 9. Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| 1 | Published change requests never fold (D150). Do they fold once, for this rebaseline? | Yes. The repositories are not public yet, so no outside store ran an earlier release |
| 2 | May this plan change behavior after the freeze? | Yes. Several rules do, such as an expired request. The freeze stops everything else |
| 3 | Which change does web_contacts keep as its release 1? | The wallet and shop paths. They add states and fields to stored contacts, so the upgrade cases still prove something |
| 4 | What happens when an enrollment arrives after its person was forgotten? | web_contacts asks web_wallet to forget again. Otherwise web_wallet would have to remember the people it forgot |
| 5 | May the shop keep a forgotten customer's orders? | Yes, without the reference. An order holds a unit and a stage, and nothing else about the person |
| 6 | May the register form tell a stranger that an address is registered (R17)? | No. Both cases get one answer, and a mail to the address itself says the rest |

Step 2 needs decisions 4 and 5. The others can wait until step 3.

## Done when

- Each change R1 to R37 is built and proved, or waits by name.
- Each domain has one release, and web_contacts has two.
- Every row of Section 6 holds.
- Designs 1a to 4d state the model, and `model/` is gone.
- `conform.sh --clean` passes on clean repositories.
