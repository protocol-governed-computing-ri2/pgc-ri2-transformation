# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-27 · A store holds each artifact once

### What changed
- **D43 is built.** A release has one folder, `local_unsigned.0/genesis/` or
  `local_unsigned.0/<domain>.<m>/`. It stores the artifacts and components its seals sealed, once,
  in `artifacts/` and `components/`. Each seal is a folder in it, `<part>/`, holding its
  `root.json` and its projections.
- **A seal stores only new bytes.** It stores a leaf only when no release folder down its baseline
  chain holds the same bytes. A domain folder holds no platform leaf, and a change request stores
  only the leaves it changes.
- **Acceptance reads each leaf from the nearest release folder down the chain,** through the names
  index, and checks its digest. Totality now covers the release folder too. The runtime reads a
  component by type and name, since a platform side effect's component shares its artifact's name.
- **No identity changed.** The live store holds 389 artifact files, 389 distinct, in 5 MB. Before,
  it held 2,709 files with 392 distinct contents, in 17 MB.
- **Earlier today, under D42:**
  - a genesis seals under `genesis/`;
  - a domain's release number is its change request's number (`crypto_wallet.0`, `.1`);
  - development is decided by the platform release;
  - the regression's synthetic removal request seals into a scratch store.

### Gate
- `--clean`: 577 of 577, with the new check that the store holds each artifact and component once.
- The four measures:
  - 14 of 14 laws have a planted defect;
  - 373 of 373 planted defects are refused;
  - 43 of 43 removed rules are noticed;
  - no unplanned escape.
- Genesis: `local_unsigned.0:binding` `179914535a33…`.

### Open
- `signed_federated` runs every node role in one process; a real federation is open.
- A release package carries no signatures yet.
- A stable release numbering for a released platform (idea P24).
- The independent conformance checker, and standard revision `v2`.
