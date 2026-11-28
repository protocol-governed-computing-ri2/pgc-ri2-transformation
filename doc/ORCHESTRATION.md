# Orchestration

identity: `ORCHESTRATION`

Orchestration runs the transformation of a finished ledger through to its run cases, stage by
stage. It stops at each checkpoint so a person can review the stage's outputs and accept or
reject them. Any worker can drive it: a person at a shell, a local model or a frontier model. The
worker decides nothing, because every step is deterministic. Orchestration logs every command a
worker runs, so a person can see, authorize and later analyze them. This document grows as the
pipeline gets used, and its history lives in the repository.

---

## 1. Goals

1. **Orchestration automates the whole path** from a confirmed ledger to a run of its run cases.
2. **A person accepts each checkpoint** before the next stage starts.
3. **Each checkpoint hands the reviewer a review sheet**: what the stage produced, what to look at,
   and how to decide.
4. **Any worker gets the same result.** The skills hold instructions only, and the scripts hold
   the steps.
5. **Orchestration logs every command**, in time order, with the worker that ran it.
6. **A person can analyze the logs across runs**, to sort commands into kinds to allow, block or
   replace.

---

## 2. What already exists

**`tools/build/build.py` already runs the pipeline.** It calls the transformation tools in a
fixed order, decides nothing of its own, and stops at the first refusal with the stage and the
cause. Orchestration reuses it and adds three things: stops between stages, review sheets, and
the command log.

A platform builds in five stages:

| Stage | Produces |
|---|---|
| 1 seeds | One seed per lane, from the platform ledger |
| 2 lanes | The platform's own lane artifacts, from the seeds |
| 3 genesis proposal | The proposal over the platform's registry and the shared one, matched against the capability map |
| 4 modules | One module per platform capability, built and named by its digest |
| 5 genesis seal | The three genesis snapshots: policy, behavior and binding |

A domain builds its platform first, then in eight stages:

| Stage | Produces |
|---|---|
| 1 declare | A ledger that checks clean, or the change request applied |
| 2 derive | The semantic model, the intents, the policy, the store modules, the behavior and the run cases |
| 3 seal policy | The policy snapshot on the genesis |
| 4 seal behavior | The behavior snapshot on the policy |
| 5 realize | Each component built and checked |
| 6 bind | The runtime bindings (`DERB`) and the executable snapshot |
| 7 run | The run record and the derivation record |
| 8 package | The release package, when asked for |

---

## 3. Checkpoints

**Orchestration groups the stages into checkpoints.** A person reviews where a stage turns a
human decision into machine output. Stages that only seal what the person already reviewed share
one checkpoint with the stage before or after them.

| System | Checkpoint | Stages | The reviewer judges |
|---|---|---|---|
| Platform | P1 | 1–2 | Do the seeds and lanes say what the ledger meant? |
| Platform | P2 | 3 | Is the set of read operations and capabilities right, including what the build left out? |
| Platform | P3 | 4–5 | Did every module build, and did the genesis seal? |
| Domain | D1 | 1 | Do the confirmed answers say what the designer meant? |
| Domain | D2 | 2 | Do the model, the policy, the behavior and the run cases follow from the answers? |
| Domain | D3 | 3–4 | Did policy and behavior seal on the expected baseline? |
| Domain | D4 | 5–6 | Did every component pass its checks, and did the bindings seal? |
| Domain | D5 | 7 | Did the run cases pass, and is the domain complete? |
| Domain | D6 | 8 | Does the package hold the whole chain? |

**Each checkpoint runs the build from stage 1.** Orchestration calls `build.py --through <stage>`
with the checkpoint's last stage. The build is deterministic, and construction seals an identity it
already holds without change. So the stages a person already accepted come back byte for byte, and
each checkpoint proves it again. An accepted file that comes back different stops the run.

**A checkpoint covers exact bytes.** Orchestration records the digest of every file in the system's
generated folders, every file the build wrote, and every identity it sealed. Acceptance names those
digests. The next checkpoint starts only when the current bytes match the accepted ones. If
anything changed after review, orchestration names the file and refuses to go on.

D6, the release package, waits until change requests come in.

**A rejection names what to change.** The reviewer records a reason. The fix goes into the ledger
or the change request, never into generated output. The next run starts again from stage 1.

