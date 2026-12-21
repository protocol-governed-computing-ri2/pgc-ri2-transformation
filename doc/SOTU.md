# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-20 · a new CR model: the contract

### Where RI-2 stands

Nothing in the four sealed members changed. The owner ran `conform.sh --clean` on 2026-12-20: 116 of 116
checks pass, in 400 seconds. The previous entry reported 128; nobody has checked why the count fell.

### What happened

- **CR template tips** (`catalogs/CR_TEMPLATE.md`, commit `409e14e`): the 27 quoted tips read as one person
  explaining to another. The questions and tables are unchanged.
- **An abandoned experiment.** Claude merged web_wallet's and web_shop's CRs into "master" CRs and drafted a
  checklist that a tool expanded into ledger answers. The owner stopped it, and it was deleted. Two findings
  survive, both in sealed web_wallet text, neither urgent: the term "forget" still says web_wallet "runs
  nothing" (wrong since CR_2), and web_wallet says it compares references exactly, while the platform
  ignores letter case for every unique field.
- **The contract model**, in trial at `pgc-ri2-conformance/contract_trial/web_contacts/cr_0/`:
  - A CR becomes a contract between the owner and the LLM: complete enough that the LLM needs no further
    questions. The name is `CR_<n>_CONTRACT_<DOMAIN>.md`.
  - **One workflow at a time** (design 4b, MR-18 and MR-21, revived). A parent contract says what things
    are: purpose, actors, the workflow map and its order, records, lifecycle, rules for every workflow,
    privacy. One child contract per workflow says what it does: entries, refusals in order with exact
    messages, test cases. No fact appears in both. Children are signed one by one; CR_0 builds and seals
    once, after the last child.
  - **What binds:** numbered lines and table rows. The rest explains. Pictures are drawn from the tables.
  - **Pipeline intended:** the contracts replace `diagrams/`; a tool builds the ledger from the tables; the
    LLM translates each worded rule into a condition once, and a small committed record keeps it, so a
    rebuild never changes it; the owner's test cases check that translation.
  - **Figure of merit:** two blind LLM sessions build from the same contract and we count agreement;
    decisions no line supports, and questions after sign-off, must both be zero.
  - The trial holds web_contacts' parent and child 0.1, register contact, reconciled with an outside
    expert's review. The owner kept it simple: no
    Unicode detail, no extra boundary cases, no heavy sign-off process.

### The owner's decisions

- Adopt the contract model, almost certainly. Keep the incremental CR process: CR_0 is a standalone
  domain, and later CRs bring federation needs as they become known.
- **Next: web_fun, with the new model.** It rehosts instance 6's `collatz_conjecture`. Nothing else is
  refactored. If web_fun works, test for regression by writing web_contacts in the new model and checking
  that `conform.sh` still passes. This lifts the 2026-12-19 hold on web_fun.
- The suite is in development on test data, so the contacts file needs no read restriction.

### Next Session Should Start With

1. Read `pgc-ri2-conformance/contract_trial/web_contacts/cr_0/`: the parent and child 0.1.
2. Read instance 6's collatz_conjecture requirements, then write web_fun's parent contract and its genesis
   child. The owner signs each before the next.
3. Decide how the tools read a contract. Nothing is refactored until web_fun proves the model.

---

## SOTU Handoff — 2026-12-19 · four members: a wallet holder shops through one sign-in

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
6. **web_wallet joined the federation** (D136, D137). It is the third member, under its own
   authority. `web_contacts` enrolls a person there after KYC, and the person gets three wallets.
7. **Sweep 3 closed** (D138 to D143). A person sees their own wallets through one server, KYC can be
   rejected, a forget reaches web_wallet, and the person gets a wallet notice by mail.
8. **web_shop joined as the fourth member** (D144 to D148). A wallet holder signs in to the shop
   through web_contacts and owns their orders.
9. **`conform.sh` is the regression.** It builds all four members and runs the federation on
   manifest version 6.

### The owner's decisions

- A shopper must hold a wallet. The shop refuses anyone else.
- Shopping stays fake. Payment moves no money until a later change takes money from a wallet.
- An order became its own record, unique on its unit (the owner chose option A).
- web_fun was ON HOLD at the owner's request (2026-12-19). The 2026-12-20 entry lifts the hold.
- The owner approved every change request listed below, with its package.

### What changed since the last entry

**Sweep 3's remainder (D141 to D143).**

- web_wallet CR_2 adds `forget user`. web_contacts' forget reaches it. The wallets stay under the
  User_ID.
- web_contacts CR_5 sends the wallet notice after enrollment. It adds the stages `wallet notice
  pending` and `wallet holder`. Any reply other than `notice sent` leaves the contact pending, and
  nothing retries it yet.
- web_mail_client CR_3 serves `wallet notice`, and its listener holds the words.
- Federation change 5 carries these. Cases SF-20 and SF-22 cover them.

