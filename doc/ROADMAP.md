# RI-2 roadmap

This document holds the work RI-2 has not done yet, and the ideas it may take up. It is the one
place for open work. `DESIGN.md` records every decision already made, `SOTU.md` the current state,
and `.github/INSTANCES.md` what each instance holds.

## 1. Agreed direction

1. **The release is the one thing people version and move.** It carries a sealed snapshot and its
   requirements under one digest, and each release names the one before it.
2. **A design defect dies at the ledger.** Each defect class a law covers is refused before
   construction, and an escape becomes a new law.
3. **People own wrong design.** The owner and the run cases catch a consistent design that solves
   the wrong problem.
4. **Construction keeps its independent refusal authority.** Neither checker takes a generator's
   word for its output.

## 2. Open work

1. **What `signed_federated` claims and the machines do not do yet.** Its snapshots are signed and
   verified (D39). Three claims still wait:
   - **Several nodes.** The runtime runs every role in one process. B-12 claims that relocation
     changes no determination, so this is a valid test deployment, and a real federation is open.
   - **Signed releases.** A release package does not carry the signatures, and the verifier does not
     check them.
   - **An earlier refusal.** Construction refuses a domain that needs a capability the target
     platform lacks at the behavior seal. A promotion check could refuse it from the capability map,
     before anything is generated.
   - **Verified callers.** It declares clients and checkers with `verified_credential`, and the
     inspector verifies no credential yet, so only the operator reads it.
2. **More platforms.** Each new platform answers the same template. The lane map generates its
   lanes and read operations, and only its capability side effects are authored.
3. **The independent conformance checker,** `pgc-ri2-conformance`. People build it from the written
   formats only, and run it over a declared set of domains (D10). Its language and its slice are
   open.
4. **EN-3 and EN-4 are sampled, not proved.** A lookalike changes what a condition reads and stays
   within its requirement, and construction must admit it. Lookalikes cover 31 of 34 conditions.
   For the other three, the clean genesis is the only configuration the requirement permits:
   - `vocabulary_not_named_by_profile` allows one vocabulary;
   - `profile_authority_governs_its_own_subjects` allows one profile authority;
   - `projection_contract_misnamed_or_shared` allows one contract per projection, from a closed list.

   A proof needs the conformance checker to compare each condition with its requirement.
5. **A platform's own release.** The platform's chain is its genesis alone. Its package and its own
   change requests wait for the platform to leave development.
6. **A second runtime.** Each package attests the one runtime it was built with. Another conforming
   runtime adds its own attestation once it exists.
7. **The controlled pipeline.** `build.py` runs its stages in one go. A pipeline would stop after
   each stage, show what the stage ran and wrote, and wait for a person to approve it. Each approval
   would name the stage, the digest of its output and the approver, and the next stage would refuse
   output that changed since. The final bytes must equal the one-shot build's. The pipeline shows
   that the machine side is worker-neutral. It cannot show that design is. Open choices: how many
   pauses, who may approve each, whether approvals enter the release package, and skills or plain
   scripts.
8. **Hand-written test data.** A developer writes each side effect's `INPUT_SETS.json`, and the
   owner confirms the restated cases. A structured `given` in O-5 could let a generator write both.
9. **Constitution rows still to finish.** 14 `pending` rows need only a condition. 24
   `by_construction` rows need their test, mostly four small ones: construct twice and compare,
   move a file, shuffle the candidates, and run without the evidence folder. 10 rows give a reason
   that starts with "Check", a fact still to confirm, and 80 titles are shared by more than one
   row.
10. **`web_wallet`'s rehost, its `CR_1`.** Done in slice 1. `web_wallet` took over the checks
   `crypto_wallet` held, and `crypto_wallet` retired.
11. **Generating the 14 lane map kind contracts** (D58, option B). The contracts stay written by
   people, and `check_lane_map.py` holds them to the map. Generating them would move about 20
   contract-only facts into the lane map. Revisit it when the template gains many kinds or a third
   platform profile arrives.
12. **The next domain template revision.** The opening lines of `DOMAIN_LEDGER_TEMPLATE.md` and
   `DOMAIN_LEDGER_LAWS.md` still cite `doc/` paths. Every domain's derivation record pins the
   template's digest, so fix them together with the next change to the template.
13. **`--show` prints any leaf.** It needs standing and leaves a record, but it is no declared read
   operation, so row IN-13 stays `pending`.

