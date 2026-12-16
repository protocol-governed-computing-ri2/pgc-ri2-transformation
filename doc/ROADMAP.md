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
| P28 | **A domain lane map.** The rules that turn a domain's ledger answers into its artifacts move out of `ledger_to_behavior.py` into a governed catalog, as `PLATFORM_LANE_MAP.md` already does for platforms. The generators then apply the map and hold no content | The link from a domain's answers to its artifacts becomes data that a checker proves against the kind contracts, as D58 proves the platform map |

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

Slice 2 lands in three steps. Each step builds on the one before and ends with the regression
passing. Step 2a shapes the contracts every later step needs. Steps 2b and 2c add the machinery.
All three steps are done (`../reference/DESIGN.md`, D68 to D87).

##### 2a — the event's shape

| Work | Detail |
|---|---|
| Envelope | The platform declares it once. Trail entries and run records carry it (`../reference/04_design_domain_artifact_EV.md`, section 4) |
| EV_ fields | `meaning` and `subject`. `carries` is typed: a carried record names its record type (S8) |
| TI_ paths | `paths`, with today's ingress moved under it as `command`. Every run behaves as before (`../reference/05_design_domain_artifact_TI_TE.md`) |
| Outbox | The trail entry commits with the run's records (E1) |

**Done when:**
- every domain carries the new fields and seals;
- every run case passes unchanged;
- each run record and trail entry carries the envelope.

##### 2b — the listener

| Work | Detail |
|---|---|
| Event path | `event`, `authorized_by` and an explicit input map. Construction refuses a gap |
| Standing policy | The rule in the receiving domain's constitution that authorizes the action |
| Listener | One cursor per listening atom and partition, with one partition, run by the platform scheduler (paper 04, section 7) |
| Delivery records | One per attempt. A run commits its records, trail entry, delivery record and cursor together |
| Parking | A bounded retry, then the operator. A parked event holds only the later events about its own record |
| Proving case | One atom's event starts another atom in the same domain |

**Done when** the proving case:
- runs end to end;
- survives a replay and a duplicate delivery;
- names each authority in its run records.

##### 2c — waiting

| Work | Detail |
|---|---|
| Correlation | The key: an event fills the workflow's `key` from a record it carries (law C1, D82) |
| Join | `when: {carried, in}` on an event path. The waiting record's lifecycle is the join, and a delivery it does not take settles as `not_taken` (law W1, D83) |
| Deadline path | The platform scheduler raises a time event, and alone reads the clock (laws D1 and T3, D84, D85) |
| Proving case | `web_shop`: shipping joins on the pick, and an unpaid order cancels itself after an hour (D87) |

**Done when** the proving case:
- takes the next step only once the join's record stands in the right state;
- cancels each unpaid order once, across a repeat of its time event;
- leaves a run record, or a delivery record, for every step of the wait.

A join over two steps in either order waits in section 5.4.

#### Profiling — fuel budgets

Profiling depends on no slice, so it can land at any point before slice 4. Slice 4's leases and
scheduler estimates read its budgets.

| Work | Detail |
|---|---|
| Fuel budget | Each domain binding declares the most fuel one run of its component may use. The runtime reads it in place of today's global `--fuel` (`../reference/03_spec_subdomain_and_state_atom.md`, section 7.7) |
| Budget from the ledger | The developer proposes a budget from measured runs, and the component check proves every run case fits it |
| Profile | The inspector reports, per workflow and step, the fuel used against the budget: median, 95th percentile and maximum, from the run records |
| Platform rate | The platform measures its fuel per millisecond and records it in the evidence |

**Done when:**
- every domain's bindings declare a budget, and every run case fits it;
- a planted component that overruns its budget ends `budget_exhausted`;
- the inspector's profile gives the same numbers on two machines.

#### Host-credited fuel — done

A run earns its fuel from the data it is handed, and D71's margin is gone (`../reference/DESIGN.md`,
D88 and D89).

