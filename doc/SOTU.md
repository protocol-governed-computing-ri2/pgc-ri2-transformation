# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-27 · D41 to D44 built; the standard's v2 draft written, RI-2 checks against it

### Changes Made
Every change is committed on `dev/4` in all seven repositories. Nothing is uncommitted.
- **D41:** each system has three parts, policy, behavior and binding. `PERB` and `DERB` hold the
  bindings, and law K7 checks each binding's place. One snapshot holds platform and domain as
  members, a genesis seals in three steps, and only a complete snapshot runs.
- **D42:** each snapshot carries a name, such as `crypto_wallet.1@local_unsigned.0:binding`.
  `snapshots/names.json` binds each name to its identity. A genesis seals under `genesis/`. A
  domain's release number is its change request's number.
- **D43:** a release folder stores each artifact and component once. A seal folder holds its
  `root.json` and projections, and acceptance finds each leaf down the baseline chain.
- **D44:** law N1, a name mirrors the reference it rests on, lives in seven kind contracts.
  `platform::PBRO_OPERATIONS` and the inspector's Operations page show each operation whole.
- **The standard's `v2` draft**, on branch `v2-draft` of the standards repository, commits
  `216bc28` and `f924546`. It carries Changes 1 to 5 of `doc/PROPOSED_STANDARD_REVISION.md`, adding
  ID-16 and SU-13. It also restates Parts I to VII in plain, active wording that changes no
  obligation. `VERSION` still reads `v1`.
- **Changes 6 to 9 of the standard's `v2` draft** give laws S1, S3, S4 and G3 requirement text:
  EX-19, EX-20, EX-21 (`3a` §6.3) and IB-16 (`5a` §6). Change 6 corrects two `1a` definitions. K2
  is already EX-8, and N1 stays a kind-level naming rule. `PPCN_EXECUTION_MODEL` and
  `PPCN_GOVERNED_INTERACTION_BOUNDARY` gain rows with the gap `added_in_v2`, and
  `PROPOSED_STANDARD_REVISION.md` records Changes 6 to 9 with none left to draft. The genesis is
  resealed, and `CR_1_DIFF_WALLET.md` is rebased again.
- **The standard's `v2-draft` is also copyedited** for plain, short wording (commits `cfe424a`,
  `0c96fef`, `e62a10d`). No obligation changed. RI-2's census and all 23 row checks pass against it.
- `doc/PROPOSED_STANDARD_REVISION.md` says the draft carries Changes 1 to 5 and the restatement.
- **Rows ID-16 and SU-13** join `PPCN_IDENTITY_AND_ADDRESSING` and `PPCN_SUPERSESSION`, with the
  new gap `added_in_v2`: the `v2` draft adds the requirement, and RI-2 already meets it. The kind
  contract `PPKC_PLATFORM_CONSTITUTION`, `check_rows.py` and `CONSTITUTION_ROWS.md` admit the gap.
  At the `v2` cut, both rows drop it. The genesis is resealed, and `CR_1_DIFF_WALLET.md` is rebased
  onto the rebuilt crypto_wallet release 0.

### Build & Test Status
- **PASSING.** `regression.sh --clean` after Changes 6 to 9, three passes: 454, then 520 of 522,
  then 579 of 579, with the standard's checkout on `v2-draft`. The first two failed only where the
  reseal left crypto_wallet's change request on the old release, as before.
- The four measures: 15 of 15 laws have a planted defect, 375 of 375 planted defects are refused,
  43 of 43 removed rules are noticed, and no defect escapes unplanned.
- **Genesis: `local_unsigned.0:binding` `c9eddf50ce69…`**, after rows EX-19 to EX-21 and IB-16
  changed two platform constitutions.

### Open Issues
- None in RI-2. All known issues are resolved.
- RI-2 is not ready to release, by the owner's decision. Signed release packages (`ROADMAP.md`
  open work, item 1) and stable release numbers (idea P24) wait until it is.

### Architectural Concerns
- **Stable numbering.** On a released platform, every name binds one identity forever. Chain height
  (P24) may replace the change-request number.
- **Whether the ledger enters the snapshot** (`ROADMAP.md`, open decision 3).

### Next Session Should Start With
Apply the owner's offline review of the standard's `v2-draft`. Then decide whether to audit the 146 `pending` constitution rows, many of which may be
stale now that the runtime, web edge and inspector exist.
