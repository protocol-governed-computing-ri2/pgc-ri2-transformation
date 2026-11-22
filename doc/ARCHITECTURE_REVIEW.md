# RI-2 Architecture Review

This review reads the architecture (`RI-2_ARCHITECTURE_DISCUSSION.md`) against what RI-2 now runs.
The platform `local-unsigned` and the domain `collatz_conjecture` run end to end: from a browser,
through the sealed execution plan, to the result log, the debug log and an execution record. The
review lists what to strengthen next, in four groups:

1. gaps in what runs;
2. gaps in the design;
3. text in the architecture that no longer matches the build;
4. the order in which to take them up.

Each item names where it lives, what goes wrong, and the change it proposes.

---

## 1. Gaps in what runs

### R1. A failed run leaves no record

`runtime::serve` writes an execution record only when `run` returns a result. The runtime returns an
error, and writes no record, in five cases:

- a component runs out of fuel;
- a component traps;
- a component gives an outcome its step does not route;
- a step names no module;
- a rule faults.

The determination contract says a refusal gets as full a record as an admission (Part III, rule 2,
EV-3). A side effect may also have written its intent before the run stopped, and nothing then ties
that intent to a run.

**Proposal.** The runtime turns each of these into a refusal with a full record. The record names
the step that stopped, and its reason as a closure failure (EN-9). Running out of fuel becomes the
routable outcome `BUDGET_EXHAUSTED` of parking lot item P13. The runtime refuses the run, and
routes the outcome only when the workflow declares a route for it.

### R2. The execution record departs from the contract table

Part III §10 sets `governing_ref` to the accepted snapshot and `subject_ref` to the interaction. The
runtime writes:

| Field | Contract | Runtime writes |
|---|---|---|
| `governing_ref` | The accepted snapshot | The workflow name |
| `subject_ref` | The interaction | The request digest |
| `input_ref` | What was proposed | The snapshot identity |
| `consequence` | `ADMITTED`, `REFUSED(obligation)` or `REFUSED(closure_failure)` | The result class, such as `accepted` |
| `closure` | The governing elements and authority | Empty |
| `captured_inputs` | Every captured input used | Empty, though the caller's name is one |

**Proposal.** The runtime writes the fields as the contract defines them. It puts the result class
and the outcome in `resulting_state`, and the caller's name in its own captured-input record.
`closure` waits for open decision 3 (§2, D2 below).

### R3. The runtime reads the plan with defaults

The runtime reads each plan field with a default: a missing address becomes 0, a missing rule text
becomes `false`, and a missing requirement falls back to the condition's name. A malformed plan then
runs a wrong path, or refuses for a wrong reason. The working rules forbid fallbacks.

**Proposal.** `Snapshot::open` checks the plan once against `PPPJ_EXECUTION_PLAN_V0`, and refuses a
plan with a missing field, an unknown address or a step that no route reaches. That check is the
structural check of EX-5 and EX-14, which requirement table §3 places in slice 3. After it passes,
the runtime reads fields without defaults.

### R4. The runtime finds the debug log by scanning

`debug_line` searches every artifact for the kind `debug_log`. That is discovery by scanning.

**Proposal.** The execution plan names the debug log's artifact address and the number of lines it
keeps. The runtime reads them from the plan.

### R5. The runtime keeps request fields the intent never declared

The runtime fills each declared input that is missing, and keeps every other field the request
carries. Those fields enter the request digest and the record.

**Proposal.** The runtime refuses a request that carries an undeclared field, under the ingress's
normalization. The web edge already sends only declared fields, so the change affects only the
`run` command line.

### R6. The web edge accepts a post from any page

`serve` binds `127.0.0.1` only. A page on another site can still make the person's browser post a
form to `127.0.0.1:7879/run`, and that post writes the result log.

**Proposal.** The web edge refuses a post whose `Host` is not `127.0.0.1:<port>` or whose `Origin`
names another site. The change is a few lines in `crates/http`.

