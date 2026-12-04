# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-03 · D47: a domain hashes a value with its secret, through a third door

### Changes Made
R-4 (the request log keeps announced events) is committed on `dev/4`. This entry records R-1, the
second change PGSpec-RI1's take-2 asks of RI-2 for `web_wallet` (its `RI2_CHANGES_FOR_CR_0.md`,
owner decisions D-44 and D-45). The owner committed it on `dev/4` in `pgc-ri2-execution`
(`dd84b4c`), `pgc-ri2-platforms` (`7b7b3a4`), `pgc-ri2-transformation` (`c05cd9a`),
`pgc-ri2-domains` (`741facb`) and `.github` (`eb8c5e7`). This entry is the only uncommitted change.
D47 in `DESIGN.md` states the decision.

- **Platform ledger C14 asks for keyed hashing.** C14-1: does the platform hash a value with a
  secret that only the domain's service holds? C14-2: where does it keep each domain's secret? Both
  platforms answer yes, a local secrets file for each domain, with new decision log entries.
- **The capability map makes C14-1 `yes` imply `platform::PBCS_KEYED_HASH`.** It serves
  `keyed_hash`. Both platforms author it and its binding `PERB_KEYED_HASH`, and its crate
  `implementation/keyed_hash/` builds module `d881caf4…` on both.
- **The host computes the hash.** `pgc.secret_hash`, linked into the door's module alone, gives
  HMAC-SHA-256 of a value with the domain's secret, in lowercase hex. A domain side effect imports
  `pgc.keyed_hash`, and gets `{"outcome":"hashed","outputs":{<name>: <hash>}}`. No module holds the
  secret. `sha2` joins the host's dependencies.
- **The runtime reads the secret from `state/platform/secrets/<domain>.secret`,** and the build
  writes it once for each domain on a platform that offers the door. A run whose domain has no
  secret stops with a closure failure.
- **Checks and run cases use `STAND_IN_SECRET`,** so a case states the exact hash. `check-component`
  gains a keyed-hash path; `run-cases` writes the stand-in secret into each case's scratch state.
- **A planted platform build case** answers C14-1 `no`, and the genesis leaves out the door.
- **Genesis is resealed: `local_unsigned.0:binding` `a6740b96ead4…`.** The workspace `CLAUDE.md`
  names it. Every domain's generated proposals, bindings and derivation records regenerate.
  `crypto_wallet`'s CR 1 is rebased onto its rebuilt first release, `4aebfcc3…`, baseline
  `41c57506…`.
- **The secret's first path collided with a domain's places.** The plan put it in
  `state/<domain>/service.secret`, and `run-cases` counted it as a place line, failing Collatz and
  webmail. The platform keeps the secret, so it moved to the platform's own folder.
- **Two expected counts rise:** the Collatz chain holds 6 component leaves, and 82 artifacts carry
  prose.

### Build & Test Status
- **Execution:** `cargo test --release` passes, including RFC 4231 test cases 2 and 6 for the HMAC.
- **The door, end to end** (a scratch harness, not committed): through the door, the hashes of
  `john@example.com` and a value with an escaped `é` and quote match Python's `hmac` exactly. The same
  module as a transform cannot start; a module that imports `secret_hash` directly cannot start; a
  malformed request stops the door's module with a trap.
- **`regression.sh`, scratch mode: 217 passed, 2 failed.** The two are "seeds of local_unsigned
  regenerate unchanged" and the same for signed_federated. Each compares the seeds with git, and the
  regenerated seeds are not committed yet. Regenerated again, they equal the working copy, so both
  pass once committed. 396 of 396 planted defects refused, 43 of 43 removed rules noticed, 0
  unplanned escapes.
- **PASSING. `regression.sh --clean`, run by the owner after the commits: 580 passed, 0 failed,**
  on genesis `a6740b96…`. It regenerated no file that differs from its committed bytes. 396 of 396
  planted defects refused, 43 of 43 removed rules noticed, 0 unplanned escapes.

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

### Architectural Concerns
- **Idea P26, a rule per read operation.** It would add an `authorization` field to `PBRO`, and the
  inspector would evaluate the condition language. A rule may only narrow what the profile allows
  (`6a` §7).
- **Stable numbering** (P24) and **whether the ledger enters the snapshot** (`ROADMAP.md`, open
  decision 3) are unchanged.

- **Five more changes wait, in this order** (`RI2_CHANGES_FOR_CR_0.md` in PGSpec-RI1): R-1 a keyed
  hash the platform offers; R-2 an identifier in a declared form, Ethereum's among them; R-3 the next
  number for a key, diagnosed first; R-5 chained execution records; R-6 keyed request entries for a
  domain that names personal data. Each has a note for the standard's `v2-draft`, and fixes nothing
  there now.

### Architectural Concerns
- **Idea P26, a rule per read operation.** It would add an `authorization` field to `PBRO`, and the
  inspector would evaluate the condition language. A rule may only narrow what the profile allows
  (`6a` §7).
- **Stable numbering** (P24) and **whether the ledger enters the snapshot** (`ROADMAP.md`, open
  decision 3) are unchanged.

### Next Session Should Start With
R-2, an identifier in a declared form, after its own plan. RI-2's own next step stands beside it: audit the 146 `pending` constitution rows,
starting with IN-13.
