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
10. **`web_wallet`'s rehost, its `CR_1`.** It is deferred, and `web_wallet` builds outside the
   regression until then (PGSpec-RI1 D-46). When it resumes, `CR_1` takes over the checks only
   `crypto_wallet` holds today: the `signed_federated` promotion and its signature checks, the
   release edge cases (removal, rebase, a second head, a signed tag), and its ledger and runtime
   defect suites. `crypto_wallet` then retires.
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
