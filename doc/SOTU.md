# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-19 · the pair closes: replay, forget, the successor releases and the HTTP link

### Where RI-2 stands

1. **The eight state workflows alone read and change records** (D104). `web_contacts`, in
   `pgc-ri2-conformance`, runs every operation through them, with no component.
2. **The commit is authoritative** (D105 to D111).
   - A commit checks the store's revision under its lock.
   - A request identity makes a retry safe: the retry returns the first outcome.
   - A release readies, migrates or retires each record type, and accepts only a successor release.
3. **The instance 7 review is answered** (D112 to D121).
   - Contacts stores both email fields lower case and trimmed, under one reservation.
   - Verify answers only yes or no.
   - Each run returns one public response, built from its egress, so no stored field leaks.
   - Run identities come from the store's commit sequence.
   - The build reprojects the signed CR and refuses a stale ledger.
4. **One web interface serves the whole system** (D122). `serve` takes every domain release. A
   person signs in by name and sees only the operations their name may call, as typed forms drawn
   from the declarations.
5. **CR_0 reads as one dossier.** It states every rule the sweeps closed, in plain English.
6. **`conform.sh` is the regression.** It runs the machines, the two readers, the platforms,
   `web_contacts` (build, planted defects, 20 state cases, the scenario), the web interface, the
   `TEST_CR_1` release test, the federation and its HTTP link, a check that people's files match
   their regeneration, and the measures.
7. **Slice 2 is planned** in `doc/SLICE_2_PLAN.md`: `web_contacts` and `web_mail_client` first, under two
   authorities, then `web_wallet`, `web_shop` and `web_fun`. Sweep 2 is closed except the open items
   below. Every decision lives in `design/DESIGN.md`.

### The owner's four decisions

- Claude walked the owner through the four open pair items. The owner chose Claude's recommendation
  for each, and delegated the rest ("make strategically aligned decisions, KISS, complete in one sweep").
- Replay keys on the run (D131). Forget lands at the platform level, then in web_contacts' CR_2
  (D132, D133). web_mail_client's CR_2 sets the notice's words, with a successor manifest (D134).
  The HTTP link comes now (D135).

### Replay and owed records (D131)

- The runtime works out a run's effect key from its cause or request identity. The host keys the
  run's n-th entry with SHA-256 of `<key>:<n>`, so a run that runs again after a stop gives each
  entry the key it had.
- `PBCS_MUTATE_EXTERNAL` replays a key whose receipt says `mutated` or `unchanged`, hands an entry
  whose intent has no receipt back to the place, and opens an intent only for a new key. Each place
  checks the key first: a mail server looks for the key's message id in its sent folder, and a local
  place looks for a line with the key. The host gains the primitive `pgc.log_find`.
- The intent keeps the entry's digest, its key and its `asks`, and never the entry, so no address
  enters the log.
- A commit that writes also carries its execution record's determinative part as the store's `owed`
  part. Every process runs `recover` at start: it reconciles each open intent, then publishes each
  owed record the domain's chain does not hold, marked `restored`.
- This closes SF-03's second half, SF-06 (the mail door log keeps a digest, never the address) and
  SF-19 (the restored execution record).
- The mail door's sent-folder check reports unknown only for a lost answer. Any other failure lets
  the send report the server's refusal.

### One change may leave several states (D132)

- An O-1 `affects` entry lists in `from` every state a change leaves, and C-1 declares a transition
  from each. `PPKC_WORKFLOW` lets `from` hold a word or a list of two or more.
- K2 checks a transition for each state in the list, in both readers. `check_cr.py` checks each
  `from` against the lifecycle. A single `from` keeps its form, so no existing artifact changes.

### web_contacts CR_2: forget at every stage (D133)

- `forget contact` leaves registered, awaiting notice, notice failed and notice uncertain for
  deleted. A notice that waits for a forgotten person gets no address, and its late reply finds no
  record and runs nothing.
- The package is `ebb77379…`. Cases SF-07 and SF-17 hold.
- The forget request a member acknowledges waits for web_wallet's identity, in web_contacts' CR_3.
  CR_3 also takes KYC, which moves from the plan's CR_2.
- Federation manifest version 1 pins web_contacts release 2.
- `conform.sh` builds each domain's release chain from per-CR copies (`cr_copy`).

### web_mail_client CR_2: the notice's words (D134)

- The notice's subject is "Welcome to web_contacts". Its text is "Thank you for registering with
  web_contacts. This email confirms your address, and your registration is complete."
- The package is `8ed1846e…`, approved under "the web_mail_client owner" (that ledger's owner
  words). The notice contract stays as it was.
- Manifest version 2 pins web_mail_client release 2.
- Activation keeps the release that activated a store. `ready` now also reports a store that moves
  to a new release.
- Cases SF-08 and SF-09 hold.

