# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-06 · the lane map proven against the kind contracts; shared policy written once

### Changes Made
The aim is fewer authored lines on the platform side, with nothing that can drift. Platforms keep
no CR: their policy follows the standard.

1. **`check_lane_map.py` proves the lane map against the kind contracts (D58).** It starts from a
   platform's seeds, changes one closed answer at a time as far as the template's rules allow, and
   judges every artifact the generator writes with the checker's field check. Its first run found
   five gaps that no platform had met:
   - the debug log had no rule for C12-1 "no", and recovery none for C4-1 "yes";
   - the interaction binding could write `not_applicable` (C7-2, C7-3);
   - a request log could name a store class the platform did not offer (C13-2).
   The lane map gained the two rules and writes `PBBD` only with an interaction boundary (A-1). The
   template and both platform ledgers gained rules for C4-2, C7-2, C7-3 and C13-2. No generated
   artifact changed.
2. **The author of a shared policy artifact writes only what its block cannot say (D59).**
   `draw_reading_views.py` writes each one's view as the whole artifact. The 74 shared files drop
   1,261 prose lines: 819 from the kind contracts and 442 from the constitutions, projection
   contracts and the rest. `--compare` reports any shared part written out again.
3. **`reference/` holds RI-2's permanent documents, and `doc/` is the workspace.**
   - `reference/`: `DESIGN.md`, `DOSSIER_PROCESS.md`, `CR_FORMAT.md`, `CONDITION_LANGUAGE.md`,
     `RELEASE_PACKAGE.md` and an index. `CR_SCHEMA.md` moves to `catalogs/`, beside the template it
     serves.
   - `doc/`: `SOTU.md`, `ROADMAP.md` and `PROPOSED_STANDARD_REVISION.md`, which leaves when `v2` is cut.
   - The domain modeling rules are `CR_FORMAT.md` §9. The constitution row is `DESIGN.md` §19a. The
     PGSpec-RI1 decisions the tools cite are `DESIGN.md` §2a, one row each.
   - Gone, kept in history: `CR_RECORD.md`, `CR_TRAIL.jsonl`, `CONSTITUTION_ROWS.md`'s account of
     what it proved, and `doc/README.md`. Their open items moved to `ROADMAP.md` and to the proposed
     revision's changes still to draft.
4. **Two parked items closed.**
   - `regression.sh` builds `web_mail`'s whole chain in a copy, then writes its generated folders
     back, so the default mode builds the chain too and leaves the tree as committed.
   - A-24 reads "How does the platform identify a reader?" in the template and both ledgers.
5. **The genesis identities stay.** `local_unsigned` is still `ab80f098…`, and `signed_federated`
   builds to `768da7a5…` before and after.

### Build & Test Status
- **The last `regression.sh --clean`: 605 passed, 8 failed,** on genesis `ab80f098…`, bindings
  `3cba3bc2…`. All eight trace to one prose edit made while it ran: the genesis proposal pinned the
  file's earlier digest. On the committed files the construction cases pass 12 of 12, and the
  reference checker admits all 27 candidates. Both platform builds give the same genesis identities.
- Both platforms: 0 lane map findings over about 190 answer sets each; a planted map is refused.
- Every shared file's view equals the file before the change, apart from wrapping and the eight
  kind contract rewordings.

### Open Issues
- **Moving contract-only facts into the lane map (option B) is deferred.** It would generate 14 kind
  contracts. Revisit it when the template gains many kinds or a third platform profile arrives.
- **The domain ledger template and laws still cite `doc/` paths** in their opening lines. Every
  domain's derivation record pins the template's digest, so fix both at the next template revision.
- **A constitution's `Conditions it defines` table** stays written: the block's conditions hold no
  human description of what each refuses.
- **`signed_federated` cannot serve clients or checkers.** They are declared with
  `verified_credential`, and this inspector verifies no credential.
- **`--show` prints any leaf.** It needs standing and leaves a record, but it is no declared read
  operation. Row IN-13 stays `pending`.
- **The standard's `v2` is drafted, not declared.** Rows for ID-16, SU-13, EX-19 to EX-21 and IB-16
  still carry `added_in_v2`.
- **`web_wallet` builds outside the regression** (PGSpec-RI1 D-46). `--clean` moves the live set
  aside; rebuild `web_wallet` with runbook §7b and `web_mail` with §7a.

### Architectural Concerns
- **The owner holds the standard's `v2`** (open decision 1). `web_mail` is finished, and more work,
  beyond `ROADMAP.md`, comes first.
- **Idea P26, a rule per read operation,** stable numbering (P24) and whether the ledger enters the
  snapshot (open decision 3) are unchanged.
- **A new idea, "functional atoms",** was discussed and not recorded: a workflow, with its intent,
  event, contracts, binding and transports, as a globally addressable unit sealed and changed alone,
  composed into domains. Its open point is who owns state: each atom alone, or the domain.

### Next Session Should Start With
`regression.sh`, once in the default mode and once with `--clean`, to confirm the `web_mail` chain
in both. Then the owner's next task. `v2` waits.
