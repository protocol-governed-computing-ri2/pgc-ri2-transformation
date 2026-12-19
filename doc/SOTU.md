# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-19 · web_wallet joins the federation: KYC enrolls an opaque user with three wallets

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
6. **web_wallet joins the federation** (D136). `web_wallet` becomes the third member, under its own
   authority. `web_contacts` enrolls a person there after KYC, and the person gets three wallets.
7. **`conform.sh` is the regression.** It now also builds web_wallet and runs the federation on
   manifest version 3.

### The owner's request

- The owner asked for a recap of web_wallet with two requirements.
  1. A separately authorized workflow ties an opaque user in web_wallet's identity subdomain to a
     web_contacts contact. The real person-to-user mapping stays private from web_wallet users and
     web_contacts users.
  2. Each opaque user holds several wallets. The plan is three: ETH, BTC and USD (fiat, default US
     dollars).
- web_shop stays unconnected to wallet balances.
- The owner asked for KISS in one sweep.

### web_wallet CR_0 (D136)

- The domain claims its own authority. The owner's approval reads "the web_wallet domain owner". The
  package is `216b2ebe9ff2626657bcc79b9375968ca3827bcd75d2e68ea451f909f6d0321f`.
- The operations are:
  - `enroll user`: web_contacts only.
  - `open wallet`: the operator, with a kind.
  - `open ETH wallet`, `open BTC wallet` and `open USD wallet`: each starts from a listener on
    `user enrolled`, and the wallet operator may also call each.
  - `list wallets`: the operator.
- The identity subdomain keeps one record, the user.
  - Its User_ID is a keyed address the store assigns.
  - It holds web_contacts' reference for the person as a unique field. A second enrollment gets
    "This person is already enrolled."
  - No other record ties a User_ID to a person. Only web_contacts can work out which contact a
    reference names.
- Three listeners start three operations, because one workflow takes one delivery per event.
  - Each operation takes `kind` as an optional entry whose `when_empty` is its own kind.
  - A rule refuses any other kind, with "This operation opens only ETH wallets." (or BTC, or USD).
  - A state step writes no fixed values yet, so `sets` waits.
- A wallet's address is an opaque account number until key handling arrives. A later change derives a
  real ETH or BTC address from a key. USD gets an account number, never an ETH address.

### The simplifications the build forced (CR_0's Q9)

- The draft's enrollment record and enrolled-as link are gone. No platform state workflow writes a
  link, and no step finds a record by a unique field.
- web_wallet's own forget operation waits for a step that finds a record by a unique field.
- The "No user has this User_ID." refusal is gone, because a create step checks no reference yet. The
  operator types a User_ID with care. Enrollment always opens wallets under a user that exists.

### web_contacts CR_3

- The owner's approval reads "the web_contacts domain owner". The package is
  `fcdda7680be9dee54f1823af06de511e60d9429dcf1b3f09db33627d81531dc4`. The baseline is web_contacts
  release 2, head `e7fc06f0…`.
- The new workflow `accept KYC` belongs to the contacts administrator only.
  - It moves a registered contact to the new stage KYC accepted.
  - It records the KYC grounds.
  - In the same commit it asks web_wallet to enroll the person under web_contacts' reference.
- Forget, list and verify take the new stage. Changing the email still starts from registered (Q9.7).
- No forget request goes to web_wallet. Once web_contacts forgets the contact, nobody can work out its
  reference again.
- A check that the person chose a wallet before KYC waits for a guard that compares a field with a
  fixed value.

### Federation change 3

- The dossier is `pgc-ri2-conformance/conformance/dossier/CR_3_DIFF_CONFORMANCE.md`. Its baseline is
  manifest version 2 (`9935d917…`).
- It pins web_contacts.3 and web_mail_client.2, adds web_wallet.0, and permits web_contacts to
  web_wallet `enroll`.
- Manifest version 3 seals under three authorities.
- The new case SF-20 runs the whole path.
  1. A person registers with a wallet, and the notice completes the registration.
  2. The administrator accepts KYC.
  3. web_wallet enrolls the user and opens one ETH, one BTC and one USD wallet.
  4. web_wallet's store holds no name, address or KYC grounds.
- `run_federation_cases.py` gained two checks, `count` and `store_holds_no`.
- SF-13's link case now posts as the stranger "web_shop". It also posts from the real peer
  web_wallet, which the manifest permits no notice request.

### conform.sh

- A new web_wallet stream numbers CR_0, checks it clean and builds release 0 in place.
- web_contacts builds release 2 from a copy and release 3 from the dossier.
- The federation runs on manifest version 3. Version 1 still goes in as `--earlier`.

### Build & Test Status

- Claude verified these in scratch builds. The owner has not yet run `conform.sh` on them.
  - web_wallet release 0: 17 of 17 run cases.
  - web_contacts releases 0 to 3: each matches its recorded head, and release 3's run cases pass.
  - Federation cases: 19 of 19 on the "one" transport.
  - Link cases: 6 of 6 in 37 s.
  - Planted federation defects: 8 of 8.
  - Federation ledger: 4 of 4 answered.
- All changes sit in the workspace, uncommitted.

### Open Issues

- The owner runs `conform.sh`. Only the commit check should fail on the first run, for the new and
  regenerated files.
- The owner commits, then confirms the approvals of web_wallet CR_0 and web_contacts CR_3.
- The pair's earlier approvals stay on the owner's list: web_contacts CR_2 (`ebb77379…`) and
  web_mail_client CR_2 (`8ed1846e…`).
- The link carries no TLS, so it stays on one host.
- `sets`, the find-by-unique-field step and the reference check on a create step do not exist yet
  (see the simplifications above).
- SF-17's remaining parts need the wallet notice and web_contacts tracking a holder's acknowledgement.
- Sweep 4 (web_shop and web_fun) remains. Sweep 4 rehosts web_shop's original from the archived
  `pgc-ri2-domains` on GitHub.
- The platform ledger owes the three confidentiality gaps: a store kept apart by record type,
  standing per record type, and traces that keep an identifier's keyed digest.

### Next Session Should Start With

1. The owner runs `conform.sh --clean`, commits, and confirms the two approvals.
2. Claude recommends three next tasks, in this order.
   1. The platform steps the simplifications wait on: a create step that writes fixed values
      (`sets`), a step that finds a record by a unique field (web_wallet forget, login resolution),
      and a create step that checks a reference.
   2. The wallet notice, once web_wallet tells web_contacts the wallets opened.
   3. Key handling for real ETH and BTC addresses.
3. Then sweep 4.

**Rules for this work.** The owner runs `conform.sh` and other full test runs in the workspace and
pastes back the result. Claude makes the changes and gives the commands. Sonnet subagents do
mechanical work: regeneration, `conform.sh` wiring and the SOTU. Opus keeps CR design, kind contract
rules and refusal diagnosis. Read the workspace `CLAUDE.md` first. Edit no tracked file while
`conform.sh` runs. An edit to a generator in `tools/lanes/`, to `DOMAIN_LEDGER_TEMPLATE.md` or to
`DOMAIN_LEDGER_LAWS.md` moves every derivation record. Commits are the owner's, with no co-author
line. A platform change seals a new genesis, so each later CR's diff needs a rebase after the first
run, and each federation change's baseline names the manifest version before it.
