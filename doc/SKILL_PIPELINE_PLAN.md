# The controlled skill pipeline

A domain builds today in one command. `tools/build/build.py` runs eight stages in a fixed order, and
a person sees only the end. This plan turns the same stages into a pipeline that stops after each
stage. A person reads what the stage did, approves it, and only then does the next stage run. The
tools still decide everything. The pipeline adds pauses, a record of each approval, and a view of
the machine at work.

The first run is webmail CR_0, from its complete and confirmed ledger, with one worker.

## 1. What it is for

- **Control without losing reproducibility.** A person approves each stage. The final bytes equal
  the one-shot build's, so the pauses add judgment and take nothing away.
- **Each approval is evidence.** An approval names the stage, the digest of what the stage produced,
  and who approved it. The build's own process becomes governed.
- **A failure points to one place.** A refusal stops one stage, and names the ledger questions behind
  it.
- **The machine is visible.** Each pause shows the commands the stage ran, the files it wrote, and
  each tool's own report. A person learns how answers become a running system, one step at a time.

## 2. Where it starts, and what it can show

**The pipeline starts from a complete ledger and a sealed genesis.** For webmail CR_0, that means:
- `dossier/CR_0_FULL_DOMAIN_LEDGER_WEBMAIL.md`, which answers every question;
- `dossier/DOMAIN_DECISIONS_WEBMAIL.md`, which confirms every answer;
- the platform's genesis, sealed from `local_unsigned`.

**It can show that the machine side is worker-neutral.** From stage 1 on, tools decide every byte. A
worker only runs them in order and shows their output. Three guards hold a worker to that:
- A stage refuses to start unless the stage before it is approved.
- The approval names the digest of that stage's output, and the next stage refuses when the files
  differ from it. So an edit between stages is caught.
- Construction refuses anything a worker invents.

**It cannot show that design is worker-neutral.** Turning the designer's words into ledger answers
is judgment. The decision log guards that step, with the designer's confirmation of each answer.
The pipeline starts after it.

## 3. The stages

Each stage is one skill. The worker runs the stage's commands, shows the output, and stops. The
person approves, or sends the work back.

**The pipeline takes one domain folder, and the platform folder it builds on.** Every other file
follows from the domain's name, as in `build.py`: its ledger, decision log, registry, implementation,
run cases and input sets. So the same eight skills serve every domain. What a stage runs depends on
the ledger's answers:
- a domain that keeps state (C-1) also generates its semantic model and intents in stage 2;
- a domain that reaches an outside system (C-6) generates its side-effect modules;
- stage 5 checks a transform against the run cases, and a side effect against its input sets;
- a planted defect brings its planted module.

Each pause names what to check in general terms, and the stage's own report fills in the domain.

Paths are short: `T` is `pgc-ri2-transformation/tools`, `X` is `pgc-ri2-execution/target/release`,
`construct` and `inspect` are the Rust binaries, and `$G` is the genesis.

### Stage 0 · the genesis

Runs once per platform. The domain builds on it.

| Runs | Does |
|---|---|
| `T/ledger/platform_seeds.py` | the platform's seeds, from its ledger |
| `T/generator/platform_lanes.py` | the platform's own lane artifacts, from the seeds and the lane map |
| `T/generator/draft_proposal.py … --shared ../../registry` | the genesis construction proposal |
| `T/ledger/implied_set.py` | leaves out each door and read no answer implies, then checks the rest |
| `cargo build --target wasm32-unknown-unknown` per `PBCS` | the platform's modules, into `modules/<digest>.wasm` |
| `construct <genesis proposal> --seal` | the genesis snapshot, and its construction record |

**The person checks:** the genesis identity, and the doors it holds (for webmail, the observing and
mutating doors).

### Stage 1 · declare

| Runs | Does |
|---|---|
| `T/ledger/ledger.py check <template> <ledger> <decisions> --laws <kind contracts> DOMAIN_LEDGER_LAWS.md` | checks every answer, its confirmation, and the ledger laws |

**The person checks:** zero findings, and that the answers say what the designer meant.

### Stage 2 · derive

For webmail, the ledger declares no state (C-1 is empty), so the model and intent generators do not
run.

| Runs | Does |
|---|---|
| `T/generator/generate_policy.py … inspect $G` | the domain profile and constitution |
| `T/generator/generate_modules.py … inspect $G` | one Rust crate per operation; each reaches the mail server only through its door |
| `T/generator/generate_behavior.py … inspect $G --before-checks` | the actor, intents, ingress, egress, workflows, contracts and side effects |
| `T/generator/generate_cases.py` | the 19 run cases |
| `T/checker/reading_views.py` | a view of each generated artifact, for the pause |

**The person checks:** the views of what changed. For example: does `DBCS_SEND_MESSAGE` ask `send`
through `mutate_external`, and refuse with the outcomes C-6 names?

**The pause also names the work a developer owes.** It lists each capability M-1 binds whose crate
the generators did not write. For each one it shows:
- the contract the code must meet: its inputs, its outcomes and the doors it imports;
- the files still missing: the crate, its `INPUT_SETS.json` for a side effect, or a planted module's
  file.

The list comes before any seal, so the developer can start while the seals run. For webmail the list
is empty, because the generators write all four modules. For Collatz it names the sequence transform
until its crate exists.

### Stage 3 · seal the policy

| Runs | Does |
|---|---|
| `T/generator/draft_proposal.py registry WEBMAIL_POLICY … --baseline $G <files>` | the policy proposal |
| `construct WEBMAIL_POLICY.yaml --seal` | admits or refuses it; seals the policy snapshot and writes its record |

**The person checks:** the construction report. A refusal names the row it broke, and the ledger
questions behind it.

### Stage 4 · seal the behavior

The same two tools, with the behavior files, on the policy seal.

