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
9. **Build the rest of D41, and D42, in two steps.** The binding kinds are built: `PERB` and
   `DERB` sit in each system's binding part, and law K7 checks each binding's place. Each step
   below ends with every domain regenerated, both geneses resealed, every run case passing and the
   derivation records full.
   - **Step 2: the member snapshot.** `SPECIFICATION.md` fixes a root that lists two members, each
     with three parts. The format crate, acceptance, the inspector, the runtime, the release
     package and its verifier read that tree. Construction seals the parts in order and writes one
     snapshot. The `_POLICY` and `_BEHAVIOR` snapshots go away.
   - **Step 3: names.** The root declares its name, construction keeps the names index, and the
     layout follows the names. Each baseline, component and check record carries a name and a
     digest. `draft_proposal.py`, `package.py`, `tag.py` and the signature path take names. The
     runbook and every `CLAUDE.md` command follow.

   Each domain keeps three proposals, one per part, so a refused policy still stops the build
   before anyone drafts behavior (D38).

## 3. Open decisions

The owner decides each when the work reaches it.

1. **Standard revision `v2`.** `PROPOSED_STANDARD_REVISION.md` gathers every change RI-2 asks of
   the standard, and grows until `webmail` is finished. The owner then cuts `v2`, fully aligned
   with RI-2, and RI-2 cites it from the same step on.
2. **Where the standard is silent.** Four laws have no requirement behind them: S1, S3, S4 with K2,
   and G3. They live in kind contracts today. Each is a change still to draft for `v2`.
3. **Whether the ledger enters the snapshot.** Today the ledger stays in `pgc-ri2-domains`, the
   snapshot holds only what construction judges, and the derivation record links the two by digest.
   As a leaf, the ledger would travel with what it produced.

## 4. Ideas

Each idea waits until the work reaches it. RI-2 then keeps, adapts, defers or drops it.

| # | Idea | What it gives RI-2 |
|---|---|---|
| P1 | **Keep closure apart from proposal for every deciding value.** Each input to a deciding step declares its position in `determine(S, π, C)`: closure, proposal or state. Construction refuses a closure value taken from the payload, and an undeclared outcome-changing constant in code (AI-2, SM-3, SM-8) | A requester never helps write the rule that judges it |
| P3 | **Act view.** Inspection returns a whole act on one page: the workflow, its intent, contracts, events and transport contracts | A readable view of a whole act |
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

RI-2 has already settled six ideas:

- P2, every rule shown refusing (`tools/tests/refusal_coverage.py`);
- P6, the human and machine split (D13);
- P11, intent, receipt and reconcile (D23);
- P12, port classes (D22);
- P13, a deterministic budget (D27);
- P23, a shared catalog with coherence rules (D28).
