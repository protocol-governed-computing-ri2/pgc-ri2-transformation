# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-19 · sweep 3 closes: a person sees their own wallets through one server

### Where RI-2 stands

1. **The eight state workflows alone read and change records** (D104). `web_contacts`, in
   `pgc-ri2-conformance`, runs every operation through them, with no component.
2. **The commit is authoritative** (D105 to D111). A commit checks the store's revision under its
   lock, and a request identity makes a retry safe.
3. **The instance 7 review is answered** (D112 to D121). Each run returns one public response, built
   from its egress, so no stored field leaks.
4. **One web interface serves the whole system** (D122). A person signs in by name and sees only the
   operations their name may call.
5. **The pair closed** (D131 to D135). Replay keys on the run, forget works at every stage, the
   notice carries its words, and the federation has an HTTP link.
6. **web_wallet joined the federation** (D136, D137). `web_wallet` is the third member, under its own
   authority. `web_contacts` enrolls a person there after KYC, and the person gets three wallets.
7. **Sweep 3 closed** (D138 to D140). A person sees their own wallets, one server serves every
   member, and KYC can be rejected.
8. **`conform.sh` is the regression.** It builds all three members and runs the federation on
   manifest version 4.

### The owner's request

- The owner asked to close sweep 3 properly with three items, then do sweep 4, then close slice 2.
- Sweep 3's three items are built, all in the workspace and uncommitted.
- web_shop stays unconnected to wallet balances.

### Earlier work that still holds

- **web_wallet CR_0 (D136).** The domain claims its own authority, and the owner approved it as "the
  web_wallet domain owner". The identity subdomain keeps one record, the user. Its User_ID is a keyed
  address the store assigns, and it holds web_contacts' reference for the person as a unique field.
  Three listeners on `user enrolled` open an ETH, a BTC and a USD wallet. A wallet's address is an
  opaque account number until key handling arrives.
- **web_contacts CR_3 (D137).** The administrator's `accept KYC` moves a registered contact to the
  stage KYC accepted, records the KYC grounds, and in the same commit asks web_wallet to enroll the
  person under web_contacts' reference. No forget request goes to web_wallet. Once web_contacts
  forgets the contact, nobody can work out its reference again.
- **Simplifications that stay.** No platform state workflow writes a link or finds a record by a
  unique field, and a create step checks no reference. So web_wallet's own forget and the operator's
  User_ID check wait, and a state step writes no fixed values (`sets`).

### Sweep 3 (D138 to D140)

1. **A person sees their own wallets (D138).** A person signs in once, by email, on trust.
   - web_wallet's B-4 person actor names `signs_in_through: {from: web_contacts, service: pseudonym}`.
     The actor artifact carries `web_contacts::DBSC_PSEUDONYM`.
   - When a person opens web_wallet's pages, the web edge asks web_contacts' new interactive service
     `pseudonym` with the sign-in name. It asks on web_wallet's behalf and under the manifest's
     permit. web_wallet then sees the person only under web_contacts' reference for them.
   - web_contacts' new operation `give pseudonym` finds a contact at KYC accepted by current email.
     Its reply gives only web_wallet's own reference. A reply that declares `reference` gives the
     asker's own reference for the one record the run found.
   - web_wallet CR_1 adds `list my wallets`, with the public name `wallet.my_wallets` and the page
     link "My wallets". Its B-5 names `account: true`, so the platform finds the caller's account:
     the user whose contact reference is the caller's name. The list shows only the wallets that user
     owns (`object_owner: user` on the wallet).
   - A person with no wallet, the wallet operator and web_contacts get "Not authorized."
   - The wallet workflow never reads a reference. web_wallet's store holds no email address.
2. **One web interface serves every member (D139, plan decision 9).** Under `--federation` with no
   `--peers`, one `serve` process relays, raises due time events and delivers for every member it
   serves, between requests. `pgc-ri2-conformance/testdrive.sh` now runs one server on
   `127.0.0.1:7879` for all three members.
3. **KYC rejected (D140).** web_contacts CR_4 adds `reject KYC` (administrator only), a new stage KYC
   rejected, and a record of the KYC grounds. Verify answers yes after either decision. Forget and
   list take the new stage. The new federation case SF-21 shows that a rejected applicant gets no
   enrollment and no wallet.

### Platform and tool changes

- The domain template's B-5 gains `account`, and its B-4 gains `signs_in_through`. CR_SCHEMA is
  regenerated and every ledger is projected again. Approvals stay as they were, except web_wallet's.