## 3. Open decisions

The owner decides each when the work reaches it.

1. **Standard revision `v2`.** `PROPOSED_STANDARD_REVISION.md` gathers every change RI-2 asks of
   the standard. The owner cuts `v2`, fully aligned with RI-2, and RI-2 cites it from the same step
   on. `web_mail` is finished, and the owner holds the cut: more work comes first, beyond this
   roadmap.
2. **Where the standard is silent.** Four laws have no requirement behind them: S1, S3, S4 with K2,
   and G3. They live in kind contracts today. Changes 7 to 9 of `PROPOSED_STANDARD_REVISION.md` give
   them requirement text in `v2`.
3. **Whether the ledger enters the snapshot.** Today the ledger stays in `pgc-ri2-domains`, the
   snapshot holds only what construction judges, and the derivation record links the two by digest.
   As a leaf, the ledger would travel with what it produced.
4. **How an event starts a follow-on workflow.** The proposed default: the
   listening workflow pulls from the activity trail, with a cursor for each listener, and a platform
   scheduler that also serves timers. Decide when the first listener arrives.
5. **Where the domain profile goes in the standard:** a revision of part `6c`, in the v2 draft, with
   a scope sheet for domains beside the platform's.
6. **Keyed request entries**, for a domain that names personal data. It waits
   on EV-18, reworded in the v2 draft.
7. **A simpler flow from CR to snapshot,** so drafting depends less on the worker. The proposed
   direction shrinks the judgment step rather than the pipeline: each `accepted default` in a
   package marks a question the CR template should ask the business. Parked by the owner.

## 4. Ideas

Each idea waits until the work reaches it. RI-2 then keeps, adapts, defers or drops it.

| # | Idea | What it gives RI-2 |
|---|---|---|
| P1 | **Keep closure apart from proposal for every deciding value.** Each input to a deciding step declares its position in `determine(S, π, C)`: closure, proposal or state. Construction refuses a closure value taken from the payload, and an undeclared outcome-changing constant in code (AI-2, SM-3, SM-8) | A requester never helps write the rule that judges it |
| P4 | **Impact queries.** Declared reads such as "who uses this contract?" and "what writes this store?" | Reviewers see the reach of a change before they make it |
| P5 | **Refactoring as transformation.** Rename, promote and split rewrite every reference and declare the supersession | Nobody renames by hand |
| P7 | **Prose and formatting change no identity**, tested on the canonical form | A test the canonical form must pass |
| P8 | **Checks over the whole composition:** effect chains, write authority, identity continuity against the previous snapshot, effect placement | Construction checks properties of the whole build |
| P9 | **Acceptance as a determination.** Acceptance writes a determination record, admitted or refused | Every activity that decides leaves a record |
| P10 | **Three acceptance checks kept apart:** snapshot integrity, runtime identity, execution trust | Nobody mistakes an intact snapshot for a trusted run |
| P14 | **Proof by scenario.** Each refusal a business declares has a scenario that triggers it (TR-23) | Every declared refusal is shown to happen |
| P15 | **Declared gate acceptors.** Each gate names who may accept at it: a human role, an independent worker or a quorum | No single human bottleneck, and no unnamed acceptor |
| P16 | **Demonstrations as artifacts.** The harness works out which demonstrations apply from the snapshot | Conformance becomes a product, not a set of scripts |
| P17 | **Declared transformation phases** in a sealed transformation constitution | The pipeline governs its own repository (AI-17) |
| P18 | **Read and write sets for each operation**, conflict units, chained state roots | Safe parallel execution in an order a checker can verify |
| P19 | **A hash-chained evidence log**, and an attestation that names who made it | Evidence a third party can check |
| P20 | **Profile completeness**, with environment and domain profiles | Every profile states what its claims depend on |
| P21 | **Secret inputs and an MCP binding** at the interaction boundary | The boundary marks sensitive data, and gains a second protocol |
| P22 | **Extensions:** erasure under an append-only record, an emergency path that can only narrow, separation of duties for governance change | Capabilities the standard does not require yet |
| P24 | **A chain of releases, like a chain of blocks.** One tracked snapshot's releases form a linked chain. The genesis release, at height 0, names no predecessor. Each later release records the full digest of the one before it, so release 2 holds release 1's digest, and the height counts the links from the genesis. A stable release number would then be the height | A release number nobody assigns, and a history nobody can rewrite without breaking every later link |
| P26 | **A rule per read operation.** Each read operation carries an `authorization` rule over the platform actor, in the condition language, as a domain ingress does. The inspector evaluates it per read. The rule may only narrow what the profile's `read_surface.readers` allows, since `6a` §7 keeps read policy with the profile | One authorization model for reads and operations, rule by rule |
| P27 | **Functional atoms.** A workflow, with its intent, event, contracts, binding and transports, as a globally addressable unit sealed and changed alone, and composed into domains. Its open point is who owns state: each atom alone, or the domain | A workflow reused across domains, and a change that reseals only what it touches |

