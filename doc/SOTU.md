# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-27 · Snapshots carry names, and the store is laid out by them

### What changed
- **D42 is built.** Each root declares its name: `local_unsigned.0:binding`, or
  `collatz_conjecture.1@local_unsigned.0:policy`. The identity stays the digest of the root.
- **A proposal declares its release name** (`name:`, and `draft_proposal.py --name`). Construction
  adds the part a seal seals first.
- **The store follows the names.** `<store>/<platform>.<n>/<part>/` holds a genesis seal, and
  `<store>/<platform>.<n>/<domain>.<m>/<part>/` a domain seal. `<store>/names.json` binds each
  name to its identity. Acceptance check 1 reads the identity from that index.
- **Release numbers.** The platform stays `.0`. A domain is `.0` in the workspace, `.1` when first
  packaged, and its predecessor's number plus one for each change request. A name with a `0` in
  it is development, and rebuilding it replaces it. Every other name binds one identity forever.
- **Construction replaces a development folder only after every check passes.** Before this fix,
  a refused second head deleted the folder of the head it refused to replace.
- **A release package carries its own `snapshots/names.json`,** and its root carries `name`.
  Signatures stay keyed by identity.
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