---

## 4. The review sheet

**At each checkpoint, orchestration writes a review sheet** for the reviewer. A line such as "done
successfully, next" gives the reviewer nothing to act on. The sheet tells them what happened, where
to look and what to decide. Each sheet has the same seven parts.

1. **What this stage did.** Two or three plain sentences.
2. **What to look at first.** The facts a domain checkpoint's reviewer needs, read from the files
   and records its stages made. D2 counts the run cases by outcome and names each intent's ledger
   answers. D4 matches each binding to its check record and module. D5 gives the three measures of
   completeness and each planted defect's result.
3. **What changed.** Each file the stages wrote whose bytes changed, by name, grouped by folder. The
   files that came back with the same bytes appear as counts only. Then what git reports changed in
   the system's folder against the last commit, so a reviewer of a small change reads only the
   difference.
4. **What was sealed.** Each identity, with the inspector command that shows it.
5. **What the machine already checked.** The checks that passed, each with its record, so the
   reviewer does not repeat them.
6. **What only a person can judge.** Three to six questions for this checkpoint. Each one names the
   file or view that answers it.
7. **How to decide.** The accept and reject commands, and what each one does next.

**The machine writes the facts, and the worker may add a reading.** Orchestration fills parts 1 to
7 from the build's output, the tools' `wrote` lines and the evidence records. Every run gives the
same sheet for the same bytes. A worker may add one section, headed as the worker's reading, that
explains the changes in plain words. That section only explains. The facts and the decision stay
with the machine and the reviewer.

**Each checkpoint has its own questions.** These are the first drafts, and they grow with use:

| Checkpoint | Questions for the reviewer |
|---|---|
| P1 | Does each seed's lane match the answers that seed it? Is every changed lane artifact traced to a changed answer? |
| P2 | Is each capability the map implies one the platform should offer? Should anything the build left out be offered after all? |
| D1 | Which answers changed since the last accepted ledger? Does each one say what the designer meant? Is every question answered (`ledger.py next`)? |
| D2 | Does the model view show the right entities and relations? Does each intent appear in the policy and the behavior? Do the run cases exercise each intent, including its refusals? |
| D3 | Did each seal build on the baseline the sheet names? Does each proposal list only the artifacts the sheet expected? |
| D4 | Does every component have a passing check record? Does each binding name the module the check record names? |
| D5 | Did every run case pass? Do the three measures of completeness reach their full count? |
| D6 | Does the package hold every seal, the dossier, the run cases, the records and the reading views? |

---

## 5. The command log

**Every command goes through a logging wrapper.** `build.py --log <file>` logs each command the
build runs, and `orch` logs its own commands, such as each `git` call and each person's accept or
reject. Each writes one JSON line per command:

| Field | Holds |
|---|---|
| `at` | The UTC time with milliseconds |
| `source` | Who wrote the line: `orch`, `build`, or a worker's hook |
| `seq` | The command's number within its source's part |
| `worker` | The worker's name, such as `human`, `claude` or `codex` |
| `checkpoint` | The checkpoint the command belongs to |
| `stage` | The build stage, for a line from the build |
| `name` | The build's name for the command, such as `seeds` or `the policy seal` |
| `argv` | The command and its arguments |
| `cwd` | The folder it ran in |
| `exit` | The exit code |
| `ms` | How long it ran |
| `wrote`, `sealed`, `record` | What the command reports it wrote, sealed and recorded, for a line from the build |

**One worker drives each run.** Runs for different systems can go on side by side, each with its
own worker and folder.

**Each source writes its own part, and orchestration merges them.** A source appends to
`log.<source>.jsonl`, so no two writers share a file. At the end of every `orch` command,
orchestration merges every part into the run's one `log.jsonl`, in time order, and deletes the
parts. A person reads one file. `orch log <run>` prints it, one command per line.

**Claude Code logs its own tool calls through a hook.** The workspace's `.claude/settings.json`
runs `orchestration/hooks/claude_log.py log` after each Bash, Edit and Write call, whether the call
succeeds or fails. The hook appends one line to the open run's part, `log.claude.jsonl`: the tool,
the command or the file, and the session. `transformation_log/ACTIVE` names the open run. `orch`
writes it when a run starts, and clears it when the last checkpoint is accepted, a person rejects
one, or the build refuses. With no open run, the hook logs nothing.