| Work | Detail |
|---|---|
| Three measured costs | Each binding declares `base`, `per_record` and `per_byte` in place of one budget. The component check runs each input set again with its records repeated, its inputs lengthened and its store replies lengthened. The build takes each rate from the steepest rise, and the base from the dearest run |
| The host credits fuel | The runtime starts a run with `base` plus `per_byte` for each request byte. Each store reply adds `per_record` for each record and `per_byte` for each byte. A loop that calls no host function stops at what it started with |
| No margin | A run that exhausts its credit is a defect, not a tuning question |
| Profile | The inspector reports each binding's costs and the peak: the most any run used of the fuel it earned |

Bounded pages wait in section 5.4.

#### Slice 3 — federation — done

`regression_suite` composes RI-2's six domains as one federation, linked where a link makes sense
(`../reference/DESIGN.md`, D90 to D98).

| Work | Detail |
|---|---|
| Federation lane | `FP`, with a profile and a manifest, in `pgc-ri2-federations`. A manifest seals as a fourth part, outside every platform |
| Members | A manifest points to each member's sealed binding in the store, and copies nothing (F1, F2) |
| Subscriptions | A publisher marks an event `published`. A subscriber declares a member event path in its own ledger. The manifest lists each pair, and construction checks it in both bindings (F3, F4) |
| Relay | The platform's `relay` copies each subscribed event into the subscriber's trail. The subscriber's own constitution authorizes the run |
| Projection | web_shop records each user the wallet accepts as a customer, from the wallet's event |
| Join and leave | Each manifest version lists its members. Earlier versions stay accepted |
| Scenario | The cast tells one story across the members, replayed into `data/federations/regression_suite/` |
| Stable rows | Each question numbers its own constitution rows, so a change never moves a row sealed behavior names |

Namespaces, service contracts, a projection's freshness bound, consent and placement binding wait
in section 5.4. The NHC-OS newborn trace waits for them.

#### Slice 3g — the federation, tightened — done

Three rules the standard's proposed Changes 14, 17 and 18 name now hold (`../reference/DESIGN.md`,
D99 to D103).

| Work | Detail |
|---|---|
| Versions | The federation's change `n` seals manifest version `n`, on version `n-1`. Construction refuses any other baseline (F5) |
| Acceptance | B-8 names the federations that may compose a domain. Construction refuses a manifest a member has not accepted (F6) |
| Authorities | B-2 `authority` generates the domain's own `DPAU`. `web_wallet` and `web_shop` are authorities, so `regression_suite` answers to three authorities and is a federation |
| Erasure | A change names the fields it erases (P1). No event may carry one (V4), so no trail and no other member holds an erasable value. `web_wallet` forgets a user's names and email address |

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
| Revision check | The store refuses a commit when a revision its run read has moved on, and the platform runs the atom again, within a bound (paper 03, section 7.3) |
| Routing by key | Each run goes to a partition by the State Atom it changes, or by a unique value it creates. One writer per key, parallel across keys (paper 03, section 7.4) |
| Leases | A run across partitions waits behind a lease sized from its fuel budget. A hint only (paper 03, section 7.5) |
| Idempotent creates | A create returns the State Atom its request key already made (paper 03, section 7.6) |
| Conflict check | Construction reports pairs of atoms that write the same record type, so the designer sees the hot spots |
| Workers | A pool of workers runs atoms from sealed snapshots, placed by the placement binding |
| Listener at scale | More than one partition, placed across workers. No domain artifact changes (paper 04, section 7.6) |
| Joins and deadlines at scale | The state a join or a deadline reads at delivery joins the run's revision set, so the revision check covers it. An event a join waits on names the joined record as its `subject`, so its deliveries share a partition and meet in order. If profiling shows designers miss it, a law makes it a rule |
| Accelerated capabilities | A platform capability backed by a GPU. It declares its determinism as bit-exact or within a stated tolerance |
| Measures | Throughput, commit latency and queue depth for each subdomain, in the evidence |
| Proving case | The NHC-OS newborn trace under load, with the same records and evidence as one worker gives |