**The person checks:** the report, and the behavior seal's identity.

### Stage 5 · realize

For each of webmail's four side effects:

| Runs | Does |
|---|---|
| `cargo build --target wasm32-unknown-unknown` in `implementation/<operation>/` | the module, into `modules/<digest>.wasm` |
| `X/check-component <behavior seal> <workflow> <component> <module> <run cases> --platform <door> <door module> --inputs INPUT_SETS.json` | runs the module against each input set through its door, and writes a check record |

**The person checks:** each check record. Every input set passed, and each outcome is one C-6 names.

**Stage 5 refuses with every missing piece in one report.** It names each missing crate, input set
and planted module together, as the platform lane generator names all its refusals at once. A person
then sees the whole of the remaining work, not the first gap.

**A crate that exists is held to its contract.** `check-component` refuses a module whose outcomes or
inputs differ from its declaration, and names the component and the misfit. Code an LLM writes meets
the same check as code a person writes.

### Stage 6 · bind

| Runs | Does |
|---|---|
| `T/generator/generate_behavior.py … --checks <records>` | one runtime binding per module, naming the check record that earned it |
| `draft_proposal.py` and `construct --seal` | the binding seal: the executable snapshot |

**The person checks:** that each binding names a passing check, and the executable snapshot's
identity.

### Stage 7 · run

| Runs | Does |
|---|---|
| `X/run-cases <binding seal> RUN_CASES_WEBMAIL.json` | runs all 19 cases end to end against the stand-in mail server, and writes the run record |
| `T/generator/derivation.py` | proves the registry matches regeneration, and reports the three measures |

**The person checks:** 19 of 19, and complete on declaration, derivation and verification.

### Stage 8 · release

| Runs | Does |
|---|---|
| `T/release/package.py` | the release package, with the runtime's attestation |
| `inspect --release <package>` | verifies the package |
| `inspect --release <package> --trace <identity>` | follows an artifact back to its ledger questions |

**The person checks:** the release identity, and a trace or two.

## 4. The mechanism

**`build.py` gains `--stage <n>`, so the skills run the same code as the one-shot build.** Nothing is
written twice. Each stage writes a stage record, and a person writes an approval. Both go into a
gitignored `pipeline/` folder in the domain's folder.

- **The stage record:** the stage, each command it ran, each file it wrote with its digest, and what
  the next stage needs, such as the seal identities and the record digests.
- **The approval:** the stage, the digest of the stage record, who approved it, and their words.

**A stage refuses to start when:**
- the stage before it has no approval;
- the approval names a stage record other than the one on disk;
- a file the stage record lists has changed since.

**A missing implementation is the developer's work, never a ledger fault.** The refusal says that a
developer must write the named component, and names no ledger question. The designer's work and
the developer's work stay apart. An LLM that writes a crate is one way a developer's work gets done,
and its code meets the same check in stage 5.

**A pause shows the tools' own output, never the worker's summary.** It shows each command line, each
file written, and each report exactly as the tool printed it. Then it shows the reading views of
what changed.

## 5. The test, with one worker

**A stage-by-stage run gives the same release identity as the one-shot build.** The test runs
webmail CR_0 both ways, from the same ledger, into two scratch folders. The two releases have the
same name, which proves the pipeline adds no choice of its own.

Three more checks hold the guards to account:
- The pipeline refuses stage 4 when stage 3 has no approval.
- It refuses stage 4 when a file stage 3 wrote was edited after its approval.
- It refuses an approval that names a stage record other than the one on disk.
- With a component's crate removed, stage 2's pause names it as the developer's work, and stage 5
  refuses with every missing piece in one report.

**Later, three workers.** Run the same pipeline with three workers: Claude, a person who follows only
the runbook, and another model. If all three give the same release identity, the machine side is
worker-neutral, with evidence. A difference shows where a worker can still choose.

**The strongest of the three is a person with no LLM at all.** An LLM may help build the ledger, but
it is never trusted there: the designer's confirmation of each answer is what counts. From stage 0 on,
every step is a deterministic tool, and a skill only names those tools in order. So a person can run
the pipeline from the runbook's plain commands, with no LLM. When that run gives the same release
identity as an LLM-driven run, the machine side is shown to need no LLM.

The claim holds within three limits:
- **A refusal can send the work back to design.** A person can read a refusal and the questions it
  names. Changing an answer is design work again, with a new confirmation in the decision log.
- **A component people write needs a developer first.** Webmail's modules are all generated, so it
  needs no programmer. A domain with a hand-written transform, such as Collatz's, needs that code
  before stage 5.
- **A pause needs judgment.** Running a stage is mechanical. Deciding that its views say what was
  meant is a person's call, which the pipeline records and cannot make.

## 6. Choices for the owner

1. **Stage size.** Eight pauses, or fewer. Policy and behavior could seal together, and derive could
   pause once per generator.
2. **Who may approve.** Anyone, or only the role that owns the stage: the designer for stages 1 and
   2, the platform architect for 0, the owner for 8.
3. **Whether approvals enter the release package.** They would make the build's own governance part
   of what a release proves.
4. **Skills or plain scripts.** A skill lets a worker run and explain each stage. A plain script
   lets a person run the pipeline with no worker at all. Both call `build.py --stage`.
5. **What a pause shows.** The views and reports above, or more, such as a diff against the last
   release.

## 7. The order of the work

1. `build.py --stage <n>`, the stage records and the approvals, with their refusals. Stage 2's list
   of the work a developer owes, and stage 5's single report of every missing piece.
2. The one-worker test: stage by stage equals one shot, and the three refusals.
3. The skills, one per stage, and `pgc-pipeline` to say where a domain stands.
4. A runbook section, and the pipeline's checks in the regression.
5. The three-worker run.