### R7. The caller names themself

The web form asks for the caller's name, and the authorization rule trusts it. That suits a local,
unsigned platform, and the profile should say so.

**Proposal.** The `local-unsigned` profile states that the boundary takes the caller's name as given.
The `signed-federated` platform replaces it with a signed identity, which the ingress checks before
the authorization rule runs.

### R8. The path leaves out the platform effect module

A side-effect step records its component's module, but not the digest of the platform effect module
that wrote the intent and the receipt. A checker can't then replay the step from the record alone.

**Proposal.** The path records the effect module's digest beside the component's module.

---

## 2. Gaps in the design

### D1. The egress can't say what to show

`DBTE_COMPUTE_SEQUENCE_V0` maps each output word the ledger uses, such as `reaches_1` or
`append_fails`, to a sentence for a person. The runtime ends on a workflow outcome, such as
`shows_the_sequence`, and never sees those words. So the web edge shows outputs and a chart from its
own code, and the egress declares nothing it reads.

**Proposal.** The egress maps each workflow outcome to what the boundary shows: a sentence and the
outputs it displays, by name. The generator writes the map from the ledger's answers. The execution
plan carries it, and the web edge renders only what the plan names. Run cases then judge what a
person sees.

### D2. Closure at execution (open decision 3)

The execution plan now realizes the second option of Part III §12: the snapshot seals what each
operation runs. The decision is still listed as open.

**Proposal.** Close decision 3 in favor of the sealed plan. The execution record's `closure` names
the snapshot identity, the plan's leaf digest and the workflow, so a checker reads the closure without
working it out.

### D3. The host function to platform capability rule is a naming guess

`plan.rs` links `pgc.<name>` to `platform::PBCS_<NAME>_V0` by turning the name to capitals. A
platform capability with another name, or a second version, breaks the link without a rule to say
so.

**Proposal.** Each `PBCS` declares the host function it serves, in a field such as `serves:
pgc.mutate_external`. Construction links by that field and refuses two capabilities that serve one
function.

### D4. Nothing records which evaluator judged a rule

Construction and the runtime share `pgc-ri2-conditions`, but neither records its version. Two
builds of the evaluator may judge one condition differently, and the record can't show which one
ran.

**Proposal.** Each record names the evaluator by the digest of its source or crate version, as an
observational field at first. The conformance suite then compares records across evaluator
versions.

### D5. The generator needs a check record before the reseal

The generator writes a `DBRB` only from a passing check record. The check needs a sealed snapshot
that holds the component's declaration. So a domain seals its behavior without bindings, checks the
components, and seals again with them. That is two governed changes for one act of the designer.

**Proposal.** Keep the two changes, and name them. The domain's build order declares a behavior
change and then a binding change, each with its own proposal. The runbook already runs them in that
order; the domain design should state it as the rule.

### D6. Intent ids rest on line numbers

An intent's id is its line number in `intents_and_receipts`. That works while one process appends
and nobody trims the log. A second writer, or a trimmed log, reuses ids.

**Proposal.** The platform behavior lane states both rules: one writer per state folder, and a log
that is never trimmed. The runtime takes a lock on the state folder when it starts and refuses to
start while another holds it.

### D7. The derivation measure misses a tampered run record

The derivation cases cover a tampered check record, but no case changes a `run_cases` record.

**Proposal.** Add a derivation case that edits one result in the `run_cases` record and expects the
measure to refuse.

### D8. Rows still waiting

`CONSTITUTION_ROWS.md` counts 149 pending rows, 14 rows that only name a condition, and 25 rows marked
`test to write`. EN-3 and EN-4 still wait for the coverage checks.

**Proposal.** Turn the 25 test rows into cases in the next slice, since each one already names its
condition. Take EN-3 and EN-4 with parking lot item P2, which ships the breaking fixture for every
rule.

### D9. The derivation record keeps the template's path

