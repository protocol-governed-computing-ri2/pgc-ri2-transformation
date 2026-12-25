# RI-2 handoff · Steps 1 to 4 of the rebaseline are done

## Where RI-2 stands

Instance 9 is published, and every repository works on `dev/10`. `.github/INSTANCES.md` lists
instance 9's snapshots, components and results.

**The design.** The owner closed the model design. Design 1c explains the model in five layers.
`doc/model/` holds its exact lists, and `DESIGN_SCOPE.md` there lists the 37 changes the model asks of
RI-2. RI-2 implements R16 and R20 to R22, and the federation's constitution from R29. The
paper tests checked the design alone.

**The plan.** `doc/REBASELINE_PLAN.md` says how RI-2 takes the model and proves it on the running system.
It is the only working plan, and RI-2 changes only through it.

**The standard** follows RI-2. The proposal names Changes 20 to 22, and their text waits until RI-2
proves the model as built.

**The platform.** `local_unsigned` release 0 seals genesis in three snapshots, policy, behavior and
binding, with the binding seal `local_unsigned.0:binding` `4a16f640…`. The interaction binding sits
in the platform binding lane as `PEIB`, filled from a third seed, `SEED_BINDING_<platform>` (D156).
`signed_federated` keeps its ledger, and seals no release yet.

**Change requests.** The owner states each domain in contract CRs: a parent,
`CR_<n>_PARENT_<DOMAIN>.md`, one child contract per workflow and a translation. Every binding clause
carries a permanent name, such as `register_contact/rule.valid_names`. The machine projects the
ledger and the decision log from the contracts. Each domain holds one change, `CR_0`. web_contacts holds
a second, `CR_1`, so RI-2 shows a full ledger beside a diff and upgrades a filled store (D162). Once an
instance publishes a release, its change requests never fold (D150), and every new requirement goes
into a later CR.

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
| `web_contacts` | 0 and 1 | Release 0, the mail path: a person registers, web_mail_client's notice completes the registration, and the contacts administrator, a role, looks after the contacts. Every workflow finds its contact by the current email. Release 1, the wallet and shop paths: KYC, enrollment, the wallet notice, a voucher for each shopper, and a forget that reaches every member and waits for each answer |
| `web_mail_client` | 0 | The owner's inbox, and both notices; the mailbox owner as a role |
| `web_wallet` | 0 | Identity and Wallet under an opaque User_ID; the wallet operator as a role; a forgotten user keeps no link to the person, and their wallets close |
| `web_shop` | 0 | A wallet holder joins and owns their orders; the shopkeeper and the warehouse as roles kept apart; a cancelled order stays and frees its unit, and a forgotten customer's orders stay |
| `web_fun` | 0 | The Collatz game, standalone; the collatz user as a role |

**The federation `web`** seals two manifest versions, one for each release of web_contacts. Version 0 is
the mail path. Version 1 adds web_wallet, web_shop and the duty to forget. Its constitution,
`FPCN_WEB`, states that duty: web_wallet and web_shop answer within a day, and the contacts
administrator answers for a missing reply (D160, D161). Members reach each other only
through the requests the manifest permits. One `serve` runs all four members, and two platforms join
over an HTTP link. The federation scenario tells a story over ten cast people, and its stores seed
each test drive (D155).

**Conformance.** `pgc-ri2-conformance/conform.sh --clean` runs one regression at a time, in about
three minutes. Each covered law has a planted defect that the build refuses at its declared stage,
naming the law. The ledger laws start from a planted breach in a copy
of a contract CR (`CR_DEFECTS.json`). The construction laws start from a planted generator edit
(`BUILD_DEFECTS.json`), and O1 from a planted kind contract. `testdrive.sh` drives the head manifest
in the browser, on the stand-in mail server or a real Gmail mailbox.

## What changed this session

