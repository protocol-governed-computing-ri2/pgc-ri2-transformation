# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-12-05 · PGSpec-RI1 subsumed: CR tools by stage, each CR in its domain

### Changes Made
The `web_mail` `CR_0` work and D53 to D55 are committed. This session moved PGSpec-RI1 into RI-2's
repositories in five steps, each passing `regression.sh --clean` before the owner committed it. The
owner then deleted `pgc-ri2-specifications`, `pgspec-ri1-engine` and `pgspec-ri1-domains` from
GitHub, with the plan and the `take-1` tag. `CR_RECORD.md` and `CR_TRAIL.jsonl` are what remains.

1. **Orchestration is parked.** The tag `orchestration-parked` keeps `orchestration/`, its document
   and its test. The workspace drops its skills, hooks, `.claude/settings.json` and
   `transformation_log/`.
2. **D56, a tool's folder names its stage, and its file name names its kind.** `tools/` holds
   `build.py`, then `change_request/`, `ledger/`, `lanes/`, `proposal/`, `evidence/`, `release/`,
   `lib/` and `tests/`. A transformation is `<from>_to_<to>.py`, a check `check_<what>.py`, a drawing
   `draw_<what>.py`. Every snapshot identity stayed the same. Renamed modules are still imported under
   their old names, such as `import check_ledger as ledger`.
3. **The CR tools move in as `tools/change_request/`:** `number_lines.py`, `cr_to_package.py`,
   `check_cr.py`, `package_to_ledger.py`, `draw_diagrams.py` and `template_to_schema.py`. `doc/` gains
   `CR_FORMAT.md`, `CR_SCHEMA.md` and `DOMAIN_MODELING_RULES.md`, and `catalogs/` gains
   `CR_TEMPLATE.md`. Runbook §9a gives the commands.
4. **Each signed CR lives in its domain's dossier,** as
   `dossier/change_requests/cr_<n>/CR_<n>_REQUEST_<DOMAIN>.md`, with its committed `diagrams/`. Each
   tool takes the CR file, and refuses one whose name disagrees with its folder or its DN-1.
   `package_to_ledger.py` writes the ledger and decision log into `dossier/` and the case requests
   into `verification/`. `check_cr.py` reports a committed projection that differs from a fresh one.
   The regression checks all three CRs: `web_wallet`, `collatz_conjecture` and `web_mail`.
5. **`pgc-ri2-specifications` is retired.** Its record and trail are `doc/CR_RECORD.md` and
   `doc/CR_TRAIL.jsonl`, closed, and cited as "PGSpec-RI1 D-n". Its open questions join
   `ROADMAP.md`'s open decisions. D57 has since settled two of them. `DOSSIER_PROCESS.md` §6a holds the rules for CR work. The
   method log and the trail stop: decisions go to `DESIGN.md`, the state to this SOTU.

6. **Every stage now reads as the pipeline.** `ledger_to_run_cases.py`, `registry_to_derivation.py`,
   `snapshot_to_package.py`, `package_to_public_copy.py` and `package_to_tag.py` take the D56 form.
   The ledger library moves to `lib/ledger.py`. `ledger/check_ledger.py` keeps `check`, `next`,
   `digest`, `view` and `rebase`, and `ledger/diff_to_ledger.py` replaces `apply`. Every module is
   imported under its own name. Runbook §9 opens with the pipeline map and runs in pipeline order,
   change requests first: the old §9f is §9a, and §9a to §9e move down one letter.

### Build & Test Status
- **`regression.sh --clean`: 590 passed, 0 failed,** on genesis `ab80f098…`, bindings `3cba3bc2…`. It adds six CR
  checks to the 584 before.
- **The three CRs** check with 0 problems and the same package digests as before the move:
  `web_wallet` `cdbdc1bd…` (80 elements, 3 notices), `collatz_conjecture` `5fa0436f…` (54, 1),
  `web_mail` `da53532b…` (37, 1). Each committed projection equals a fresh one.
- **Probes:** `check_cr.py` refuses a stale committed ledger. The tools refuse a CR file whose name
  disagrees with its DN-1, and one filed under the wrong `cr_<n>`.

### Open Issues
- **`signed_federated` cannot serve clients or checkers.** They are declared with
  `verified_credential`, and this inspector verifies no credential.
- **`--show` prints any leaf.** It needs standing and leaves a record, but it is no declared read
  operation. Row IN-13 stays `pending`.
- **The standard's `v2` is drafted, not declared.** Rows for ID-16, SU-13, EX-19 to EX-21 and IB-16
  still carry `added_in_v2`.
- **A-24's question reads "How does the platform identify who reads it?"** Reword it at the next
  template revision.
- **`web_wallet` and `web_mail` build outside the regression** (PGSpec-RI1 D-46, D-80). Their CRs are
  checked in it. `--clean` moves their live snapshots aside; rebuild them with runbook §7b and §7c.
- **The renamed modules' old import names** can be tidied in a later sweep.

### Architectural Concerns
- **A later CR holds only its change** (D57). `cr_to_package.py` composes the full package, and
  `package_to_ledger.py` writes the diff. Both tools still need that change.
- **Idea P26, a rule per read operation,** stable numbering (P24) and whether the ledger enters the
  snapshot (open decision 3) are unchanged.
- **A new idea, "functional atoms",** was discussed and not recorded: a workflow, with its intent,
  event, contracts, binding and transports, as a globally addressable unit sealed and changed alone,
  composed into domains. Its open point is who owns state: each atom alone, or the domain.

### Next Session Should Start With
`web_mail`'s `CR_1`, open a message, under D57: release `CR_0` with `--package`, then build D57's
composition and diff into the CR tools.