**One Claude-driven run is open at a time in a workspace.** The marker names one run, so a second
Claude worker in the same workspace logs into the same run. Another worker needs its own adapter.
Until a worker has one, the log shows only the commands `orch` and the build ran.

**`orch analyze` reads every run's logs** and groups the commands by program and subcommand, such
as `git commit`, `cargo build` or `build.py domain`. The groups show which commands a worker
actually needs, which it could avoid, and which a script should replace.

---

## 6. Authorization

**People decide what a worker may run.** Today Claude Code's permission rules carry this, such as a
deny rule for `Bash(git commit:*)`. The person keeps every commit, push, merge and tag.

**Only a person accepts or rejects a checkpoint.** The workspace's `.claude/settings.json` holds
two deny rules, `Bash(*orch.py accept*)` and `Bash(*orch.py reject*)`. A rule matches a command's
spelling, so `claude_log.py guard` backs it up. Before each Bash call, the guard denies any command
that gives `orch.py` the subcommand `accept` or `reject`. Each skill says the same. The person runs
these two commands in their own terminal.

**A later safety module generates these rules.** People will write an allowlist of command kinds,
taken from `orch analyze`. A machine will turn it into each worker's settings and hooks. Nobody
edits the generated settings. This follows the same rule as the rest of RI-2: people author the
policy, and a machine enforces it.

---

## 7. Skills and the worker

**A skill holds instructions only.** Each skill tells the worker which `orch` command to run, to
report the review sheet, and to stop. A person at a shell can follow the same text.

| Skill | The worker |
|---|---|
| `orch-start` | Starts a run for a platform or a domain, and runs it to the first checkpoint |
| `orch-continue` | Checks that the last checkpoint is accepted, and runs to the next one |
| `orch-status` | Reports where a run stands and what it waits for |

**On a refusal, the worker stops and reports.** The sheet names the stage and the cause that
`build.py` gives: the designer's ledger, a generator, the baseline, or construction or a check.
The worker leaves the fix to the designer, who changes the ledger.

**During a run, the worker writes only through the tools that orchestration runs.** Authored
files stay as the designer left them.

---

## 8. Layout

**Orchestration lives in `pgc-ri2-transformation/orchestration/`.** It uses only the Python
standard library and the shell, like the rest of the tools.

```text
orchestration/
  orch.py               the command: start, continue, status, accept, reject, log, analyze
  sheets/               one sheet template per checkpoint: what it did, and the questions
  skills/
    orch-start/SKILL.md
    orch-continue/SKILL.md
    orch-status/SKILL.md
  hooks/
    claude_log.py       Claude Code's hook: guard denies accept and reject, log logs each tool call
  claude_settings.json  the reference copy of the workspace's .claude/settings.json
```

Claude Code finds the skills through links in the workspace's `.claude/skills/`, and runs the hook
from the workspace's `.claude/settings.json`. The workspace root is not versioned, so the repository
keeps the reference copy. A person sets up a new workspace, or brings it up to date, by copying it:
`cp pgc-ri2-transformation/orchestration/claude_settings.json .claude/settings.json`.

**Each run keeps its records in the workspace's `transformation_log/<run>/`.** The machine writes
them, and nobody commits them. `transformation_log/` sits at the workspace root, outside every
repository, so no repository tracks it. The clean-up in runbook §10 runs `git clean -X` inside each
repository and leaves the root alone. Old runs stay until a person deletes them.

**A run's name says which change request produced it:** `<system>.CR_<n>.<UTC time>`, such as
`collatz_conjecture.CR_0.20261127T153000Z`.

```text
transformation_log/ACTIVE   the open run's name, while one is open
transformation_log/<run>/
  run.json                the system, its folders, the ledger's digest, the worker, the checkpoints
  log.jsonl               every command of the run, in time order
  log.<source>.jsonl      a part not yet merged, such as log.claude.jsonl
  <checkpoint>.json       what the checkpoint covers: the stages, the files and their digests, the seals
  <checkpoint>.build.txt  the build's full output
  <checkpoint>.md         the review sheet
  <checkpoint>.accept.json or <checkpoint>.reject.json
```

