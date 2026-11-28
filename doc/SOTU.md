# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-27 · Orchestration built over build.py, tried on Collatz, and closed

### Changes Made
Every change is committed on `dev/4`. Only `pgc-ri2-transformation` changed. Nothing is
uncommitted.
- **Orchestration** (`orchestration/`, design in `doc/ORCHESTRATION.md`) runs a system's `CR_0`
  ledger through `build.py` one checkpoint at a time: P1 to P3 for a platform, D1 to D5 for a
  domain. Each checkpoint reruns the build from stage 1 and writes a review sheet. A person accepts
  or rejects each sheet, and acceptance names the digest of every file the checkpoint covers.
  `orch.py` starts, continues, reports, logs and analyzes a run.
- **Review sheets** (`orchestration/sheets/`) give the facts a reviewer needs first. They name only
  the files whose bytes changed, and list each seal and each check record. D4 matches each binding
  to its check record, and D5 gives the completeness measures and each planted defect's result.
- **`build.py`** gains `--through <stage>` and `--log <file>`. The log keeps one JSON line per
  command, with what it wrote, sealed and recorded, and each check's `ok` and `FAIL` lines.
  `platform_seeds.py` prints a `wrote` line for each seed.
- **Runs live in the workspace's `transformation_log/<system>.CR_<n>.<UTC time>/`.** It sits
  outside every repository, the clean-up leaves it alone, and a person deletes old runs. One run is
  kept: `collatz_conjecture.CR_0.20261128T033534Z`, D1 to D5 accepted.
- **Claude Code's hook and rules** (`orchestration/hooks/claude_log.py`, workspace
  `.claude/settings.json`, reference copy `orchestration/claude_settings.json`). The guard denies
  a worker the accept and reject commands. The logger writes each Bash, Edit and Write call into
  the open run, which `transformation_log/ACTIVE` names. Three skills, `orch-start`,
  `orch-continue` and `orch-status`, are linked from the workspace's `.claude/skills/`.
- **`tools/tests/orchestration_cases.py`** runs T1 (rebuild from nothing, same bytes and
  identities), T7 (complete log), T3 (a file changed after acceptance) and T4 (a rejection).

### Build & Test Status
- **PASSING.** The owner ran `regression.sh --clean` after the last orchestration commit, and it
  passed. `orchestration_cases.py` on Collatz: 4 cases, 0 failed.
- **The pipeline is idempotent for the system.** A rerun gives the same generated files and the same
  snapshot identities. Records are append-only: each run adds a run folder and new evidence files,
  whose determinative parts are the same.
- **Genesis: `local_unsigned.0:binding` `c9eddf50ce69…`**, unchanged.

### Open Issues
- None in RI-2. All known issues are resolved.
- The owner closed orchestration. It added little over one `build.py` command. Its unbuilt parts
  stay unbuilt unless the owner reopens it: tests T2, T5 and T6, a quote-aware splitter for
  `orch analyze`, and an allowlist drawn from the logs.
- RI-2 is not ready to release, by the owner's decision. Signed release packages (`ROADMAP.md`
  open work, item 1) and stable release numbers (idea P24) wait until it is.

### Architectural Concerns
- **Stable numbering.** On a released platform, every name binds one identity forever. Chain height
  (P24) may replace the change-request number.
- **Whether the ledger enters the snapshot** (`ROADMAP.md`, open decision 3).

### Next Session Should Start With
Apply the owner's offline review of the standard's `v2-draft`. Then decide whether to audit the 146
`pending` constitution rows, many of which may be stale now that the runtime, web edge and inspector
exist.
