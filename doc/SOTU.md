# RI-2 handoff · Instance 9 is published

## Where RI-2 stands

Instance 9 is published, and every repository works on `dev/10`. `.github/INSTANCES.md` lists
instance 9's snapshots, components and results.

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

**Conformance.** `pgc-ri2-conformance/conform.sh --clean` passes 116 of 116 checks in about four
minutes, one run at a time: 1411 behavior cases, 28 of 28 planted defects, 58 of 58 removed rules
noticed, and law coverage 8 of 50 (T3, U1, U2, U3, F1, F3, F5, F6). `testdrive.sh` drives the head
manifest in the browser, on the stand-in mail server or a real Gmail mailbox.

## Gaps

1. **Law coverage is 8 of 50.** The other 42 laws have no planted defect.
2. **F4 has no defect.** No member takes another member's event yet.
3. **No governed exit.** `web_fun` stays standalone, and no member yet leaves the federation.
4. **One worker per process.** Each subdomain keeps its own SQLite database, lock and chain, so two
   processes commit in different subdomains side by side. No pool of workers or partitions exists:
   the owner closed runtime scaling as outside the research.
5. **Confidentiality per record type.** Each subdomain has its own database, but inspector
   standing covers the whole platform, and a request binding keeps plain values.
6. **Platform release 1.** The builder selects platform release 0 only.
7. **A replay never repeats a list,** and the game's graph page waits for `serve`.
8. **Four roadmap questions** name slice 2 and remain unanswered. The owner assigns each to a
    later slice.
9. **Deferred usability:** a page that lists the mail web_mail_client sent. The shop still names
    items, units and orders by record number.
10. **No grant forbids self-service.** A grant can hold a person to their own record, and the cases
    refuse a person acting on another's. No rule yet stops a person acting on their own record, such
    as the contacts administrator accepting their own KYC.
11. **Four members' actors still say identity is taken on trust.** web_mail_client, web_wallet,
    web_shop and web_fun describe their `identified_by` as awaiting login. Each member's next CR
    restates it for sign-in by link, as web_contacts' CR_5 did.
12. **No run replaces a domain owner.** The owner's acceptance of slice 3 decision 1 says a run
    that the federation steward co-signs does it. RI-2 offers no such run yet (design 2c §9.4).
13. **One store engine.** The runtime stores records in SQLite only. A JSON store could return
    beside it behind the same `RecordStore`, chosen by an operator flag or a platform answer.

## Next

Slice 3 is done. The roadmap names no slice 4 yet: the owner picks the next work from roadmap §4,
*What waits*, or from the gaps above. Candidates that serve the research: law coverage beyond 8 of
50, F4's planted defect, a governed exit for `web_fun`, and the four members' `identified_by` text.
