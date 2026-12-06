# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-06 · the lane map proven against the kind contracts; kind contracts written once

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
2. **A kind contract's author writes only what its block cannot say (D59).** `draw_reading_views.py`
   writes each contract's view as the whole contract. The 39 kind contracts drop 819 of 2,416 prose
   lines. `--compare` reports any shared part written out again.
3. **The genesis identities stay.** `local_unsigned` is still `ab80f098…`, and `signed_federated`
   builds to `768da7a5…` before and after.

### Build & Test Status
- Both platforms: 0 lane map findings over about 190 answer sets each; a planted map is refused.
- Every kind contract's view equals its file before the change, apart from wording.
- **A full `regression.sh --clean` has not run since these changes.** A default (scratch) run passed
  the new checks, then failed the `web_mail` chain: that chain needs `--clean`, and the scratch run
  rewrote `web_mail`'s generated files.

### Open Issues
- **The default regression mode cannot build the `web_mail` chain.** The registry holds `CR_3`'s
  artifacts when the chain rebuilds `CR_1`. Run `--clean`, or make the chain build in a copy.
- **Moving contract-only facts into the lane map (option B) is deferred.** It would generate 14 kind
  contracts. Revisit it when the template gains many kinds or a third platform profile arrives.
- **Constitutions, projection contracts and the other shared artifacts** still carry prose the
  block could give. D59's approach extends to them.
- **`signed_federated` cannot serve clients or checkers.** They are declared with
  `verified_credential`, and this inspector verifies no credential.
- **`--show` prints any leaf.** It needs standing and leaves a record, but it is no declared read
  operation. Row IN-13 stays `pending`.
- **The standard's `v2` is drafted, not declared.** Rows for ID-16, SU-13, EX-19 to EX-21 and IB-16
  still carry `added_in_v2`.
- **A-24's question reads "How does the platform identify who reads it?"** Reword it at the next
  template revision.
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
`regression.sh --clean`, to confirm D58 and D59 end to end. Then D59 for the constitutions and
projection contracts, or the owner's next task. `v2` waits.
