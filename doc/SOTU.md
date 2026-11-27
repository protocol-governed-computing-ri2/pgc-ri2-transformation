# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-27 · Each system seals three parts, and one snapshot holds them as members

### What changed
- **D41 is built.** Every system has three parts: policy, behavior and binding. `PERB` and `DERB`
  hold the bindings, in each system's binding part. Law K7 checks each binding's place.
- **The root is a member tree** (`pgc-ri2-snapshot-v1`, `SPECIFICATION.md` §3.3). It lists members,
  one per system. Each member lists its parts in order, each with its own digest. The projections
  sit beside the members. Provenance names the parts each seal changed, in `seals`.
- **A genesis seals in three steps.** Construction judges `GENESIS_<NAME>.yaml` once, then seals
  its policy, its behavior and its binding as three snapshots. A domain still arrives in three
  proposals, so every chain is 3 + 3 seals.
- **Only a complete snapshot runs.** `run`, `run-cases` and `serve` refuse a snapshot whose
  members lack a part. A component check still reads the snapshot before its binding.
- **A removal names its part.** Construction keeps each removed artifact's kind for the seal.
- crypto_wallet's `CR_1` is rebased on its rebuilt first release. The runbook finds the genesis
  by its binding seal.

### Gate
- `--clean`: 576 of 576.
- The four measures:
  - 14 of 14 laws have a planted defect;
  - 373 of 373 planted defects are refused;
  - 43 of 43 removed rules are noticed;
  - no unplanned escape.
- Genesis: `local_unsigned` `d0e5d539…`, sealed as policy, behavior and binding.

### Open
- D42's names (`ROADMAP.md` item 9).
- `signed_federated` runs every node role in one process; a real federation is open.
- A release package carries no signatures yet.
- The independent conformance checker, and standard revision `v2`.