**Done when** the proving case:
- runs many concurrent requests with no lost or doubled commit, including requests on one record;
- gives the same records and run records as a serial run of the same requests;
- shows that adding workers raises throughput until one subdomain's store is the limit.

**Execution units and languages.** Today each capability is one component: one core WebAssembly
module (D22). The runtime runs it in `wasmi`, with fuel, and the component reaches the world only
through `pgc.*`. Slice 4 may add a larger unit, the *atom package*, and more languages on the same
rules. RI-2 keeps the word "component" for its own unit, so an atom package built with the
WebAssembly Component Model is called an atom package, never a component.

| Idea | What it gives | What it needs |
|---|---|---|
| One atom package per atom | The atom becomes one deployable unit, which the placement binding places | The WebAssembly Component Model and a runtime that runs it, such as `wasmtime`. Each component keeps its own digest inside the package |
| A subdomain as a deployment unit | A subdomain's atoms and store move together, so a subdomain can be sharded | The host keeps enforcing M2, M3 and M5. A package never enforces a subdomain's boundary on its own |
| Other languages | A developer writes a capability in Python, Java, Go or C, as well as Rust | A deterministic WASI subset: no clock and no randomness, or both supplied through `pgc.*`. WasmGC for Java and Kotlin. Larger components and slower starts for interpreted languages |

**Rules for every unit, in every language:**
- The component stays the unit that is checked: its digest, its input sets and its planted
  defects. An atom package is built from checked components.
- A component imports only what the host provides. The host refuses any other import.
- A run is deterministic and fuel-bounded. The same request on the same snapshot gives the same bytes.
- The store path follows the unit chosen. With one atom package per atom, a package sits at
  `packages/<namespace>/<SUBDOMAIN>/<ATOM>.<m>.wasm`, so its folders name the subdomain and the atom
  it serves. Components stay at `components/<namespace>/<NAME>/<m>.wasm` (D61).

### 5.4 What waits

| Idea | Waits for |
|---|---|
| Large-object payloads, retention classes, resolvers | A domain that needs them |
| A deferred outcome in TE_ | Asynchronous runs across domains |
| Synchronous cross-domain queries | An NHC-OS case that needs one |
| Atom reuse by reference | Federation. Until then, reuse copies the atom into a subdomain |
| The Platform Atom | Dropped. Bindings and federation cover it |
| A move from one of several states, so a join waits for two steps in either order | A domain that needs it, such as `web_shop` picking before payment |
| Fuel as a time slice: the runtime pauses a run when its slice ends and resumes it later, as an operating system scheduler does | Profile data from host-credited fuel showing that parallel load needs fairness the credit cannot give |
| A budget method the platform declares in `PBBG`, such as `margin`, `credited` or `time_slice`, so the inspector's profile compares methods over the same domain | Profile data showing that the method in use misjudges real runs |
| Bounded pages: each query reads at most one page of a size the platform declares, and answers whether more exist | A domain that needs a ceiling on one request's total work |
| Namespaces `<owner>.<domain>`, with an owner registry | Two members that share a domain name |
| Service contracts and assignment records: an interface many domains implement, and the record that picks one | A second notifier, or an NHC-OS case with competing providers |
| A projection's freshness bound, and a rule that reads the projection | A rule that must refuse on a stale or missing projection, such as ordering only as a known customer |
| Consent: a consent domain, consent projections, the stale-consent policy | A published event that would carry a name or an address, such as an introduction to a new contact |
| Placement binding: where an atom's runs execute | Slice 4's runtime scaling |
| A subscriber that acts on a member's forgetting, such as `web_shop` retiring a customer when the wallet forgets the user. `finds` reads a record only by its store id, and the event carries the publisher's id | A find by a record's identity fields |
| Members on different platforms, and a relay between them | Paper 01, open question 6 |

### 5.5 Rules that hold throughout

1. Each member has one parent.
2. A run writes only its subdomain's record types.
3. One atom owns each transition.
4. Every read is declared.
5. One event per successful run.
6. Nothing grants authority by arriving.
7. A domain is admitted whole.
