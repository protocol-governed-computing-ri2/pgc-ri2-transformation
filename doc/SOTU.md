# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-15 · dev/7 opens: the design set rewritten for state workflows

### Changes Made

Instance 6 is cut, tagged and pushed in all eight repositories, and development continues on
`dev/7`. This session rewrote the design and changed no code. Nothing on `dev/7` is committed yet.

1. **`reference/` became `design/`,** the canonical home of the design. Twelve numbered design
   documents replace papers `00` to `05` and the four format documents: 1a model and foundation, 1b
   terms, 2a systems, subsystems and federations, 2b domains and subdomains, 3a atomic workflows, 3b
   state workflows and records, 3c events, 3d transports, and 4a to 4d the process and formats.
   `design/README.md` lists them, says when each changes, and gives the reading order: 1b, 1a, 2a.
   A citation says "design 2a §7". A bare label such as `6c` §7 names the standard.
2. **New terms (design 1b).** The atomic workflow replaces the Domain Atom. Eight platform state
   workflows (`PBSW`, `CREATE_RECORD` to `DELETE_RECORD_TYPE`) alone read and change records. A
   record replaces the State Atom as a stored instance. A subsystem is the stakeholder's grouping of
   domains, one per domain, outside governance. A federation is true when its members answer to
   two or more authorities that each accept it, and otherwise a composition. Governed unit,
   dossier index, component contract, guard, request identity and effect journal are new names.
3. **D104 in `DESIGN.md`.** The eight state workflows take the place of 43 per-workflow storage
   components, about 11,900 lines of Rust. Rules leave code. The burden of correct storage moves
   upstream to one verified platform code base. Spine rule 8 and §15 now say so, and Part IV lists
   every kind code.
4. **Clean-up.** Every live reference to the old folder, files and papers points at the design
   documents: CLAUDE.md, the `.github` documents and regression script, each repository's
   `ARCHITECTURE.md`, the catalogs, tool docstrings and code comments. `template_to_schema.py`
   reads the new paths, and `CR_SCHEMA.md` was regenerated.

### Build & Test Status

**NOT RUN, by decision.** The old regression is retired. The conformance suite in
`pgc-ri2-conformance` becomes the regression as it grows. Every changed Python tool compiles. Rust
changes are comments only.

### Open Issues

- **The drafts are deleted.** Design 1a and 3b absorbed the foundation and state workflow drafts.
  The conformance requirements are written afresh when `pgc-ri2-conformance` starts.
- **Each repository's `ARCHITECTURE.md` still describes instance 6's code,** including "atom" in
  names such as the inspector's Atoms page. Each changes as a slice changes its code.
- **Frozen, as decided:** `pgc-ri2-domains`, `pgc-ri2-federations` and `.github/INSTANCES.md` keep
  their old words. Design 1b §9 maps each retired name.

### Architectural Concerns

- **Open questions the design documents name:** the syntax of a state workflow call (design 3b
  §15); whether a read-only run announces an event (design 3a §13); where a system declares its
  subsystems and their expected capabilities (design 2b §8); retrying after an outside effect
  (design 3b §15).
- **Fuel for state workflows.** If they run natively in the runtime, their cost needs a declared
  model in place of measured fuel.

### Next Session Should Start With

Take in the experts' review of `pgc-ri2-transformation/design/`. Then plan the first slice: the state workflows in the
runtime under one domain, with `pgc-ri2-conformance` started alongside it.
