# RI-2 handoff · The final baseline runs on one node or many

## Where RI-2 stands

Instance 9 is published, and every repository works on `dev/10`. `.github/INSTANCES.md` lists
instance 9's snapshots, components and results.

**The documents.** RI-2 keeps no design documents (D201). The standard states every general rule. RI-2's own choices sit in each
repository's `ARCHITECTURE.md`, the snapshot's `SPECIFICATION.md`, and the documents the README of
`pgc-ri2-transformation` lists. `catalogs/MODEL_RULES.md` lists the model's 122 rules. The model asked 37 changes of RI-2, R1 to
R37. RI-2 implements all but R8 and R35 to R37, and R4 beyond its marks. `ROADMAP.md` names what each of these waits for.

**The plan.** The rebaseline is closed. `ROADMAP.md` lists what publication still needs, and RI-2 changes only
for that work.

**The standard.** Parts I to VII of `v2` are drafted and pushed on the standards repository's `v2-draft` branch,
with every ruling the owner made. The owner locked the text at Change 36, and RI-2 follows it (D200, D205). Part 0 is done too: one document makes the case, *A Gentle Introduction* takes in the model's story, and the annex is
gone. The adoption advice is `MIGRATION_AND_ADOPTION.md`, here in `doc/`.

**The platform.** Every domain and the federation run on `signed_federated` (D197). Its release 0 seals genesis in three
snapshots, policy, behavior and binding, with the binding seal `signed_federated.0:binding` `b282e99a…`. The operator
signs every snapshot, and each node verifies the signature. The build makes the operator's key once, in
`signer/`, and the tools find it (D199). The platform promises things about roles, and each start checks them (D198).
`local_unsigned` stays as an example, and nothing runs on it.

**The final baseline.** Both parts are done. A deployment file names each node, its address, and the roles and members
it runs, and `serve --deployment <file> --node <name>` starts one (D202). Members on different nodes talk over TLS 1.3, and each
proves itself with its own key pair. The federation's story leaves the same records on one node and on two.

**The kinds** (D163). The vocabulary holds 57 kinds. It gives each one a level, a road, a concept and a
category, and a track to each of the 50 that people or generators write. Each concept has one
definition, `PPKD`. Construction counts relations and the members of
each aggregate (D164). The platform offers components *doors*, and names each outside system it
reaches (D169). Each binding says why its component is believed fit (D170).

**The rules** (D165). Each rule has one name, one condition and one home. The 27 constitutions hold 430
rows at revision `v2`. `PPCN_MODEL_RULES` holds two rules of RI-2's own. 21 rows wait,
and each says for what.

**Change requests.** The owner states each domain in contract CRs: a parent,
`CR_<n>_PARENT_<DOMAIN>.md`, one child contract per workflow and a translation. Every binding clause
carries a permanent name, such as `register_contact/rule.valid_names`. The machine projects the
ledger and the decision log from the contracts. Each domain holds one change, `CR_0`. web_contacts holds
a second, `CR_1`, so RI-2 shows a full ledger beside a diff and upgrades a filled store (D162). Once an
instance publishes a release, its change requests never fold (D150), and every new requirement goes
into a later CR.

**The policy of a domain** lists its business capabilities, and construction refuses a workflow the list
leaves out (D166). A record type lists its moves, and each move belongs to one workflow that claims it
(D167).

**The grant set.** Each workflow has one `DEGS_<WORKFLOW>` in the domain binding track. It grants each path
by which the workflow may start: the command, with the people and roles it admits and the facts it needs
about them; and each event, request, reply and deadline. A grant carries the name of its path (D168). The
runtime starts a run only through a grant, and each run's rules name it. A member never starts a workflow
by command (D175).

**Who a caller is** (D173, D174). Each actor of a domain has an identification, which says how the
platform knows them and which facts that proves. The runtime proves the facts a grant needs before it
looks at the caller's role or their inputs. A caller who only states a name starts nothing.

**Principals and roles**. A person signs in by link: the server mails a one-time link
to the address they give, and only opening it starts a session (D153). Every member declares its
actors by kind: a person, a member or a role. The domain owner assigns and revokes each role, with
`roles assign` and `roles revoke` or on the People and roles page (D154), and the platform checks
every separation. The constitution keeps two roles apart, or keeps a role's holder from acting on their
own record (D176). Each execution record names the principal, as the member's own reference, and the
role.

**Late, repeated and failed work** (D177 to D181). Each path that waits for an event or a reply answers for
every state it can find its record in. A request identity lasts 30 days, and the platform refuses a later
repeat. Every attempt of a run shares one identity, so a retry never repeats an outside change. A change
nobody can confirm ends in an outcome that says so. No circle of automatic starts runs without a
deadline or a person.

**What people may see** (D182 to D184). A record type marks its protected fields by class. The constitution
states who may learn each class or each telling outcome, about whom, and why. Construction refuses a workflow
that shows a protected value without such a disclosure. A person registers only the address they signed
in with, so a stranger learns nothing about anybody else's address.

**What a change may do** (D185, D186). Construction compares each record type with the release before it, and
refuses a change that a stored record does not meet. A domain's change never edits a declaration of the
platform.

**What proves each rule** (D188). `tools/lanes/check_model_rules.py` joins the model's 122 rules with the
constitutions and the laws. 105 hold, 11 hold in part and 6 wait, each for a named reason.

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
through the requests the manifest permits. One node runs all four members, or several nodes share them
over the encrypted link (D202). The federation scenario tells a story over ten cast people, and its stores seed
each test drive (D155).

