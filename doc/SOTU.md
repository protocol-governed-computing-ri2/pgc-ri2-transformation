# RI-2 handoff · Steps 1 and 2 of the rebaseline are done

## Where RI-2 stands

Instance 9 is published, and every repository works on `dev/10`. `.github/INSTANCES.md` lists
instance 9's snapshots, components and results.

**The design.** The owner closed the model design. Design 1c explains the model in five layers.
`doc/model/` holds its exact lists, and `DESIGN_SCOPE.md` there lists the 37 changes the model asks of
RI-2. RI-2 implements R16 and R20 to R22, and the federation's constitution from R29. The
paper tests checked the design alone.

**The plan.** `doc/REBASELINE_PLAN.md` says how RI-2 takes the model and proves it on the running system.
It also holds what slice 4 left open, so it is the only working plan.

**The standard** follows RI-2. The proposal names Changes 20 to 22, and their text waits until RI-2
proves the model as built.

**The platform.** `local_unsigned` release 0 seals genesis in three snapshots, policy, behavior and
binding, with the binding seal `local_unsigned.0:binding` `4a16f640…`. The interaction binding sits
in the platform binding lane as `PEIB`, filled from a third seed, `SEED_BINDING_<platform>` (D156).
`signed_federated` keeps its ledger, and seals no release yet.

**Change requests.** The owner states each domain in contract CRs: a parent,
`CR_<n>_PARENT_<DOMAIN>.md`, one child contract per workflow and a translation. Every binding clause
carries a permanent name, such as `register_contact/rule.valid_names`. The machine projects the
ledger and the decision log from the contracts. A published release's change requests never fold
(D150), so every new requirement goes into a later CR.

**The security binding.** Each workflow has one `DESB_<WORKFLOW>` in the domain binding lane. It
grants each way the workflow may start: the command, with the actors and roles it admits, its
condition and refusal; and each event, request, reply and deadline. The runtime starts a run only
through a grant, and each run's rules name it.

**Principals and roles** (design 2c §9). A person signs in by link: the server mails a one-time link
to the address they give, and only opening it starts a session (D153). Every member declares its
actors by kind: a person, a member or a role. The domain owner assigns and revokes each role, with
`roles assign` and `roles revoke` or on the People and roles page (D154), and the platform checks
every separation. Each execution record names the principal, as the member's own reference, and the
role.

**The store** (D157). Each subdomain keeps its records in a SQLite database of its own,
`data/<domain>/<subdomain>.db`, with its own trail, revision check, lock and chain of execution
records. A run writes only its subdomain's database. A commit checks only what its run read, and the
database's unique indexes refuse a broken rule. `show_store.py` prints a whole store, and each
subdomain's view sits beside it (D151).

**The members.** Each member runs under its own authority. The binding seal is the snapshot that
runs.

| Member | Releases | What it holds |
|---|---|---|
| `web_contacts` | 0 to 6 | Registration; the mail path; the wallet path: KYC, enrollment, the wallet notice and a forget that reaches `web_wallet`; the shop path; the contacts administrator as a role (`CR_4`); every workflow finds its contact by the current email (`CR_5`); a forget that reaches every member and waits for each answer (`CR_6`) |
| `web_mail_client` | 0 to 2 | The owner's inbox and the notices; the notice's words; the mailbox owner as a role |
| `web_wallet` | 0 to 2 | Identity and Wallet under an opaque User_ID; the wallet operator as a role; a forgotten user keeps no link to the person, and their wallets close |
| `web_shop` | 0 to 3 | The shop; a wallet holder joins and owns their orders; the shopkeeper and the warehouse as roles kept apart; a cancelled order stays and frees its unit, and a forgotten customer's orders stay |
| `web_fun` | 0 and 1 | The Collatz game, standalone; the collatz user as a role |

**The federation `web`** seals six manifest versions: the mail path, the wallet path, the shop
path, each member's roles release, contacts found by email, and the duty to forget. Its constitution,
`FPCN_WEB`, states that duty: web_wallet and web_shop answer within a day, and the contacts
administrator answers for a missing reply (D160, D161). Members reach each other only
through the requests the manifest permits. One `serve` runs all four members, and two platforms join
over an HTTP link. The federation scenario tells a story over ten cast people, and its stores seed
each test drive (D155).

**Conformance.** `pgc-ri2-conformance/conform.sh --clean` runs one regression at a time, in about
five minutes. Each covered law has a planted defect that the build refuses at its declared stage,
naming the law. The ledger laws start from a planted breach in a copy
of a contract CR (`CR_DEFECTS.json`). The construction laws start from a planted generator edit
(`BUILD_DEFECTS.json`), and O1 from a planted kind contract. `testdrive.sh` drives the head manifest
in the browser, on the stand-in mail server or a real Gmail mailbox.

