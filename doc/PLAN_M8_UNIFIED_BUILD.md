# Plan: one command builds a system

Today a person runs about 17 commands to build `webmail`, and about 12 to build Collatz. The order
lives only in the regression script and the runbook. M8 puts that order into one tool. The tool
runs the same generators, the same construction and the same checks, and it decides nothing of
its own.

## 1. The command

```sh
python3 -I tools/build/build.py platform <platform folder>
python3 -I tools/build/build.py domain <domain folder> --on <genesis identity>
```

**`build platform`** runs five stages:

1. the seeds;
2. the lanes;
3. the platform's capability modules, built and put in `modules/` under their digests;
4. the genesis proposal;
5. the genesis seal.

The modules come before the genesis, because each `PBCS` names the digest of its module. The build
prints the genesis identity.

**`build domain`** runs seven stages:

| Stage | Does | Runs |
|---|---|---|
| 1. Declare | The ledger checks clean under the kind contracts' laws | `ledger.py check --laws` |
| 2. Derive | The generators write the model, the policy, the behavior without bindings, the store modules and the run cases | `generate_models`, `generate_policy`, `generate_behavior --before-checks`, `generate_modules`, `generate_cases` |
| 3. Admit and seal policy | The policy proposal is drafted and sealed on the genesis | `draft_proposal`, `construct --seal` |
| 4. Admit and seal behavior | The behavior proposal is drafted and sealed on the policy | `draft_proposal`, `construct --seal` |
| 5. Realize | Each component is built, put in `modules/` under its digest, and checked against the sealed behavior | `cargo build`, `check-component` |
| 6. Bind and seal | The bindings are generated from the passing check records, then drafted and sealed | `generate_behavior --checks`, `draft_proposal`, `construct --seal` |
| 7. Run | The run cases run against the executable snapshot. The derivation record is written | `run-cases`, `derivation.py` |

It prints each stage, and finally the executable snapshot's identity and the run record's identity.

## 2. Decisions

1. **The tool holds no content and no rules.** It calls the existing tools in a fixed order. Each
   tool still decides what it decides today.
2. **Nothing enters construction by discovery (GC-4).** Each generator prints one `wrote <path>` line
   for each file it writes. The build passes exactly those paths to `draft_proposal`. The
   regression's `ls registry/...` goes away. The genesis keeps its whole-registry proposal, and the
   build reads the platform modules to build from that proposal's `PBCS` entries.
3. **A component is found by name.** Each M-1 capability names its folder:
   `implementation/<capability as a word>/`. The sealed behavior says whether the component is a
   transform, checked against the run cases, or a side effect, checked against its `INPUT_SETS.json`
   and the platform module it imports.
4. **A refusal names its cause and stops the build.** Each stage refuses under one of four causes:
   - the designer's ledger, naming the question;
   - a generator, naming the tool;
   - the baseline, naming the identity;
   - construction or a check, naming the row.

   A generator that crashes is a generator defect. M8 replaces each raw crash with a refusal.
5. **Policy, behavior and bindings stay three seals.** The component checks run against the sealed
   behavior, so the bindings must seal after it. Whether policy and behavior could seal together
   stays open. Sealing them separately costs nothing.
6. **The regression calls the build.** Each system's build replaces its block of commands in
   `regression.sh`. The checks the build does not run stay in the regression: the defect suites, the
   planted modules, the probes, the web page and the byte comparisons.

## 3. Order of work

| Step | Delivers | Proves |
|---|---|---|
| 1 | A `wrote` line for each file from every generator, and the build's platform path | The genesis seals to the same identity |
| 2 | The domain path through stage 4 | Both domains seal policy and behavior to the instance 2 identities |
| 3 | Stages 5 to 7 | Both domains reach their instance 2 bindings, and every run case passes |
| 4 | The regression calls the build, and the runbook shows one command per system | `regression.sh --clean` passes twice, with every identity unchanged |
| 5 | Refusal causes and structured generator refusals | One planted mistake per cause stops the build at the right stage, naming its cause |

## 4. What it leaves out

- **Standard revision `v2`.** The owner cuts it once `webmail` is finished (`PROPOSED_STANDARD_REVISION.md`).
- **The release package (P3).** It builds on M8.
- **Platform refusals moved to the platform ledger.** That is the next platform task.
