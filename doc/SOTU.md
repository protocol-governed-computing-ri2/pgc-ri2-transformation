# RI-2 handoff · The model design is closed, and the rebaseline comes next

## Where RI-2 stands

Instance 9 is published, and every repository works on `dev/10`. `.github/INSTANCES.md` lists
instance 9's snapshots, components and results.

**The design.** The owner closed the model design. Design 1c explains the model in five layers.
`doc/model/` holds its exact lists, and `DESIGN_SCOPE.md` there lists the 37 changes the model asks of
RI-2. RI-2 implements none of them yet, and the paper tests checked the design alone.

**The plan.** `doc/REBASELINE_PLAN.md` says how RI-2 takes the model and proves it on the running system.
It also holds what slice 4 left open, so it is the only working plan.

**The standard** follows RI-2. The proposal names Changes 20 to 22, and their text waits until RI-2
proves the model as built.

**The platform.** `local_unsigned` release 0 seals genesis in three snapshots, policy, behavior and
binding, with the binding seal `local_unsigned.0:binding` `13881d98…`. The interaction binding sits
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
| `web_contacts` | 0 to 5 | Registration; the mail path; the wallet path: KYC, enrollment, the wallet notice and a forget that reaches `web_wallet`; the shop path; the contacts administrator as a role (`CR_4`); every workflow finds its contact by the current email (`CR_5`) |
| `web_mail_client` | 0 to 2 | The owner's inbox and the notices; the notice's words; the mailbox owner as a role |
| `web_wallet` | 0 and 1 | Identity and Wallet under an opaque User_ID; the wallet operator as a role |
| `web_shop` | 0 to 2 | The shop; a wallet holder joins and owns their orders; the shopkeeper and the warehouse as roles kept apart |
| `web_fun` | 0 and 1 | The Collatz game, standalone; the collatz user as a role |

**The federation `web`** seals five manifest versions: the mail path, the wallet path, the shop
path, each member's roles release, and contacts found by email. Members reach each other only
through the requests the manifest permits. One `serve` runs all four members, and two platforms join
over an HTTP link. The federation scenario tells a story over ten cast people, and its stores seed
each test drive (D155).

**Conformance.** `pgc-ri2-conformance/conform.sh --clean` runs one regression at a time, in about
four minutes. Each covered law has a planted defect that the build refuses at its declared stage,
naming the law. The ledger laws start from a planted breach in a copy
of a contract CR (`CR_DEFECTS.json`). The construction laws start from a planted generator edit
(`BUILD_DEFECTS.json`), and O1 from a planted kind contract. `testdrive.sh` drives the head manifest
in the browser, on the stand-in mail server or a real Gmail mailbox.

## What changed this session

Only documents changed, all in `pgc-ri2-transformation`. No code, artifact or test did.

| File | Change |
|---|---|
| `design/1c_design_model_layers.md` | New: the model in five layers, told through one small shop |
| `doc/model/LIST_1` to `LIST_5` | New: the exact kinds, rules, releases, runs and bindings behind design 1c |
| `doc/model/DESIGN_SCOPE.md` | New: where each design question went, and the 37 changes |
| `doc/model/proofs/` | New: the uniqueness proof, two searches and the script that runs them |
| `doc/REBASELINE_PLAN.md` | New. It replaces `MODEL_REALIGNMENT_PLAN.md` and `SLICE_4_PLAN.md` |
| `doc/PROPOSED_STANDARD_REVISION.md` | Drafts Change 19, and names Changes 20 to 22 as planned |
| `design/README.md`, `doc/ROADMAP.md` | Point to the new documents. The roadmap drops five questions the design answered |
| The analysis notes in `doc/model/` | Moved there from `doc/` |

## Build and tests

**Passing.** `conform.sh` ran into a scratch folder on clean repositories, before the last documents
changed. All 121 checks passed. Law coverage is 46 of 50: K6, G3, M5 and F4 have no planted defect yet.

## Gaps

1. **A release that drops a member event path does not seal.** Release 2 of the F4 trial fails with
   "leaf platform::PPAD … is kept by no release down the chain", at
   `pgc-ri2-snapshot/crates/format/src/accept.rs:191`. F4's defect waits for this fix.
2. **A forgotten person may stay enrolled at web_wallet** (R20). The enrollment must be parked and then
   released after the forget. This comes from reading the code, and no run has shown it.
3. **web_wallet keeps a forgotten user's wallets open, and web_shop keeps its customer record** (R21,
   R22).
4. **The uniqueness proof does not describe RI-2's store** (R16, R19). The store holds a unique value in
   every state, and it deletes records.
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

## Open questions for the owner

Section 9 of the plan holds six decisions, each with a recommendation. Step 2 needs two of them: what
happens to a late enrollment, and whether the shop keeps a forgotten customer's orders.

## Next

**Start with gap 1.** Find why release 2 fails its binding seal once release 1 holds a member event path,
and fix it in construction or in the chain check. Then restore the F4 work: the listener in TEST_CR_1 and
its removal in TEST_CR_2, `${<name>}` markers in `change_cases.py`, and
`web/verification/defects/MEMBER_EVENT_DEFECTS.json`, checked in the release test.

Then finish step 1 of the plan: the run cases for K6, G3 and M5, and web_fun's data. Step 2 follows, with
unique values first and forgetting a person second.
