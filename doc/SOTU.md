# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-03 · Two ledger-reader fixes, found by building `web_wallet` in scratch

### Changes Made
D47, the keyed-hash door, is committed on `dev/4` and passed `regression.sh --clean`: 580 passed,
0 failed. PGSpec-RI1's take-2 then built its `web_wallet` genesis in a scratch copy of RI-2, through
stage 4 (its decisions D-46 and D-47). Two RI-2 tools broke on it. Both are fixed; no artifact of an
existing domain changes.

- **The ledger check and the model generator read `unique_within` by one rule.** The generator
  accepted only `the service`, and an owner field literally named `account`. The ledger check also
  passed a bare `service`, which the generator then refused. `model_view.unique_scope` now holds the
  one rule: `the service` is `service`, and the record's own `object_owner` field is `owner`. Both
  tools call it. Any other word stays visibly the ledger's, so the kind contract refuses it at stage
  1, declare.
- **The behavior generator refuses an authorization with no `refuses_with` by name.** It crashed
  with a `KeyError`. Both of its ingress paths now refuse: "B-5 <operation>: the authorization gives
  no refuses_with, the message a caller it refuses sees".
- **Each domain's derivation record names the two new generator digests.** Nothing else in them
  changes.

### Build & Test Status
- **`regression.sh`, scratch mode: 219 passed, 0 failed,** on genesis `a6740b96…`. 396 of 396
  planted defects refused, 43 of 43 removed rules noticed, 0 unplanned escapes.
- **Planted through a projected ledger** (scratch, not committed): a `unique_within: service` is
  refused at stage 1 by the kind contract; an authorization with no `refuses_with` is refused at stage
  2 by name.
- **`web_wallet`, in scratch only:** its ledger, decisions and run cases, projected by take-2's
  `project.py`, generate and seal through stage 4. It is not in `pgc-ri2-domains` and not in the
  regression (take-2's D-46).
- **Run `regression.sh --clean` after the commits.**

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
- **Four changes for `web_wallet` wait, in this order** (`RI2_CHANGES_FOR_CR_0.md` in PGSpec-RI1):
  R-2 an identifier in a declared form, Ethereum's among them; R-3 the next number for a key,
  diagnosed first; R-5 chained execution records; R-6 keyed request entries for a domain that names
  personal data. R-4 and R-1 are done. Each has a note for the standard's `v2-draft`, and fixes
  nothing there now.

### Architectural Concerns
- **Idea P26, a rule per read operation.** It would add an `authorization` field to `PBRO`, and the
  inspector would evaluate the condition language. A rule may only narrow what the profile allows
  (`6a` §7).
- **Stable numbering** (P24) and **whether the ledger enters the snapshot** (`ROADMAP.md`, open
  decision 3) are unchanged.

### Next Session Should Start With
R-2, an identifier in a declared form, after its own plan. RI-2's own next step stands beside it:
audit the 146 `pending` constitution rows, starting with IN-13.
