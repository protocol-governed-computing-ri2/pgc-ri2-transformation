# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-27 · Snapshots carry names, and the store is laid out by them

### What changed
- **D42 is built.** Each root declares its name: `local_unsigned.0:binding`, or
  `collatz_conjecture.0@local_unsigned.0:policy`. The identity stays the digest of the root.
- **A proposal declares its release name** (`name:`, and `draft_proposal.py --name`). Construction
  adds the part a seal seals first.
- **The store follows the names.** `<store>/<platform>.<n>/genesis/<part>/` holds a genesis seal, and
  `<store>/<platform>.<n>/<domain>.<m>/<part>/` a domain seal. Each child of a platform release's
  folder holds one system's seals, so no domain may be named `genesis`. `<store>/names.json` binds each
  name to its identity. Acceptance check 1 reads the identity from that index.
- **A domain's release number is its change request's number:** `.0` for `CR_0`, `.n` for `CR_n`,
  packaged or not. The platform stays `.0`. Every name on a platform at `.0` is development, and
  rebuilding it replaces it. On a released platform, a name binds one identity forever.
- **Construction replaces a development folder only after every check passes.** Before this fix,
  a refused second head deleted the folder of the head it refused to replace.
- **A release package carries its own `snapshots/names.json`,** and its root carries `name`.
  Signatures stay keyed by identity.
- **The regression's synthetic removal request seals into a copy of the store,** so the live store
  holds only the releases the dossiers define.
- crypto_wallet's `CR_1` is rebased again. The runbook and `CLAUDE.md` give snapshots by folder.
- **Idea P24 is on the roadmap:** a chain of releases like a chain of blocks.

### Gate
- `--clean`: 576 of 576.
- The four measures:
  - 14 of 14 laws have a planted defect;
  - 373 of 373 planted defects are refused;
  - 43 of 43 removed rules are noticed;
  - no unplanned escape.
- Genesis: `local_unsigned.0:binding` `179914535a33…`.

### Open
- `signed_federated` runs every node role in one process; a real federation is open.
- A release package carries no signatures yet.
- The independent conformance checker, and standard revision `v2`.
