# RI-2 handoff · 2026-12-23 · Instance 8 is published; slice 3 is done

## Where RI-2 stands

Instance 8 is published, and every repository works on `dev/9`. `.github/INSTANCES.md` lists
instance 8's snapshots, components and results.

**The platform.** `local_unsigned` release 0 seals genesis, with the binding seal
`local_unsigned.0:binding` `f1002f8d…`. `signed_federated` keeps its ledger, and seals no release
yet. Both platform ledgers admit the security binding, `DESB`.

**Change requests.** The owner states each domain in contract CRs: a parent,
`CR_<n>_PARENT_<DOMAIN>.md`, one child contract per workflow and a translation. Every binding
clause carries a permanent name, such as `register_contact/rule.valid_names`. The machine projects
the ledger and the decision log from the contracts, and draws five diagrams beside each parent.
`catalogs/` holds the rules and the templates: `CR_AUTHORING_GUIDELINES.md`, `CR_PARENT_TEMPLATE.md`,
`CR_CHILD_TEMPLATE.md` and `CR_SCHEMA.md`. A published release's change requests never fold
(D150), so every new requirement goes into a later CR.

**The security binding.** Each workflow has one `DESB_<WORKFLOW>` in the domain binding lane. It
grants each way the workflow may start: the command, with the actors it admits, its condition,
refusal, account and owned records; and each event, request, reply and deadline, with the owner's
reason. Construction checks laws T3, U1, U2 and U3. The runtime starts a run only through a grant,
and each run's rules name it, as in `web_wallet::DESB_ENROLL_USER#request_enroll`.

**The members.** Each member runs under its own authority. The binding seal is the snapshot that
runs.

| Member | Releases | What it holds |
|---|---|---|
| `web_contacts` | 0 to 3 | Registration (`CR_0`); the mail path: registration waits for its notice, and a person may be forgotten at every stage (`CR_1`); the wallet path: KYC, enrollment, the pseudonym, the wallet notice and a forget that reaches `web_wallet` (`CR_2`); the shop path: it vouches to `web_shop` for a wallet holder (`CR_3`) |
| `web_mail_client` | 0 and 1 | The owner's inbox, the notice and the wallet notice (`CR_0`); the notice's words (`CR_1`) |
| `web_wallet` | 0 | Identity and Wallet: an opaque User_ID per person, a person's own wallets, a wallet opens only under a known User_ID, and the forget from `web_contacts` |
| `web_shop` | 0 and 1 | The shop (`CR_0`); a wallet holder signs in through `web_contacts`, joins the shop and owns their orders (`CR_1`) |
| `web_fun` | 0 | The Collatz game, subdomain `collatz_conjecture`, standalone |

**The federation `web`** seals three manifest versions, one per path. Version 0 is the mail path,
version 1 adds the wallet path, and version 2 adds the shop path under four authorities. Members
reach each other only through the requests the manifest permits. One `serve` runs all four
members, and two platforms join over an HTTP link.

**Conformance.** `pgc-ri2-conformance/conform.sh` is the regression. It builds each member's chain
one CR at a time, proves each later release equals a build from scratch, then seals and runs the
federation. The owner's last `--clean` run passed 89 of 89 checks: 863 behavior cases, 28 of 28
planted defects, 58 of 58 removed rules noticed, and law coverage 8 of 50 (T3, U1, U2, U3, F1, F3,
F5, F6). The suite also runs the release test, the web interface probe and `web_shop`'s scenario.
`testdrive.sh` drives the head manifest in the browser.

**What `dev/9` adds, for people who use the federation.**
- Each subdomain keeps its records in a SQLite database of its own, `data/<domain>/<subdomain>.db`,
  with its own trail, revision check and chain of execution records (D157). A commit checks only
  what its run read, and the database's unique indexes refuse a broken rule. `show_store.py` prints
  a whole store, and `conform.sh` takes one run at a time and runs in about four minutes.
- Every subdomain has a view beside its store, such as `web_wallet/wallet.json`, and only a caller
  who may list all of a subdomain's records opens it on a page (D151).
- The federation scenario tells a story over ten cast people: registrations, KYC accepted and
  rejected, wallets, a changed email, a forgotten person, shop stock and orders at each stage. Its
  stores and views land in `data/federations/web/`, and each new test drive starts on them as its
  seed. A drive keeps what people change until `--fresh` reseeds it or `--empty` clears it (D155).
- The drive's mail works: `testdrive.sh --gmail` reaches a real Gmail mailbox, and the stand-in
  starts with letters, delivers mail to itself and writes every message it sends to
  `data/drive/mail_sent.json`.
- Every member declares its actors by kind: a person, a member or a role. Bhash Ganti owns every
  member, and only the owner assigns or revokes a role, with `roles assign` and `roles revoke`. The
  store keeps each holding under the member's own reference for the person, and each change writes a
  `role_change` record. web_shop keeps the shopkeeper and the warehouse apart.
- A person signs in by link: the server mails a one-time link to the address they give, and only
  opening it starts a session. The drive's outbox page shows each link, since the cast's
  `@omnibachi.org` addresses have no mailbox. A person acts in every role their member's store says
  they hold. A domain's owner assigns and revokes each holding on the People and roles page, and the
  platform checks every separation (D154). Each execution record names the principal, as the member's reference, and the role.
  Federation version 3 pins each member's roles release, and its scenario starts with the owner's
  assignments. A service with nothing for a person names the roles it serves.
- Since web_contacts' release 5, every workflow on an existing contact takes the contact's current
  email address, never a record number. Federation version 4 pins that release (D155).
- The interaction binding sits in the platform binding lane as `PEIB`, filled from a third seed,
  `SEED_BINDING_<platform>`. The transports stay in domain behavior. On `dev/9` the genesis binding
  seal is `local_unsigned.0:binding` `13881d98…` (D156).
- `.github` holds only the organization's shell. The runbook lives in `pgc-ri2-transformation/doc/`,
  and the process tools in `tools/release/` and `tools/evidence/`, with one `cut_instance.sh <N>`.
- Every execution record matches the platform's evidence definition, which names `run`, `principal`
  and `role`.
- `conform.sh --clean` passes 116 of 116 checks on `dev/9` with federation version 4.

## Gaps

1. **Law coverage is 8 of 50.** The other 42 laws have no planted defect.
2. **F4 has no defect.** No member takes another member's event yet.
3. **No governed exit.** `web_fun` stays standalone, and no member yet leaves the federation.
4. **One worker per process.** Each subdomain keeps its own SQLite database, lock and chain, so two
   processes commit in different subdomains side by side. No pool of workers or partitions exists:
   the owner closed runtime scaling as outside the research.
5. **Confidentiality per record type.** One domain shares one store, inspector standing covers the
   whole platform, and a request binding keeps plain values.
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

## Next: instance 9

Slice 3 is done. Part A, principals and roles, holds Checkpoint A: every execution record names a
principal and a role, a drive signs a person in by link, and the People and roles page assigns and
revokes a role. Part B gives each subdomain its own SQLite database, revision check and chain of
execution records (D157), and the owner closed the rest of runtime scaling. Next comes the cut of
instance 9, after the runbook and the process documents come current. The slice's working notes in
`doc/`, `SLICE_3_PLAN.md`, `STORES_PER_SUBDOMAIN.md` and `CHAIN_AND_IDENTIFIERS.md`, go with the cut.
