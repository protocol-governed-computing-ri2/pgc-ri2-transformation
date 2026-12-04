# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-04 · D49 to D52, and `web_wallet` built end to end

### Changes Made
D48 is committed on `dev/4` and passed `regression.sh --clean`, 580 of 580. This entry records four
decisions, the rest of what PGSpec-RI1's `web_wallet` genesis needs (its D-52, D-53), and
`web_wallet` itself. D49 to D52 and `web_wallet` are committed and passed `regression.sh --clean`, 583 of 583. Only `web_wallet`'s revision below is uncommitted.

- **D49, a keyed address.** A C-1 `identity` of `the service assigns, as a keyed address` gives
  `identified_by: keyed_address`. The store makes each identifier from its counter: HMAC-SHA-256
  with the domain's secret, the last 40 hex digits, in EIP-55's mixed case (`crates/runtime/src/
  address.rs`, with Keccak-256 and EIP-55's published vectors). It leaves out `0x`, which a record
  refuses before hex digits (snapshot SPECIFICATION §1.3), as `crypto_wallet` does.
- **D50, a number within a key.** A C-1 field may give `numbered_within`. The store numbers it on
  create, from 1, among the records that hold the same key values; a module may not write it. Law S7
  requires a whole number within other fields. An identity may now hold a whole number.
- **D51, fixed values at creation.** O-1 `affects` may give `sets` for a created record; the ledger
  check refuses other uses, and the store module writes the values.
- **D52, chained execution records.** Each execution record names the domain's previous one in
  `observational.previous`, left out of the first; the head lives in
  `state/platform/heads/<domain>.head`; `tools/checker/execution_chain.py` walks it. The field
  classification and the evidence constitution list the field.
- **The template's C-1 and O-1 lines name `numbered_within`, the keyed address and `sets`;** every
  domain ledger takes the same lines, and no answer changes.
- **Genesis is resealed: `local_unsigned.0:binding` `ab80f0988f47…`.** Every domain regenerates;
  `crypto_wallet`'s CR 1 is rebased onto its rebuilt first release, baseline `482052eb…`.
- **New planted defects:** two for S7 (address_book model defects, 15), two for `sets` (address_book
  ledger defects, 18); the chain walk and a removed record; the execution test count is 35.
- **`web_wallet` enters `pgc-ri2-domains/`,** outside the regression, with its own build (runbook
  §7b). Its dossier is projected by PGSpec-RI1's take-2 from its accepted `CR_0` package. A developer
  wrote its keyed computation and both input sets.

- **`web_wallet`'s problem statement leaves RI-2** (PGSpec-RI1 D-60). The statement belongs to
  PGSpec-RI1, which specifies the domain; RI-2's build reads only the ledger and the decisions. The
  dossier now holds those two files.

- **Runbook §7b names `web_wallet`'s source at its new path,** `pgspec-ri1-domains/web_wallet/`
  (PGSpec-RI1 D-71). A review found no RI-2 code or artifact that PGSpec-RI1's ledger projection
  makes redundant: RI-2 has no tool that writes a domain ledger, and `ledger.py next` and `digest`
  still serve its platform ledgers and its own domains.
- **`web_wallet` follows PGSpec-RI1's signed `CR_0` statement** (its D-61, D-62, D-68). Its ledger
  now comes from one YAML package that PGSpec-RI1 generates from the statement. Three answers change
  it, and none needs an RI-2 change: an issued handle keeps its names part in plain form, and the
  store numbers it within that names part; an email fingerprint holds no `use`; and the account holds
  no registered email address. A developer changed CP-2's crate to hash the email address only and
  give the names part as it is, and both input sets to match.

### Build & Test Status
- **`regression.sh`, scratch mode: 222 passed, 0 failed,** on genesis `ab80f098…`. 403 of 403
  planted defects refused, 43 of 43 removed rules noticed, 0 unplanned escapes. After the commits,
  the owner's `--clean` passed 583 of 583. `web_wallet` rebuilt after it, and again without its
  problem statement, to the same executable snapshot.
- **`web_wallet`, built in scratch and then into the live set: "web_wallet is complete", 17 of 17 run
  cases pass,** executable snapshot `75ed835c…` both times. Both component checks pass. By hand, in
  scratch: two John Smiths get issued handles `john.smith` 1 and 2, Mary Ann Smith gets
  `mary-ann.smith` 1, a repeated email address is refused as in use, and the chain holds 5 records,
  none missing. The earlier run by hand, below, was on snapshot `5571b62d…`.
- **Run by hand** (scratch state): two John Smiths get addresses `9a287D34…` and `57D3FFd2…`, which
  an independent Python HMAC, Keccak-256 and EIP-55 reproduce, and issued handles 1 and 2; a repeated
  email address, an empty last name and a nameless caller are refused with their statuses; a
  registration through `serve`'s page is stored; the chain holds 6 records, none missing.

### Open Issues
- **`signed_federated` cannot serve clients or checkers.** They are declared with
  `verified_credential`, and this inspector verifies no credential. A credential method waits on a
  ledger answer and an inspector change.
- **`--show` prints any leaf.** It needs standing and leaves a record, but it is no declared read
  operation. Row IN-13 stays `pending`.
- **The standard's `v2` is drafted, not declared.** Rows for ID-16, SU-13, EX-19 to EX-21 and IB-16
  still carry `added_in_v2`. When the owner declares `v2`, RI-2 drops that gap and cites the
  revision.
- **A-24's question reads "How does the platform identify who reads it?"** It now sets only the
  operator's method and whether clients and checkers give a name. The wording is unchanged, so no
  answer moved. Reword it at the next template revision.
- **One change for `web_wallet` waits:** R-6, keyed request entries for a domain that names personal
  data, after the owner settles what EV-18 promises (PGSpec-RI1 D-44). R-1 to R-5 and R-7 are done.
- **`web_wallet` is outside the regression** (PGSpec-RI1 D-46). `--clean` moves its live snapshot
  aside; rebuild it with runbook §7b.

### Architectural Concerns
- **Idea P26, a rule per read operation.** It would add an `authorization` field to `PBRO`, and the
  inspector would evaluate the condition language. A rule may only narrow what the profile allows
  (`6a` §7).
- **Stable numbering** (P24) and **whether the ledger enters the snapshot** (`ROADMAP.md`, open
  decision 3) are unchanged.

### Next Session Should Start With
R-6, keyed request entries, once the owner settles EV-18. RI-2's own next step stands beside it:
audit the 146 `pending` constitution rows, starting with IN-13.
