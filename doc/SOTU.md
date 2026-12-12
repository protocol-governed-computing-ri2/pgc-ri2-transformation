# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-11 · slice 3, federation, done

### Changes Made

All on `dev/6`. Slice 3 is complete. `regression_suite` composes RI-2's six domains as one
federation, and three events cross between members. `reference/` records it in D90 to D98, paper
01 and each repository's `ARCHITECTURE.md`. The roadmap marks the slice done. The working plan is
deleted.

1. **The federation lane (3a).** `FP`, with `FPNP` and `FPMF`, under `PPAU_FEDERATIONS`. The new
   repository `pgc-ri2-federations` holds `regression_suite`: its ledger, the generated profile and
   manifest, the cast (`CAST.json`), the scenario and the planted defects. A manifest seals as a
   fourth part, outside every platform, and points to each member's sealed binding (F1, F2).
2. **Events across members (3b).** A domain marks an O-4 event `published`. A subscriber answers O-6
   with `from`, and its ingress gains a `member_event` path, with fixed `value` inputs. The manifest
   lists each subscription. Construction checks it in both bindings (F3) and refuses an unlisted path
   (F4). The new `relay` binary copies each subscribed event into the subscriber's trail, and the
   listener delivers it under the subscriber's own constitution.
3. **The links.** address_book's contact added sends web_mail's owner a notice (web_mail `CR_3`).
   web_wallet's user accepted makes a web_shop customer (web_wallet `CR_3`, web_shop `CR_1`, 3c).
   web_shop's order shipped sends the shopkeeper a notice (web_mail `CR_4`, 3d).
4. **Join and leave (3e).** `build.py federation --version <m>` seals each manifest version. The
   regression drops a member, adds it back, and refuses a leave that breaks a subscription.
5. **The scenario (3f).** `run_federation_scenario.py` replays the cast's story into
   `data/federations/regression_suite/`, relaying after each step, and writes its report.
6. **Stable constitution rows (D96).** Rules number from 1, O-6 rows from 101 and O-7 rows from 201,
   so a change never moves a row that sealed behavior names.
7. **Rebased chains.** The genesis is `8640d0b42a14…`. Every signed CR chain is rebased onto it.

### Build & Test Status

**PASSING, apart from two derivation records.** The second `regression.sh --clean` passed 852 of 854.
The two failures are web_shop's and web_wallet's derivation records. Each differs only in its
decision log's digest, which changed between the runs when two CRs gained a trace to Q11. A third
run gives the same bytes. Law coverage is 43 of 43, defect detection 498 of 498, and mutation
detection 62 of 62.

### Open Issues

- **No published event carries a name or an email address.** address_book's C-5 forbids it, so
  web_mail sends its owner a notice instead of an introduction to the new contact. The introduction
  waits for consent.
- **The shop records customers, and no rule reads them.** Ordering still trusts the name a person
  gives. That waits for a projection's freshness bound.
- **The steward gives the manifest version on the command line.** The ledger holds none yet.
- **The relayed event's fields sit in the subscriber's trail,** such as an accepted user's public
  key in web_shop's.

### Architectural Concerns

- **`regression_suite` is a composition, not a federation, in the standard's terms.** Every member is
  a concern of one authority, `PPAU_DOMAINS`, and `6c` §7 reserves federation for distinct
  authorities. `PROPOSED_STANDARD_REVISION.md` Changes 14 to 18 propose the terms and four rules the
  slice found. A true federation needs each member's authority to accept the manifest.
- **A relayed value escapes its source's erasure rules** (Change 17).
- **Namespaces, service contracts, consent and placement binding** wait in the roadmap's section
  5.4, each with the need that brings it.
- **Members on different platforms** stay paper 01's open question 6.

### Next Session Should Start With

Have the user review Changes 14 to 18 in `PROPOSED_STANDARD_REVISION.md` and the privacy choice in
Open Issues. Then ask whether to cut instance 6, to tighten the federation design first (multi-authority
acceptance, erasure across members, the manifest version in the ledger), or to start slice 4.