RI-2 has already settled eight ideas:

- P2, every rule shown refusing (`tools/tests/refusal_coverage.py`);
- P3, the act view, as the operations view (D44);
- P6, the human and machine split (D13);
- P11, intent, receipt and reconcile (D23);
- P12, port classes (D22);
- P13, a deterministic budget (D27);
- P23, a shared catalog with coherence rules (D28);
- P25, declared platform actors (D46).

## 5. Domain atoms: the slices

This section turns the architecture (`../reference/01_architecture_pgc_federated_systems.md`) and the state specification (`../reference/03_spec_subdomain_and_state_atom.md`) into
slices RI-2 can build.

### 5.1 Decision

- **GO.** RI-2 implements atoms, subdomains and federation in three slices, then scales the runtime
  in a fourth.
- RI-2 already has the atom's shape:
  - each workflow names its members (D60);
  - no contract serves two workflows;
  - one operation takes each transition.
- Changes land in RI-2's platform policy, tools and runtime.
- The standard changes after slice 2, through RI-2's proposed revision.

### 5.2 The model in one table

| Level | Unit of | Owns | Paper |
|---|---|---|---|
| Atom | Behavior | One workflow and its members | 02, 04, 05 |
| Subdomain | State | Its record types | 03 |
| Domain | Governance | Its subdomains, ledger, policy, snapshot | 01 |
| Federation | Composition | A manifest over domain snapshots | 01 |

### 5.3 Slices

#### Slice 1 — atoms and subdomains inside a domain

| Work | Detail |
|---|---|
| Subdomain kind | `DPSD`, and a `subdomain` field on object types, link types and workflows |
| Subdomain laws | M1 to M6 (`../reference/03_spec_subdomain_and_state_atom.md`) |
| Declared reads | `reads` in the intent; runtime read grant |
| Reference fields | A field may reference a State Atom of a named record type |
| One event per atom | Law E1 enforces D-77 at the ledger and at construction (D64). Every domain announces one event per workflow |
| Owned members | A rule refuses a contract that two workflows step through |
| Atom view | The inspector shows atoms by subdomain, with cross-subdomain reads |
| Proving case | `web_wallet`, built as identity and wallet subdomains |

**Done when:**
- the regression passes;
- each new law has a planted defect that is refused;
- `web_wallet` runs every case as two subdomains.

#### Slice 2 — event activation inside a domain

| Work | Detail |
|---|---|
| TI_ paths | `paths` with `command` and `event` (`../reference/05_design_domain_artifact_TI_TE.md`) |
| Standing policy | An event path names the domain rule that authorizes the action |
| Listener | A cursor per listening atom over the activity trail, run by the platform scheduler |
| Envelope | The platform declares it. Trail entries and run records carry it (`../reference/04_design_domain_artifact_EV.md`) |
| Delivery records | One per attempt. Processing is idempotent by event identity |
| EV_ fields | `meaning` and `version`, and `carries` typed: a carried record names its record type (S8) |
| Proving case | One atom's event starts another atom in the same domain |

**Done when** the proving case:
- runs end to end;
- survives a replay and a duplicate delivery;
- names each authority in its run records.

#### Slice 3 — federation

| Work | Detail |
|---|---|
| Namespaces | `<owner>.<domain>`, with an owner registry |
| Manifest | A sealed composition over domain snapshots |
| Service contracts | An interface many domains implement |
| Projections | Record types fed by another domain's events, with a freshness bound |
| Consent | A consent domain, consent projections, the stale-consent policy |
| Placement binding | Where an atom's runs execute |
| Store layout | One folder per domain. Federations outside platforms |
| Proving case | The NHC-OS newborn enrollment trace (`../reference/01_architecture_pgc_federated_systems.md`, section 10) |

#### Slice 4 — runtime scaling

