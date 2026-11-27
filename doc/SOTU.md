# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-27 · Names mirror references, and each operation shows whole

### What changed
- **Law N1 (D44): a name mirrors the reference it rests on.** An operation's workflow, ingress and
  egress carry its intent's name. A capability carries its contract's name, a binding its
  capability's, and a workflow's check contract is `DBCC_CHECK_<NAME>`. Construction refuses a
  breach; two planted defects in webmail prove it. No artifact was renamed: all 180 references
  already followed the law.
- **The operations view.** `platform::PBRO_OPERATIONS` answers, for one system, a row per workflow
  with everything it reaches by reference, the artifacts no workflow reaches, and the ledger
  questions behind each column. The inspector's `/operations` page shows it, a dash marking each
  absence the ledger decided. No placeholder artifact exists. Idea P3 is settled.
- **The genesis gains one artifact,** `PBRO_OPERATIONS`, so every identity changed, and
  crypto_wallet's `CR_1` is rebased. No domain artifact count changed.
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
- **D43 changed no identity.** The store then held 389 artifact files, 389 distinct, in 5 MB. Before,
  it held 2,709 files with 392 distinct contents, in 17 MB.
- **The store keeps no successor records.** Construction checks one head per chain (RP7) from the
  roots the names index lists. The built modules sit in `module_cache/`, a build cache the runtime
  never reads.
- **Earlier today, under D42:**
  - a genesis seals under `genesis/`;
  - a domain's release number is its change request's number (`crypto_wallet.0`, `.1`);
  - development is decided by the platform release;
  - the regression's synthetic removal request seals into a scratch store.

### Gate
- `--clean`: 579 of 579.
- The four measures:
  - 15 of 15 laws have a planted defect;
  - 375 of 375 planted defects are refused;
  - 43 of 43 removed rules are noticed;
  - no unplanned escape.
- Genesis: `local_unsigned.0:binding` `d56d37891746…`.

### Open
- `signed_federated` runs every node role in one process; a real federation is open.
- A release package carries no signatures yet.
- A stable release numbering for a released platform (idea P24).
- The independent conformance checker, and standard revision `v2`.