## What changed this session

| Area | Change |
|---|---|
| Forgetting a person | web_contacts asks web_wallet and web_shop to forget the person, and keeps each request until the member settles it. After a late enrollment it asks web_wallet again. web_wallet closes the wallets, web_shop keeps the orders, and neither keeps a link to the person |
| Unique values | A record type's `held_in` names the states in which a record holds its unique value (S11, D159). web_shop uses it: a cancelled order stays on record, and its unit may be ordered again |
| One run, several records | A change may say `every`, and then moves every record of the one owner its key names, in one commit (D158) |
| The federation's constitution | A new kind, `FPCN`, holds the duties that bind members. Construction checks each duty against the members' seals (F9, F10) |
| The runtime | An activation accepts a release that makes a required field optional, as design 3b says. An input that names a record crosses to another member as that member's own reference |
| Laws | F4, K6, G3 and M5 have planted defects. S11, F9 and F10 are new, and K10 and S1 cover the wider rules |
| Tools | `run_federation_cases.py` runs a request as a signed-in person, starts a case on any manifest version, and counts records by stage. `rebase_on_genesis.sh` rebuilds the members side by side |
| web_fun | Its scenario leaves its result log in `data/web_fun/` |
| Every release | Moved onto the new genesis |

## Build and tests

`conform.sh --clean` ran in the workspace on these changes, and all 133 of its checks
passed. Law coverage is 53 of 53, and RI-2 refuses all 84 planted defects. The run started on
uncommitted changes, so the next clean run has to prove that each regenerated file equals its
committed bytes.

## Gaps

1. **A forget from before these releases stays as it was.** The earlier releases deleted the contact,
   left the wallets open and told web_shop nothing. The new releases find no contact to ask about, so they
   refuse and record it. The fold ends this gap, because no store from an earlier release remains.
2. **Some documents still describe the system before step 2:** the READMEs, the runbook, the
   repositories' `ARCHITECTURE.md` files, and designs 1b and 2a. They wait until the key steps
   are done, as the owner asked. `DESIGN.md` is current (D158 to D161).
3. **The uniqueness proof leaves out deletes** (R19). Changing it needs a Lean checker, which this
   machine lacks. Runtime tests cover the store: a record that ends, changes its value or goes frees it.
4. **No live member uses an `on_record` grant.** G3's planted run therefore meets the workflow's guard.
5. **No governed exit.** `web_fun` stays standalone, and no member yet leaves the federation.
6. **One worker per process.** Two processes commit in different subdomains side by side. No pool of
   workers or partitions exists: the owner closed runtime scaling as outside the research.
7. **Confidentiality per record type.** Inspector standing covers the whole platform, and a request
   binding keeps plain values (R4).
8. **Platform release 1.** The builder selects platform release 0 only.
9. **A replay never repeats a list,** and the game's graph page waits for `serve`.
10. **Deferred usability:** a page that lists the mail web_mail_client sent. The shop still names
    items, units and orders by record number.
11. **No rule stops a person acting on their own record,** such as the contacts administrator accepting
    their own KYC (R3).
12. **All 15 domain actors still declare `declared_name`,** though the web interface proves an address by
    a mailed link (R1). The contracts of web_mail_client, web_wallet, web_shop and web_fun also describe
    login as still to come. web_contacts' `CR_5` already corrects its own.
13. **No run replaces a domain owner** (design 2c §9.4). The design says who co-signs.
14. **One store engine.** The runtime stores records in SQLite only. A JSON store could return beside
    it behind the same `RecordStore`, chosen by an operator flag or a platform answer.
15. **Some platform fixtures are stale.** The checks of runbook §5 run outside `conform.sh`, and nobody
    noticed. Four parity cases plant into text or a component the platform no longer has, two more
    parity cases miss the row they expect, and two baseline cases expect a refusal that no longer comes. The same
    cases fail on the last commit. Construction and the Python checker agree on the 80 parity cases that
    run.

## Open questions for the owner

None. The owner accepted all six recommendations in Section 9 of the plan, and the four change requests of
step 2.

## Next

1. Step 3: the owner names the cleanups. After them, RI-2 changes only through the plan.
2. Step 4: fold each domain's change requests into its `CR_0`. web_contacts keeps `CR_0` and `CR_1`.
3. Steps 5 to 7 follow: the five groups, the proof as built, and publication.
