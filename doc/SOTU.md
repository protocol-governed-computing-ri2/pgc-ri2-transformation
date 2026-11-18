# SOTU Handoff — RI-2

Newest entry first. Read before starting work; update before stopping.

## SOTU Handoff — 2026-11-16 · the start

### Decisions
- RI-2 starts with the human side. People define the platform in readable artifacts, and the
  machine side is built to consume them. Rust is the default language, and WebAssembly components
  the default form of capability code.
- The architecture is `doc/RI-2_ARCHITECTURE_DISCUSSION.md`: six principles, the four-lane spine,
  the determination contract, four-letter kind codes (`PP`, `PB`, `DP`, `DB`), the Merkle snapshot,
  three slices, six open decisions and a parking lot of 22 ideas.
- A dossier is the collection of documents that fully defines a system's requirements. A designer
  owns one document per platform: a checklist. A machine generates two seeds from it, one per
  platform lane. Nobody edits a seed.
- Capabilities, read operations, and the platform's constitutions and invariants are derived from a
  checklist's answers, not chosen. No invariant of the standard is optional (`6a` §4).
- The platform kind codes are closed: 19 codes. A concept earns its own kind only through a separate
  owner, a separate change rhythm, or reuse. The trust root and read policy are sections of `PPNP`.
- Configuration items seed no kind. They go to a separate deployment file, outside the snapshot.
- The hand-written lane artifacts `PPNP`, `PPEP` and `PBPL` passed the readability review. They are
  the format the generator must produce.
- A profile change is accepted jointly: the platform architect and a domain-side party. While one
  person holds both roles, a profile records its externality as pending a second acceptor.

### State
- All development happens in `pgc-ri2-transformation`. `.github` holds only what applies to every
  repository, and is empty for now.
- `dossiers/local-unsigned/` is slice 1's dossier: one machine, unsigned, evidence stored locally.
  Its checklist has 59 items, 1 undecided (A-2, waiting on the domain policy codes).
- `dossiers/signed-federated/` answers the same 59 items for a signed federated platform.
- `lanes/` holds the authored set. Today it holds three unaccepted drafts.
- `tools/checklist_seeds.py` generates each dossier's seeds into its `seeds/` folder. It uses only
  the Python standard library. Configuration items go to a separate deployment file, which stays
  out of the snapshot. It refuses a `one` item with two answers, a `requires` naming a missing item,
  and an item that seeds two lanes.

### Next
1. Author the platform constitutions (`PPCN`) and invariants (`PPIV`), starting with what
   construction checks at genesis: machine block, kind vocabulary, identity, construction,
   snapshot, projection, supersession, enforcement and refusal, and evidence.
2. Declare the answer-to-capability mapping and the gate declarations as kinds, so neither becomes
   code.
3. Make a `why` field required on every policy answer, so the checklist keeps its reasons. The
   generator can copy a reason; it cannot invent one.
4. Hand-write the remaining platform behavior targets, then build the generator for both platform
   lanes against the accepted format.
5. Parked for the first happy-path run, then needed before any new checklist is written: a shared
   catalog artifact, `dossiers/CATALOG_PLATFORM_V0.md`, holding the items, their answers and the
   coherence rules. Each checklist names the catalog version it answers. The rules live in the
   catalog, not in the checklists (parking lot item P23).