| Area | Change |
|---|---|
| The fold | Each domain's change requests stand in its `CR_0`, and web_contacts keeps `CR_1`. A contract keeps every sentence the owner accepted, unless a later change replaced it. Seven clauses are new, and each states a rule a later change had already set |
| The registry | 337 of its 344 files equal the files from before the fold, byte for byte. The other 7 bind a component each, and name its new check record. web_wallet, web_shop, and web_contacts built from scratch seal the identities they had |
| The federation | Version 0 pins web_contacts' release 0, and version 1 its release 1. SF-08, SF-09, SF-10 and SF-27 start on version 0 and upgrade |
| The scenarios and state cases | They run on the folded releases, so people act in the roles the owner gave them, and a contact waits for its notice. `run-scenario` and `run-state-cases` read `assign` and `role` on a step, as `run-federation-scenario` does |
| The planted defects | Each keeps its law and its mistake, and edits the folded text |
| `run_federation_cases.py` | Loses the two options no case needs: a seeded store, and a start on a named manifest version |
| web_fun's launcher | `serve.sh` shows each sign-in link on an outbox page, and gives the role to the cast's players. Before this change nobody could sign in |

## Build and tests

`conform.sh --clean` ran in the workspace on these changes, and all 94 of its checks
passed, over 666 behavior cases. Law coverage is 53 of 53, and RI-2 refuses all 84 planted defects. The run
started on uncommitted changes, so the next clean run has to prove that each regenerated file equals its
committed bytes.

## Gaps

1. **Some documents still describe the system before steps 2 and 4:** the READMEs, the runbook,
   `RELEASES.md`, the repositories' `ARCHITECTURE.md` files, and designs 1b and 2a. They wait until the
   key steps are done, as the owner asked. `DESIGN.md` is current (D158 to D162).
2. **The uniqueness proof leaves out deletes** (R19). Changing it needs a Lean checker, which this
   machine lacks. Runtime tests cover the store: a record that ends, changes its value or goes frees it.
3. **No live member uses an `on_record` grant.** G3's planted run therefore meets the workflow's guard.
4. **No governed exit.** `web_fun` stays standalone, and no member yet leaves the federation.
5. **One worker per process.** Two processes commit in different subdomains side by side. No pool of
   workers or partitions exists: the owner closed runtime scaling as outside the research.
6. **Confidentiality per record type.** Inspector standing covers the whole platform, and a request
   binding keeps plain values (R4).
7. **Platform release 1.** The builder selects platform release 0 only.
8. **A replay never repeats a list,** and the game's graph page waits for `serve`.
9. **Deferred usability:** a page that lists the mail web_mail_client sent. The shop still names
    items, units and orders by record number.
10. **No rule stops a person acting on their own record,** such as the contacts administrator accepting
    their own KYC (R3).
11. **All domain actors still declare `declared_name`,** though the web interface proves an address by
    a mailed link (R1). Some contract sentences also describe the system before roles, sign-in links and
    cancelled orders, such as web_shop's `term.stage`. The fold kept them, because no later change had
    replaced them. Group 5.2 rewrites them.
12. **No run replaces a domain owner** (design 2c §9.4). The design says who co-signs.
13. **One store engine.** The runtime stores records in SQLite only. A JSON store could return beside
    it behind the same `RecordStore`, chosen by an operator flag or a platform answer.
14. **Some platform fixtures are stale.** The checks of runbook §5 run outside `conform.sh`, and nobody
    noticed. Four parity cases plant into text or a component the platform no longer has, two more
    parity cases miss the row they expect, and two baseline cases expect a refusal that no longer comes. The same
    cases fail on the last commit. Construction and the Python checker agree on the 80 parity cases that
    run.

## Open questions for the owner

None. The owner accepted all six recommendations in Section 9 of the plan, the four change requests of
step 2, and the folded change requests of step 4.

## Next

1. Group 5.1 of the plan: the kinds, the bindings and the enforcement rows (R12, R18, R23, R27 to R33).
2. Groups 5.2 to 5.5, each with a regression of its own.
3. Steps 6 and 7: the proof as built, and publication.
