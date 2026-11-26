# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-26 · A second profile: signed_federated signs its snapshots, and crypto_wallet promotes unchanged

### What changed
- **The documents are a lasting set.** `DESIGN.md` holds the design and decisions D1 to D40,
  `ROADMAP.md` the open work, and this file only its newest entry. The finished plans are folded in
  and deleted.
- **`signed_federated` is complete.** The designer confirmed every answer. A-8 keeps evidence
  without expiry, and A-5 selects the addresses and execution plan that the runtime needs (D21).
  `PBCS_STORE_RECORDS` is copied from `local_unsigned`, with the same module digest.
- **Read operations generate per platform.** The seven `PBRO_*` moved from the shared registry into
  the lane map, each governed by its platform's profile. `local_unsigned`'s genesis stays
  `32129a78…`.
- **Snapshots are signed (D39).** A profile whose genesis discharge names a signed manifest has
  construction sign each snapshot with `--sign`. Acceptance and every runtime binary verify it
  against `--trust`. The Ed25519 signature sits in `<store>/signatures/<identity>.json`, outside
  the identity (`SPECIFICATION.md` §5). The build makes the operator key once, in the store's
  `state/keys/`.
- **A domain promotes unchanged (D40).** crypto_wallet's first release builds on `signed_federated`
  from the same dossier: 20 of 20 run cases pass, and it is complete. Its modules and 33 of its 38
  artifacts are byte for byte the same. Collatz is refused at the behavior seal, because its side
  effect needs a door that platform does not offer.
- **`DESIGN.md` §33** classifies every platform ledger question by what a changed answer costs.
- `change_request.py` is removed, because `ledger.py apply` replaces it.

### Gate
- scratch: 215 of 215.
- The four measures:
  - 13 of 13 laws have a planted defect;
  - 372 of 372 planted defects are refused;
  - 43 of 43 removed rules are noticed;
  - no unplanned escape.
- Genesis: `local_unsigned` `32129a78…`, `signed_federated` `5b781b9a…`, signed.

### Open
- `signed_federated` runs every node role in one process; a real federation is open.
- A release package carries no signatures yet.
- A promotion check could refuse a capability mismatch from the capability map, before anything is
  generated.
- The independent conformance checker, and standard revision `v2`.