- `PPKC_ACTOR` gains `signs_in_through`. Law F7 in `PPKC_FEDERATION_MANIFEST` counts such an actor as
  asking the service, and construction's `check.rs` does the same.
- These are platform policy changes, so the genesis resealed. Every later CR diff, domain and
  federation, now points at the new release heads and manifest identities: CR_1 to CR_4 of
  web_contacts, CR_1 and CR_2 of web_mail_client, CR_1 of web_wallet, and federation changes 1 to 4.
- The store lets a run with no account (an event run) name an owned record's owner. An operation that
  names no account reaches every record. Only an operation that names `account` looks one up.
- The run-case generator and `check_cr` model the account refusal.
- `build.py` skips a missing implementation folder.
- Federation change 4 pins web_contacts.4, web_mail_client.2 and web_wallet.1. It permits web_wallet
  to ask web_contacts for `pseudonym`.

### Approvals for the owner to confirm

- web_contacts CR_4 package `473cc04891c530992936d5390da4b68f219e8a8d146e3d222435683a1eeed627`.
- web_wallet CR_1 package `8a6cc68fe61a0ee9bc705c726a079483fc68b56e8fba1ba8aac354463289744e`.

### conform.sh

- web_contacts builds release 3 from a copy and release 4 from the dossier.
- web_wallet builds release 0 from a copy and release 1 from the dossier, with its CR_1 checks.
- The federation runs on manifest version 4, and the cases run SF-01 to SF-21.
- A new front-door check drives one server through registration, KYC, a person's own three wallets, a
  refusal for a person with no wallet, the operator's full list, and a store check that web_wallet
  holds no email. It passes 9 of 9 in the scratch run.

### Build & Test Status

- Claude verified these in a fresh scratch store. The owner has not yet run `conform.sh` on them.
  - Every chain rebuilt on the new genesis and matched a build from scratch.
  - Federation cases: 20 of 20.
  - Link cases: 6 of 6.
  - Front door: 9 of 9.
  - Rust tests pass: execution 5, 12 and 53; construction 2.
  - Federation ledger: 4 of 4 answered.
- Checkpoint 3 is "the three members pass `conform.sh --clean`, and a person can register, pass KYC
  and see their wallet in the browser". It is met once the owner's conform run passes.

### Open Issues

- The owner runs `conform.sh`. Only the commit check should fail on the first run, for the
  regenerated files in `pgc-ri2-conformance` and `pgc-ri2-platforms`.
- The owner commits, then confirms the two approvals above.
- The pair's earlier approvals stay on the owner's list: web_contacts CR_2 (`ebb77379…`) and
  web_mail_client CR_2 (`8ed1846e…`).
- The link carries no TLS, so it stays on one host.
- The wallet notice, real ETH and BTC addresses from keys, forget inside web_wallet and the
  operator's User_ID check remain. The last two wait for state steps that find a record by a unique
  field and check a reference. `sets` waits too.
- The platform ledger owes the three confidentiality gaps: a store kept apart by record type,
  standing per record type, and traces that keep an identifier's keyed digest.

### Next Session Should Start With

1. The owner runs `conform.sh --clean`, commits, confirms the two approvals, and test-drives with
   `testdrive.sh --fresh`.
2. Sweep 4, per `doc/SLICE_2_PLAN.md`.
   1. web_shop joins and serves only a registered customer.
   2. web_fun joins, upgrades and leaves through a governed exit. Cases cover pending work and
      refusals after exit.
   3. `pgc-ri2-domains` and `pgc-ri2-federations` retire after their useful defects and cases move.
   4. The design batch: designs 2a, 3b, 3c, 3d, 4b and 1b, and `DESIGN.md`.
   5. The roadmap closes slice 2.
   6. Checkpoint 4 needs `conform.sh --clean` to pass twice, through the five-member manifest and the
      exit manifest.
3. Then close slice 2.

**Rules for this work.** The owner runs `conform.sh` and other full test runs in the workspace and
pastes back the result. Claude makes the changes and gives the commands. Sonnet subagents do
mechanical work: regeneration, `conform.sh` wiring and the SOTU. Opus keeps CR design, kind contract
rules and refusal diagnosis. Read the workspace `CLAUDE.md` first. Edit no tracked file while
`conform.sh` runs. An edit to a generator in `tools/lanes/`, to `DOMAIN_LEDGER_TEMPLATE.md` or to
`DOMAIN_LEDGER_LAWS.md` moves every derivation record. Commits are the owner's, with no co-author
line. A platform change seals a new genesis, so each later CR's diff needs a rebase after the first
run, and each federation change's baseline names the manifest version before it.