`derivation.py` writes the ledger template's path into the record exactly as the caller typed it.
The committed record holds a relative path, and runbook §7 sets `T` to an absolute one. So following
the runbook rewrites the record, though the template's digest is unchanged.

**Proposal.** The record names each input by file name and digest, never by folder. The tool then
writes the same bytes however it is called. Slice 3.1 made this change: `derivation.py` takes the
run cases by `--cases` and records only file names (D26).

### D10. The actor has two spellings

`DBAC_COLLATZ_USER_V0` declares the actor `collatz_user`. The ingress's authorization rule compares
the caller's name with `collatz user`. Both come from the ledger, and they differ.

**Proposal.** The generator writes one spelling. The authorization rule names the declared actor,
so the two can't drift apart.

### D11. The web form doesn't say who may act

The form asks for a name and gives no hint of the name the rule accepts. A person learns it only
from a refusal.

**Proposal.** The web edge lists the actors the snapshot declares, and the caller picks one. The
`signed-federated` platform replaces the choice with a signed identity (R7).

---

## 3. Text that no longer matched the build

The architecture now carries each change below.

| Where | Text before | Change |
|---|---|---|
| The Spine, *The snapshot* | "Each leaf is one authored artifact, one implementation component or one projection" | Leaves hold artifacts and projections. Modules live in `modules/`, named by digest, and a binding names each one (D25) |
| The Spine, *Implementation and naming* | "Construction binds each component by the digest of its bytes and tests it against its declaration" | The component checks test each component in `pgc-ri2-execution`, and the generator writes its `DBRB` from a passing record. Construction never runs a component and never reads a record (D20) |
| D19 | "…and a `conformance` record type" | Slice 3 added the `component_check` and `run_cases` record types. D20 keeps conformance for a declared set of domains |
| D24 | "Sealed in genesis `1d4cf3df…`" | The current genesis is `f31bd77c…`, sealed with D21 |
| §3 requirements | "A structural check verifies the execution tables … Slice 3" | Mark it open until R3 lands, or move it to the next slice |
| §7 Slice 2 | "component checks, execution and the HTTP adapter belong to the following slice" | Slice 3 delivered all three. Add a short §7a for slice 3 |
| §8 Later slices | Lists a domain or a capability per slice | Name the next slice and its items (§4 below) |
| Part III §10 | `record_type` lists five types | Add `component_check` and `run_cases` |
| Part III §12 | Two options, decision open | Record the choice (D2 above) |
| Part IV §13 | "the ten kinds" | Matches the build. Keep |
| Part VIII, item 2 | The predicate language is open | Closed by D12: a subset of CEL |
| Part VIII, item 5 | The object store is open | Closed: an index resolves governed content, and `modules/` stores modules by digest (D25) |
| Part VIII, item 7 | Domain side effects are open | Closed: `DBCS` is a domain kind (§13, D23) |
| Part IX | P11, P12 and P13 marked open | P11 is kept and built (D23). P12 is adapted: a side effect imports only the functions its contract names (D22). P13 stays open and becomes R1 |

---

## 4. Order of work

The items fall into three groups. Each group fits one slice step.

1. **Make every run leave a full record.** R1, R2, R3, R8 and D2. These touch the runtime and the
   plan check, and one record format change. They close EV-3 and EX-5/EX-14 for execution.
2. **Make the boundary declarative and safe.** D1, R5, R6, R7, D10 and D11. These change the egress kind, the
   generator, the plan and the web edge, and let run cases judge what a person sees.
3. **Remove the naming guess, the scan and the path.** D3, R4, D4 and D9. These change one platform
   kind, the plan builder and the derivation tool.

D5 to D8 belong with the second domain, because a second
domain is the first real test of the build order, the state rules and the pending rows.

---

## 5. What slice 3.2 did

Slice 3.2 took the three groups of §4 in one pass (D27). The genesis resealed once, and the domain
chain regenerated on it.

