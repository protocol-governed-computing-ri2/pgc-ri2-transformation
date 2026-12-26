# RI-2 handoff · The rebaseline's five groups are done

## Where RI-2 stands

Instance 9 is published, and every repository works on `dev/10`. `.github/INSTANCES.md` lists
instance 9's snapshots, components and results.

**The design.** The owner closed the model design. Design 1c explains the model in five layers:
Language, Rules, Specification, Execution and Binding (D190).
`catalogs/MODEL_RULES.md` lists its 122 rules, and designs 1a to 4d state the rest. The model asked 37 changes
of RI-2, R1 to R37. RI-2 implements all but R8, R19 and R35 to R37, and R4 beyond its marks.
`ROADMAP.md` names what each of these waits for.

**The plan.** `doc/REBASELINE_PLAN.md` says how RI-2 takes the model and proves it on the running system.
It is the only working plan, and RI-2 changes only through it. Steps 1 to 4 and groups 5.1 to 5.5 are done.

**The standard** follows RI-2. The proposal names Changes 20 to 23, and their text waits until RI-2
proves the model as built. Change 23 brings the model, its terms and its 26 invariants into the
standard as normative text. The owner decided that the model wins each conflict with `v1`, this once.

**The platform.** `local_unsigned` release 0 seals genesis in three snapshots, policy, behavior and
binding, with the binding seal `local_unsigned.0:binding` `800cbb31…`. Its answers fill three seeds.
`signed_federated` keeps its ledger, and seals no release yet.

**The kinds** (D163). The vocabulary holds 57 kinds. It gives each one a level, a road, a concept and a
category, and a track to each of the 50 that people or generators write. Each concept has one
definition, `PPKD`. Construction counts relations and the members of
each aggregate (D164). The platform offers components *doors*, and names each outside system it
reaches (D169). Each binding says why its component is believed fit (D170).

**The rules** (D165). Each rule has one name, one condition and one home. The 24 constitutions hold 385
rows, and `PPCN_MODEL_RULES` holds the rules that restate no requirement of the standard. 23 rows wait,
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

**Principals and roles** (design 2c §9). A person signs in by link: the server mails a one-time link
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
constitutions and the laws. 106 hold, 9 hold in part and 7 wait, each for a named reason.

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
three and a half minutes. Each law has a planted defect that the build refuses at its declared stage, under the
rule the case names. The ledger laws start from a planted breach in a copy of a contract CR
(`CR_DEFECTS.json`). The construction laws start from a planted generator edit
(`BUILD_DEFECTS.json`), and O1 from a planted kind definition. The regression also runs the platform's own
checks, and checks that each proof a constitution cites is a test that exists (D172). `testdrive.sh`
drives the head manifest in the browser, on the stand-in mail server or a real Gmail mailbox.

## What changed this session

| Area | Change |
|---|---|
| Safe changes | Construction judges a new release against the one before it (S14). The platform's answer to C11-2 now says so, and the owner confirmed it |
| The platform's declarations | Construction refuses a domain's change that also edits the platform (P6). It used to seal one |
| Records | The regression checks every evidence record it writes (D187). The check found two faults in the runtime, and both are fixed |
| The model's rules | One catalog lists all 122, and one tool says what proves each |
| The documents | Designs 1a to 4d, the architecture files, the READMEs, the runbook and `CLAUDE.md` state the model and use its names (D189). Design 4b describes the contracts, and design 3e is new: evidence, privacy and trust |
| The working lists | `doc/model/` is gone. The designs, the catalog and the kind definitions hold its content, `ROADMAP.md` holds what waits, and the uniqueness proof sits in `proofs/` |
| The layers' names | Layer 1 is now Language and layer 4 Execution, in designs 1a to 1c (D190). Business intent and requirements are the model's inputs. No artifact changed |
| The ledger template | It calls an answer to O-6 or O-7 the owner's grant. No contract changed, and every approval holds |

## Build and tests

`conform.sh --clean` ran in the workspace from clean commits, and all 111 of its checks passed, over
697 behavior cases. Law coverage is 77 of 77, and RI-2 refuses all 126 planted defects of the domains
and the federation. Construction and the Python checker agree on all 109 parity cases, and each of
the 88 conditions refuses a planted defect. Every regenerated file
equals its committed bytes. The layers' new names came after that run, and change documents alone.

## Gaps

1. **web_contacts' `CR_0` still says "state workflow" three times.** The text binds, so a new wording needs the
   owner's approval. Design 1b maps the name to *state operation*.
2. **The uniqueness proof leaves out deletes** (R19). Changing it needs a Lean checker, which this
   machine lacks. Runtime tests cover the store: a record that ends, changes its value or goes frees it.
3. **No live member uses an `on_record` grant.** G3's planted run therefore meets the workflow's guard.
4. **No governed exit.** `web_fun` stays standalone, and no member yet leaves the federation.
5. **One worker per process.** Two processes commit in different subdomains side by side. No pool of
   workers or partitions exists: the owner closed runtime scaling as outside the research.
6. **Disclosures hold at construction alone** (R4). Nothing yet follows a protected value into logs, queues or
   kept answers. Inspector standing covers the whole platform, and a request binding keeps plain values.
   web_contacts' readable file holds every field, and whoever runs the platform can open it.
7. **Platform release 1.** The builder selects platform release 0 only.
8. **A replay never repeats a list,** and the game's graph page waits for `serve`.
9. **Deferred usability:** a page that lists the mail web_mail_client sent. The shop still names
    items, units and orders by record number.
10. **An erased person's own wallets.** web_wallet erases its reference when it forgets a user, so nobody
    can then tell whose closed wallets they were, and no separation applies to them.
11. **A test drive's sign-in proves nothing.** Its outbox page shows every mailed link, so only the owner
    runs one.
12. **No run replaces a domain owner** (design 2c §9.4). The design says who co-signs.
13. **One store engine.** The runtime stores records in SQLite only. A JSON store could return beside
    it behind the same `RecordStore`, chosen by an operator flag or a platform answer.
14. **RI-2 is narrower than the model in two places.** A workflow that changes the outside world may not
    rest on records, and a request may not name a shorter life than 30 days (D178, D179).
15. **The evidence obligation has a definition and no artifact.** The records it asks for wait (R35).
16. **The operator's acts sit in the delivery log,** and make no record of their own yet.
17. **An email change still tells whether an address is taken.** Only a registered person can ask, and the
    contract states it as a disclosure. `ROADMAP.md` holds the stronger design: the new address confirms
    the change.

## Open questions for the owner

None. The owner confirmed the wording of the platform's eight trust decisions: four bindings (the
condition evaluator, the keyed hash, and the two doors that observe and change an outside system), two
outside systems (the mail server and the local place), and the environment's clock and its operators.

## Next

1. Step 6: the proof as built. It takes the 9 rules that hold in part, and the 7 that wait.
2. Step 7: publication. The standard's `v2` draft then continues, with Change 23.