**Conformance.** `pgc-ri2-conformance/conform.sh --clean` runs one regression at a time, in about
four and a half minutes. Each law has a planted defect that the build refuses at its declared stage, under the
rule the case names. The ledger laws start from a planted breach in a copy of a contract CR
(`CR_DEFECTS.json`). The construction laws start from a planted generator edit
(`BUILD_DEFECTS.json`), and O1 from a planted kind definition. The regression also runs the platform's own
checks, and checks that each proof a constitution cites is a test that exists (D172). `testdrive.sh`
drives the head manifest in the browser, on the stand-in mail server or a real Gmail mailbox.

## What changed this session

| Area | Change |
|---|---|
| Standard | Parts II to VII drafted, and the owner's rulings applied. The standards repository's local `SOTU.md` holds the ordered action items |
| Inspector, **Authorization** page | Two views, both about people. One shows what each person, role and member may run, and the records they may create, read, update and delete. The other shows who proposes, who decides and who may look. Each view lists the gaps in the declarations |
| Inspector, other pages | **Atoms** is now **Workflows**, with each workflow's start paths and changes. The explorer shows what the store holds, and keeps the chosen page when the reader changes release |
| `v2` | Every requirement of the draft has a row. Three constitutions join, two take new names, and *link type* is now *relation type*, `DPRL` (D200) |
| Documents | `design/` is gone. Each section went to the standard, an `ARCHITECTURE.md`, `SPECIFICATION.md` or `doc/`, and every citation follows (D201) |
| Deployment | The deployment file, the encrypted link, and one start command (D202). `web/deployment/` holds the two files the regression plays |
| Pages | A person who may act in several ways picks one, so an administrator who is also a contact can forget someone else (D203) |
| Records | A closure failure names what was missing, and why (EN-8, D204). Each execution record names the node that ran it |
| Locked text | Construction refuses two paths of one workflow that take the same trigger, and the rows for IA-8 and IA-13 speak of attempts (D205) |
| Field Guide | A draft guide to working on RI-2, parked in `doc/FIELD_GUIDE.md`. The owner decides who uses it, when, and where it belongs |

## Build and tests

`conform.sh --clean` ran on the uncommitted change that follows the locked `v2` text (D205), and all 114 of its checks
passed, over 697 behavior cases. Law coverage is 77 of 77, and RI-2 refuses all 127 planted defects of the domains and the federation.
Construction and the Python checker agree on every parity case, and each condition refuses a planted defect.
The next run, from clean commits, proves that every regenerated file equals its committed bytes.

## Gaps

1. **The regression runs no Lean.** It refuses a changed proof until someone checks it and writes its new
   digest into `proofs/PREMISES.md`.
2. **No live member uses an `on_record` grant.** G3's planted run therefore meets the workflow's guard.
3. **No governed exit.** `web_fun` stays standalone, and no member yet leaves the federation.
4. **One worker per process.** Two processes commit in different subdomains side by side. No pool of
   workers or partitions exists: the owner closed runtime scaling as outside the research.
5. **Disclosures hold at construction alone** (R4). Nothing yet follows a protected value into logs, queues or
   kept answers. Inspector standing covers the whole platform, and a request binding keeps plain values.
   web_contacts' readable file holds every field, and whoever runs the platform can open it.
6. **Platform release 1.** The builder selects platform release 0 only.
7. **A replay never repeats a list,** and the game's graph page waits for `serve`.
8. **Deferred usability:** a page that lists the mail web_mail_client sent. The shop still names
    items, units and orders by record number.
9. **An erased person's own wallets.** web_wallet erases its reference when it forgets a user, so nobody
    can then tell whose closed wallets they were, and no separation applies to them.
10. **A test drive's sign-in proves nothing.** Its outbox page shows every mailed link, so only the owner
    runs one.
11. **No run replaces a domain owner** (CA-18). The standard says who signs.
12. **One store engine.** The runtime stores records in SQLite only. A JSON store could return beside
    it behind the same `RecordStore`, chosen by an operator flag or a platform answer.
13. **RI-2 is narrower than the model in two places.** A workflow that changes the outside world may not
    rest on records, and a request may not name a shorter life than 30 days (D178, D179).
14. **The evidence obligation has a definition and no artifact.** The records it asks for wait (R35).
15. **The operator's acts sit in the delivery log,** and make no record of their own yet.
16. **An email change still tells whether an address is taken.** Only a registered person can ask, and the
    contract states it as a disclosure. `ROADMAP.md` holds the stronger design: the new address confirms
    the change.

17. **RI-2 declares five more requirements open.** AI-21 and EV-24 wait for evidence obligations and reviews. CA-14 and
    CA-18 wait for declared acceptance and a signed change of owner. EN-16 waits for what each check assumes. CO-10 and CO-13 hold in part. `ROADMAP.md` lists each.
18. **Some proposers accept their own work.** The envelopes name the platform architect as proposer and only acceptor of
    125 platform artifacts, and the federation steward as both for every federation artifact. No declared read shows this.
19. **The runbook still says *Atoms*** for the **Workflows** page. The next instance's release brings it current.
20. **Pages stay on their node.** They carry no encryption, so a node shows them on its own machine alone, and a person signs in on
    each node.
21. **No run used two machines.** The regression starts both nodes on one machine, with separate folders and addresses. Nobody has
    moved a member that holds records from one node to another.

## Open questions for the owner

The Field Guide's audience, use and place. It is parked.

The owner confirmed the wording of the platform's eight trust decisions: four bindings (the
condition evaluator, the keyed hash, and the two doors that observe and change an outside system), two
outside systems (the mail server and the local place), and the environment's clock and its operators.

## Next

1. Bring the runbook current and write the record of instance 10. The owner merges and tags.
2. Prepare the `v2` declaration in the standards repository. The owner merges `v2-draft`.
3. Make the repositories public.

**First action next session:** bring the runbook current for instance 10.