| Item | Outcome |
|---|---|
| R1 | Done. Every run writes a full record. Fuel run out gives `budget_exhausted`, which a step may route. Otherwise, as with a trap, an unrouted outcome, a missing module or a rule fault, the run stops with a closure failure and records the step and the reason |
| R2 | Done, with a correction. The record shape `PPCN_EVIDENCE_V0` requires `governing_ref` to be an artifact identity, so execution follows construction: `governing_ref` is the claimed profile, `subject_ref` the interaction's digest, and `input_ref` `<request digest>@<snapshot>`. `closure` lists each artifact the run read, with its authority. `captured_inputs` stays empty: Collatz reads no clock and no outside value, and the caller is part of the interaction. Part III §10 now says this |
| R3 | Done. The runtime checks the plan when it opens a snapshot, and six unit tests plant broken plans |
| R4 | Done. The plan names the debug log and the lines it keeps |
| R5 | Done. The runtime refuses an undeclared field under `<ingress>#normalization` |
| R6 | Done. The web edge refuses a request whose `Host` or `Origin` names another site |
| R7 | Already met. `PBBD_LOCAL_UNSIGNED_V0` declares `actor_identity: declared_by_caller` |
| R8 | Done. A side-effect step records its `effect_module` |
| D1 | Open, and the owner's call. See R10 |
| D2 | Done. Closed in Part III §12 and Part VIII, and the record's `closure` is filled |
| D3 | Done. `PBCS` declares `serves`, and construction links each import by it |
| D4 | Done. Construction and execution records list the evaluator's digest in `environment_readings` |
| D5 | Done after slice 3.2. `generate_behavior.py --before-checks` writes the behavior without runtime bindings, for the change the component checks run against. `regression.sh --clean` regenerates the whole chain from the dossiers with it |
| D10 | No defect. `DBAC` declares both its token `collatz_user` and the name callers give, `declared_as: "collatz user"`, which the rule checks |
| D11 | Done. The plan lists each operation's actors, and the form offers their names |

The pass also found three new gaps.

### R9. Check records miss the record shape

The extended path shape fits every execution record, and `tools/checker/record_shapes.py` now checks them.
`component_check` and `run_cases` records still miss the shape in three ways:

- their consequence is `passed` or `failed`, where the shape allows `admitted`,
  `refused_by_rule` and `refused_closure_failure`;
- their rule names hold a space, such as `case 1`, where the shape asks for a word;
- `captured_inputs` holds a mapping per case, where the shape asks for identities.

**Proposal.** Map the consequence onto the shape's three values, and name each case `case_<n>`. Per-case check detail needs a home in the shape. One choice keeps each detail in its own captured-input record, named by digest, as `3e` §5.3 describes. Then `captured_inputs` lists digests, and the shape says so. `tools/generator/derivation.py` and the generator read these records, so they change with them.

### R10. The egress needs the ledger to link what a person sees to an outcome

D1 meets the ledger. `P-3`'s `sees` keys name situations, such as `append fails` or `bad entry`.
Only four of them match a capability outcome by name. Each refusal already carries its own text,
from its rule or the authorization. `append fails` matches the side effect's failure outcome only
by meaning.

**Proposal.** The ledger template asks `sees` by the outcomes the ledger already declares: each
capability outcome, each side effect's failure outcome, and each refusal. The egress then maps each
path outcome to a sentence, and the boundary shows the sentence of the last outcome on the path that
has one. This changes the ledger's answers, so the owner confirms it first.

### R11. Two rows still say execution does not exist

`PPCN_EXECUTION_V0` rows EX-5 and EX-14 are `pending`, with the reason "Execution does not exist
yet". The runtime now stops a run on an undeclared or unrouted outcome, and refuses where the
declarations are silent. EN-9 marks its proof `test to write`.

**Proposal.** Turn EX-5 and EX-14 into `by_construction` rows whose proof is the runtime's plan
check and its unit tests, and name the closure-failure probes as EN-9's proof. A row change reseals
the genesis, so batch it with R9 and R10 (D19).

