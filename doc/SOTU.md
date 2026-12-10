# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-09 · slice 1 done: atoms and subdomains inside a domain

### Changes Made

Slice 1 ran steps 1 to 10b, all committed on `dev/4` in every repository. The plan is
`doc/PLAN_SLICE_1.md`, and each decision is in `reference/DESIGN.md`.

1. **Subdomains and the State Atom (steps 1 to 3, paper 03).** The kind `DPSD`, a `subdomain` field
   on object types, link types and workflows, laws M1 to M6, S8 and A1, ledger question B-7,
   reference fields with `of`, and declared reads that the runtime enforces.
2. **web_wallet replaces crypto_wallet (steps 4 to 7).** Two signed CRs: CR_0 the identity
   subdomain with lightweight KYC, CR_1 the wallet subdomain with one Ethereum account per user and
   the developer-written EIP-55 transform. It builds on `signed_federated` unchanged.
   `crypto_wallet` is deleted.
3. **The store and the dossier (steps 4b, 4c).** One folder per system, one file per artifact
   release (D61). Every dossier lists its files in `MANIFEST_<SYSTEM>.yaml`, and the tools read only
   that (D62).
4. **The suite (step 7b).** Five domains: Collatz, address_book, book_library, web_wallet and
   web_mail. web_mail's CR_1 to CR_3 merge into one signed CR_1. `regression.sh` prints sections with
   totals and times and failures in full, and takes `--domain <name>` and `--verbose`.
5. **Three layers (step 7c, D63).** The snapshot holds what runs, the release adds the signed
   requirements and the proof, and the inspector renders reading views on demand. The package drops
   `views/`.
6. **One event per atom (steps 8, 9, D64).** address_book and book_library announce one event per
   workflow. Law E1 holds it at the ledger and at construction, with planted defects. The genesis
   resealed: `local_unsigned.0:binding` is `00c5aadf7f79…`.
7. **The component (step 10, D65).** RI-2's unit of capability code is the component, in every
   tool, flag, folder and message: `ledger_to_components.py`, `plant_component.py`, `--components`,
   `component_cache/`. Slice 4's larger unit is the atom package. No identity changed.
8. **The atom view and the envelope (step 10b, D66).** `PBRO_OPERATIONS` gives each atom its
   subdomain and its reads across subdomains, and the inspector's Atoms page groups them. Each
   stored record carries its State Atom envelope: revision, state, `written_by` and snapshot.
9. **Canonical documents.** Papers 00 to 05 live in `reference/` and state what holds now. The
   roadmap (`doc/ROADMAP.md` §5) holds slices 2 to 4.

### Build & Test Status

**PASSING**, with one regression check fixed after the run.

- `regression.sh --clean`: 640 passed, 1 failed, in 20m32s. Genesis `00c5aadf…`, bindings
  `28f4b50e…`. Every one of 359 regenerated files equals its committed bytes.
- Law coverage 25 of 25, defect detection 422 of 422, mutation detection 49 of 49, 0 unplanned
  escapes.
- The one failure was "the store holds each artifact and component once": Finder's `.DS_Store` files
  sat in two of the store's folders. The check now skips dot files, as acceptance does, and reads
  `once` on the live store. That fix is uncommitted in `.github`.

### Open Issues

- The `.github/process/regression.sh` dot-file fix is uncommitted.
- `process/RUNBOOK.md` and `INSTANCES.md` are frozen until the release. They still name `module`,
  `module_cache/`, `ledger_to_modules.py`, the old store layout and crypto_wallet.
- The regression's "Collatz with one operation that announces an event" section repeats what
  Collatz's own ledger declares, and could go.
- The ledger template's C-1 field list does not mention `of`.

### Architectural Concerns

- **E1's name rule is narrower than PGSpec-RI1 D-33.** Only an event that carries nothing must take
  an outcome's name, because only that event needs the name to announce (D53). Every domain meets
  the stricter rule anyway.
- **Sealed keys keep `module`.** The execution plan's handler and the run and derivation records
  name the digest of WebAssembly's core module under `module`. A rename would reseal everything.
- **The envelope's `state`** comes from the workflow's declared `to`. A link type has none, so its
  state is empty.
- **The store layout follows the execution unit.** Atom packages would sit at
  `packages/<ns>/<SUBDOMAIN>/<ATOM>.<m>.wasm` (roadmap slice 4).

### Next Session Should Start With

Commit the regression's dot-file fix in `.github`. Then close slice 1 for release: bring
`process/RUNBOOK.md` and `INSTANCES.md` current, merge `dev/4` to `main` as one commit per
repository and tag `instance-4` (runbook §11). Then plan slice 2, event activation inside a domain,
from roadmap §5 and papers 04 and 05.