### The HTTP link (D135)

- `serve --federation <manifest> --peers <member>=<port>,...` serves one member from its own data
  folder. A peer posts one outbox item to `/federation/inbox`, and one interactive request to
  `/federation/ask`.
- A member takes an item once, names its sender and checks it under the manifest. It refuses a
  reused request identity with other content.
- A link key in each member's `platform/links/<peer>.key` signs every post and answer with
  HMAC-SHA-256. `relay_with` keeps the one-platform transport unchanged.
- SF-01 to SF-04 hold over the link as on one platform. The SF-13/SF-18 link case refuses a wrong
  key, a stranger, a wrong recipient, a request with no permit and a forged sender, and a forged
  reply runs nothing.
- The link carries no TLS.

### Build & Test Status

- The last full `conform.sh --clean` before the link passed 70 of 71 checks. The one failure was
  "every regenerated file equals its committed bytes", which passes once the owner commits.
- The link's 6 cases pass in a targeted run against the store (6 of 6). `conform.sh` now runs them
  as one more check in the federation section. The owner's next full run confirms it.
- The pair's one-platform cases: 18 cases, 0 failed, 0 open.
- Unit tests: runtime 53, host 5.
- Both approvals recorded this session for the build to run wait for the owner's confirmation:
  web_contacts CR_2 (`ebb77379…`) and web_mail_client CR_2 (`8ed1846e…`).

### Open Issues

- The owner confirms CR_0's approval, and now also the two CR_2 approvals above.
- SF-17's remaining parts: web_contacts tracking a holder's acknowledgement, and a reference issued
  to another member failing to resolve the address. Both arrive with web_wallet's identity, the
  first member that keeps something about a person (web_contacts CR_3).
- SF-18's "a permission the current manifest revoked" needs a manifest version that drops a permit.
  The link case shows a request with no permit refused.
- The link carries no TLS, so it stays on one host. Confidentiality across hosts is open.
- `serve` refuses a store only when a record type would change. It does not refuse serving with an
  earlier release on a store a later release activated (activation refuses that move).
- No record type declares a retention rule, so retirement checks only records and dependencies.
- No runtime mutant runs, so mutation detection stays a prediction.
- The design batch for sweep 1 waits for sweep 4: designs 3a, 3b and 4b, and `DESIGN.md`.
- web_wallet's `CR_0` waits for the owner's answers to Q9.8 to Q9.12 and for approval, and moves to
  the new CR template first. Until then, the build refuses it.
- The platform ledger owes the three confidentiality gaps: a store kept apart by record type,
  standing per record type, and traces that keep an identifier's keyed digest.
- Design 2c's two role gaps: the `AC_` role codes live in no kind contract, and nothing checks that
  each `DBAC_` actor a CR's Q3 names traces back to a 2c runtime role.
- Sweeps 3 and 4 rehost web_shop and web_wallet's originals from the archived `pgc-ri2-domains`
  on GitHub.
- `pgc-ri2-execution/ARCHITECTURE.md` §7 still walks through collatz_conjecture. It needs a
  walkthrough on a conformance domain.
- The ledger example in `pgc-ri2-transformation/ARCHITECTURE.md` names `--laws` paths under
  `pgc-ri2-platforms/registry/` that no longer exist.
- `.github/process/ri2_sloc.py` stops with `ZeroDivisionError` on its last line: it counts `.md`
  files in each `registry/`, and the registries now hold `.yaml`.
- `catalogs/CR_SCHEMA.md` has no worked example for a computation's `ends` and `value`.

### Next Session Should Start With

1. The owner runs `conform.sh --clean` with the link check, commits, and confirms the two CR_2
   approvals.
2. Sweep 3, web_wallet: Claude moves its draft CR_0 to the new CR template, and the owner answers
   Q9.8 to Q9.12. web_contacts' CR_3 adds KYC, the enrollment, and the forget request that
   web_wallet's identity acknowledges (SF-17's remaining parts).
3. Then sweep 4.

**Rules for this work.** The owner runs `conform.sh` and other full test runs in the workspace and
pastes back the result. Claude makes the changes and gives the commands. Sonnet subagents do
mechanical work: regeneration, `conform.sh` wiring and the SOTU. Opus keeps CR design, kind contract
rules and refusal diagnosis. Read the workspace `CLAUDE.md` first. Edit no tracked file while
`conform.sh` runs. An edit to a generator in `tools/lanes/`, to `DOMAIN_LEDGER_TEMPLATE.md` or to
`DOMAIN_LEDGER_LAWS.md` moves every derivation record. Commits are the owner's, with no co-author
line. web_wallet's `CR_0` waits for sweep 3 and the owner's answers. A platform change seals a new
genesis, so each later CR's diff needs a rebase after the first run, and each federation change's
baseline names the manifest version before it.