**Platform policy changes (D141, D142).** These resealed the genesis once.

- Law I2 in `PPKC_WORKFLOW`: an input may find its record by `by`, a field unique in the service.
- Law T2 in `PPKC_TRANSPORT_INGRESS`: a service path's input takes a fixed `value`.
- D144 and D145 changed only tools and the runtime, with no reseal.

**web_shop (D144 to D147).**

- CR_0 rehosts instance 6's shop from the `instance-6` tag of the GitHub repository
  `pgc-ri2-domains`. The workspace does not clone that repository.
- CR_1 lets a wallet holder sign in through web_contacts' `shopper` service (web_contacts CR_6).
  The holder joins once and owns their orders. An order is its own record, unique on its unit.
- Payment moves no money. CR_1 starts on an empty store.

**web_wallet CR_3 (D148).** A wallet opens only under a User_ID an active user holds.

**Tool changes.**

- `build.py` skips a retired file that is already gone.
- A ledger case may name another signed-in person under a reference.
- `web_stranger` is now the non-member in the planted federation defects and cases.
- `FEDERATION_DEFECTS.json` names web_mail_client's release literally. A federation change that
  moves that release must update the anchor.

**The federation.** Manifest version 6 (`4b4e5011c332…`) holds four members under four authorities.
The genesis is `58727f686cf2…`.

| Member | Release | Identity |
|---|---|---|
| web_contacts | 6 | `7040e5b93337…` |
| web_mail_client | 3 | `d5968769b38c…` |
| web_wallet | 3 | `5ff669aa8bc4…` |
| web_shop | 1 | `24caf75cfe5f…` |

**Approved change requests.**

| Member | Change request | Package |
|---|---|---|
| web_contacts | CR_5 | `e45c85b8` |
| web_contacts | CR_6 | `e78138e3` |
| web_mail_client | CR_3 | `da9c89c5` |
| web_wallet | CR_2 | `53af4da0` |
| web_wallet | CR_3 | `e205c115` |
| web_shop | CR_0 | `088f5a9c` |
| web_shop | CR_1 | `26e6a9f9` |

### Build & Test Status

- The owner ran `conform.sh --clean` on 2026-12-19. All 128 of 128 checks pass. The front door passes
  15 of 15. Unplanned escapes: 0. Law coverage still reads 0 of 47.
- The run started on uncommitted changes. The owner then committed.
- No run has yet started clean on these commits. The next run proves that every regenerated file
  equals its committed bytes.
- All work is committed on `dev/7` in all six repositories.
- Check that each repository is pushed: `git status -sb` in each one shows no `ahead`.

### Open Issues

- No list of units for sale exists, so a shopper orders by unit id.
- Forgetting a person does not reach web_shop.
- A failed wallet notice has no retry.
- Law coverage reads 0 of 47. No planted defect names the law it breaks.
- The link carries no TLS, so it stays on one host.
- Sign-in is on trust until login arrives.
- Real addresses from keys, and `sets`, wait.
- The platform ledger owes three confidentiality gaps: a store kept apart by record type, standing
  per record type, and traces that keep an identifier's keyed digest.

### Next Session Should Start With

1. Ask the owner whether web_fun resumes or slice 2 closes without it. `doc/SLICE_2_PLAN.md`
   checkpoint 4 still asks for a five-member manifest and an exit manifest. Closing without web_fun
   needs the owner to change that checkpoint.
2. Do the work that does not depend on web_fun.
   1. Planted defects name the law they break.
   2. The report counts executed, failed and blocked cases apart.
   3. The design batch: designs 2a, 3b, 3c, 3d, 4b and 1b.
   4. `pgc-ri2-domains` and `pgc-ri2-federations` retire after their useful cases move.
   5. The roadmap closes the slice.
   6. `conform.sh --clean` passes twice.
   7. The instance release commands.
3. Then discuss slice 3 with the owner.

The owner may test-drive with `pgc-ri2-conformance/testdrive.sh --fresh`. It prints a seven-step
drive.

**Rules for this work.** The owner runs `conform.sh` and other full test runs in the workspace and
pastes back the result. Claude makes the changes and gives the commands. Sonnet subagents do
mechanical work: regeneration, `conform.sh` wiring and the SOTU. Opus keeps CR design, kind contract
rules and refusal diagnosis. Read the workspace `CLAUDE.md` first. Edit no tracked file while
`conform.sh` runs. An edit to a generator in `tools/lanes/`, to `DOMAIN_LEDGER_TEMPLATE.md` or to
`DOMAIN_LEDGER_LAWS.md` moves every derivation record. Commits are the owner's, with no co-author
line. A platform change seals a new genesis, so each later CR's diff needs a rebase after the first
run, and each federation change's baseline names the manifest version before it. Draft and build
changes in a scratch copy of the workspace, and install them only after the owner approves the
packages. Give one conform run per batch.