**`build.py` gains `--through <stage>` and `--log <file>`.** For a domain, the platform still builds
in full, and `--through` counts the domain's stages. `build.py` still decides nothing of its own.

**A run starts from the ledger it read.** `run.json` keeps the ledger's digest. A ledger that
changes during the run stops it, and the person starts a new run.

---

## 9. Decisions

| # | Decision | Reason |
|---|---|---|
| O1 | Orchestration wraps `build.py` and does not reimplement it | One pipeline. The build already names each refusal's stage and cause |
| O2 | Checkpoints group stages | A reviewer judges where a decision becomes output, and a pure seal adds nothing to judge |
| O3 | Acceptance names digests | A review counts only for the bytes the reviewer saw |
| O4 | The machine writes the sheet's facts | The sheet is the same for the same bytes, whatever the worker |
| O5 | One worker drives each run | One log holds the whole run in order, and no two workers race on one system |
| O6 | Skills hold instructions, and scripts hold steps | Any worker, or a person, follows the same path |
| O7 | Orchestration covers `CR_0` first | The full ledger exercises every stage. Change requests and the release chain follow once `CR_0` runs end to end |
| O8 | Tests rebuild a domain from ground zero and compare bytes | The build already promises byte-for-byte regeneration, so any difference is a fault of orchestration or the build |
| O9 | Each checkpoint runs the build from stage 1 | The build keeps no state between stages, so rerunning is simpler than resuming, and it proves each accepted stage again |
| O10 | Runs live in the workspace's `transformation_log/`, and a person deletes them | A run is a record of what happened. The clean-up removes what a machine can make again, and a run cannot be made again |
| O11 | Log parts merge into one file | A person inspects one file in time order, and no two writers share a file |

---

## 10. Testing

**A test rebuilds one domain from ground zero through orchestration.** It deletes what the machine
wrote for that domain and its platform, runs every checkpoint, and compares the result with what
the repositories hold. The test plays the reviewer and accepts each checkpoint. Collatz is the first
domain, because it is the smallest.

**Every test seals into a scratch folder.** The test passes `--into <scratch>` to `orch`, so the
workspace's `snapshots/`, `evidence/` and `transformation_log/` stay as they were. Generated registry files
land in the domain's folder, where git tracks them. `git -C pgc-ri2-domains checkout -- .` restores
them after a test that fails.

| Test | It does | It passes when |
|---|---|---|
| T1 same bytes | Deletes the domain's registry, proposals, run cases and derivation record, and the platform's seeds and proposals. Runs P1 to D5 | `git status` in `pgc-ri2-platforms` and `pgc-ri2-domains` lists nothing, and every identity in the scratch `names.json` matches a direct `build.py` run |
| T2 same sheets | Runs T1 twice, into two scratch folders | Every review sheet matches byte for byte. Only the run's identifier and times differ, and they sit outside the facts |
| T3 changed after review | Accepts D2, changes one generated file, then continues | `orch continue` refuses and names the changed file |
| T4 rejected | Rejects D2, then continues | `orch continue` refuses and names the rejection. A new run starts from stage 1 |
| T5 refusal | Copies the domain to scratch, removes one confirmed answer, and runs | The run stops at D1. The sheet names the cause as the designer's ledger, and the question |
| T6 planted defect | Runs with a planted defect from `verification/defects/` | The run stops at the checkpoint the defect targets. The sheet names the defect's expected cause |
| T7 complete log | Reads the log of T1 | Every tool `build.py` ran appears once, in stage order, with `seq` unbroken and every exit code recorded |

**`tools/tests/orchestration_cases.py` runs T1, T7, T3 and T4**, like the other `*_cases.py` files.
T2, T5 and T6 come next. The person runs it after any change to `orch.py`, a sheet template or
`build.py`:

```sh
W=~/protocol-governed-computing-ri2
python3 -I $W/pgc-ri2-transformation/tools/tests/orchestration_cases.py $W/pgc-ri2-domains/collatz_conjecture \
  $W/pgc-ri2-platforms/platforms/local_unsigned $W /tmp/orchestration_cases
```

---

## 11. Questions still open

1. Should a sheet compare with the last accepted run of the same system, rather than the last
   commit?
2. Which domain follows Collatz in the tests?
3. Should the hook tell apart two Claude sessions in one workspace, by the session it logs?
