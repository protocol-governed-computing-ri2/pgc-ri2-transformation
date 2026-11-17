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
- Capabilities and read operations are derived from a checklist's answers, not chosen.
- A profile change is accepted jointly: the platform architect and a domain-side party. While one
  person holds both roles, a profile records its externality as pending a second acceptor.

### State
- All development happens in `pgc-ri2-transformation`. `.github` holds only what applies to every
  repository, and is empty for now.
- `dossiers/local-unsigned/` is slice 1's dossier: one machine, unsigned, evidence stored locally.
  Its checklist has 59 items, 2 undecided (A-2, A-22).
- `dossiers/signed-federated/` answers the same 59 items for a signed federated platform.
- `lanes/` holds the authored set. Today it holds three unaccepted drafts.
- `tools/checklist_seeds.py` generates each dossier's seeds into its `seeds/` folder. It uses only
  the Python standard library. It refuses a `one` item with two answers, a `requires` naming a missing item,
  and an item that seeds two lanes.

### Next
1. Review the three hand-written lane artifacts in `lanes/` for readability: `PPNP`, `PPEP` and
   `PBPL`. They are unaccepted drafts, and show what the generator must later produce.
2. Route configuration items (C1-5, C1-6) to deployment configuration instead of `PBPL`, and add an
   environment-profile claims item to the catalog.
3. Fix the full kind-code set (A-2) and the platform invariant library (A-22).
4. Declare the answer-to-capability mapping and the gate declarations as kinds, so neither becomes
   code.
5. Make a `why` field required on every policy answer, so the checklist keeps its reasons.
6. Parked for the first happy-path run, then needed before any new checklist is written: coherence
   rules in every checklist and their check in the seed tool (parking lot item P23).