Slices 1 to 3 put the boundaries a scaled runtime needs into the contracts and laws. Slice 4 makes
the runtime use them. The architecture does not change.

**What the earlier slices give it:**

| Enabler | From | Why it scales |
|---|---|---|
| A run commits inside one subdomain (M2) | Slice 1 | No distributed transactions. Each subdomain can sit on its own store |
| Declared `reads` and `affects` | Slice 1 | The platform knows each run's read and write sets before it runs |
| No link crosses subdomains (M3) | Slice 1 | A write never fans out across subdomains |
| Events are the only path across boundaries | Slice 2 | Work across a boundary is asynchronous and replayable |
| Identity independent of storage | Slice 1 | A record can move between stores, regions or providers |
| Placement binding | Slice 3 | Each atom's runs have a declared place |
| Deterministic, fuel-bounded runs on sealed snapshots | Today | Any worker runs any atom. Snapshots cache anywhere |

**The runtime today:** one process per run, and one record file per domain, rewritten whole on each
commit. It has no concurrency control.

| Work | Detail |
|---|---|
| Subdomain stores | One store per subdomain, behind the platform's store class. A commit writes only what changed |
| Concurrent runs | Runs whose declared read and write sets do not overlap run in parallel. Overlapping runs queue |
| Conflict check | Construction reports pairs of atoms that write the same record type, so the designer sees the hot spots |
| Workers | A pool of workers runs atoms from sealed snapshots, placed by the placement binding |
| Listener at scale | Event cursors per listening atom, partitioned by subdomain |
| Measures | Throughput, commit latency and queue depth for each subdomain, in the evidence |
| Proving case | The NHC-OS newborn trace under load, with the same records and evidence as one worker gives |

**Done when** the proving case:
- runs many concurrent requests with no lost or doubled commit;
- gives the same records and run records as a serial run of the same requests;
- shows that adding workers raises throughput until one subdomain's store is the limit.

**Execution units and languages.** Today each capability is one core WebAssembly module (D22). The
runtime runs it in `wasmi`, with fuel, and the module reaches the world only through `pgc.*`. Slice 4
may add larger units and more languages on the same rules.

| Idea | What it gives | What it needs |
|---|---|---|
| One component per atom | The atom becomes one deployable unit, which the placement binding places | The WebAssembly Component Model and a runtime that runs it, such as `wasmtime`. Each capability module keeps its own digest inside the component |
| A subdomain as a deployment unit | A subdomain's atoms and store move together, so a subdomain can be sharded | The host keeps enforcing M2, M3 and M5. A component never enforces a subdomain's boundary on its own |
| Other languages | A developer writes a capability in Python, Java, Go or C, as well as Rust | A deterministic WASI subset: no clock and no randomness, or both supplied through `pgc.*`. WasmGC for Java and Kotlin. Larger modules and slower starts for interpreted languages |

**Rules for every unit, in every language:**
- The capability module stays the unit that is checked: its digest, its input sets and its planted
  defects. A larger unit is built from checked modules.
- A module imports only what the host provides. The host refuses any other import.
- A run is deterministic and fuel-bounded. The same request on the same snapshot gives the same bytes.
- The store path follows the unit chosen. With one component per atom, a component sits at
  `components/<namespace>/<SUBDOMAIN>/<ATOM>.<m>.wasm`, so its folders name the subdomain and the
  atom it serves. Until then the path stays `components/<namespace>/<NAME>/<m>.wasm` (D61).

**A naming choice before step 10 of slice 1.** That step renames the WebAssembly unit from module to
component. The Component Model already uses "component" for a unit built from modules. If RI-2
adopts the Component Model, one word would name two things. Either RI-2 calls its unit a
*capability module*, and keeps "component" for the Component Model, or it keeps "component" and
names the larger unit differently.

### 5.4 What waits

| Idea | Waits for |
|---|---|
| Large-object payloads, retention classes, resolvers | A domain that needs them |
| A deferred outcome in TE_ | Asynchronous runs across domains |
| Synchronous cross-domain queries | An NHC-OS case that needs one |
| Atom reuse by reference | Federation. Until then, reuse copies the atom into a subdomain |
| The Platform Atom | Dropped. Bindings and federation cover it |

### 5.5 Rules that hold throughout

1. Each member has one parent.
2. A run writes only its subdomain's record types.
3. One atom owns each transition.
4. Every read is declared.
5. One event per successful run.
6. Nothing grants authority by arriving.
7. A domain is admitted whole.
