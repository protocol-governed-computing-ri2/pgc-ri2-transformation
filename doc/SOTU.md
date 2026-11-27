# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-27 · D41 to D44 built; the standard's v2 draft starts

### Changes Made
Every change is committed on `dev/4` in all seven repositories. Nothing is uncommitted.
- **D41:** each system has three parts, policy, behavior and binding. `PERB` and `DERB` hold the
  bindings, and law K7 checks each binding's place. One snapshot holds platform and domain as
  members, a genesis seals in three steps, and only a complete snapshot runs.
- **D42:** each snapshot carries a name, such as `crypto_wallet.1@local_unsigned.0:binding`.
  `snapshots/names.json` binds each name to its identity. A genesis seals under `genesis/`. A
  domain's release number is its change request's number, and development is decided by the
  platform release.
- **D43:** a release folder stores each artifact and component once. A seal folder holds its
  `root.json` and projections, and acceptance finds each leaf down the baseline chain.
- **D44:** law N1, a name mirrors the reference it rests on, lives in seven kind contracts.
  `platform::PBRO_OPERATIONS` and the inspector's Operations page show each operation whole.
- **Also:** the store keeps no `successors/`, since construction checks RP7 from the roots. Built
  modules live in `module_cache/`, a build cache. The regression's synthetic removal request seals
  into a scratch store.

### Build & Test Status
- **PASSING.** `regression.sh`, scratch mode, run today for this handoff: 218 of 218.
- **PASSING.** The owner's last `regression.sh --clean`: 579 of 579.
- The four measures: 15 of 15 laws have a planted defect, 375 of 375 planted defects are refused,
  43 of 43 removed rules are noticed, and no defect escapes unplanned.
- Genesis: `local_unsigned.0:binding` `d56d37891746…`.

### Open Issues
- None in RI-2. All known issues are resolved.
- RI-2 is not ready to release, by the owner's decision. Signed release packages (`ROADMAP.md`
  open work, item 1) and stable release numbers (idea P24) wait until it is.

### Architectural Concerns
- **Stable numbering.** On a released platform, every name binds one identity forever, and a
  change needs a new change request. Chain height (P24) may replace the change-request number.
- **Five silences of the standard**, S1, S3, S4 with K2, G3 and N1, still need requirement text
  (`PROPOSED_STANDARD_REVISION.md`, "Changes still to draft").
- **Whether the ledger enters the snapshot** (`ROADMAP.md`, open decision 3).

### Next Session Should Start With
Continue the standard's `v2` draft in `~/protocol-governed-computing-standards/standards`, on branch
`v2-draft`: carry Changes 1 to 5 of `PROPOSED_STANDARD_REVISION.md` into `spec/` and
`revisions.md`, then restate Parts I to VII in plain, active language. Check every requirement ID
and force word old against new before declaring.
