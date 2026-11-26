# RI-2 roadmap

This document holds the work RI-2 has agreed to do and has not done yet. It is the one place for
open work. `.github/INSTANCES.md` records what each instance holds, and `SOTU.md` records the
current state.

## 1. Where RI-2 stands

**Instance 2 runs two domains on one generated platform.**

- **The platform.** The lanes of `local_unsigned` come from its seeds, through
  `catalogs/PLATFORM_LANE_MAP.md`. Every platform shares one registry of contracts and
  constitutions.
- **The domains.** `collatz_conjecture`, `address_book` and `webmail` are each generated from one
  ledger. `address_book` keeps records, and its store modules are generated too. It is a frozen test
  domain, run by the regression beside Collatz. `webmail` reads and sends mail from one Gmail
  account, through the platform's two doors to a mail server, and its modules are generated too.
  `book_library`, a library catalog of works, books and copies, is the breadth test
  (`BREADTH_TEST_PLAN.md`). It passes: ten operations, every module generated, and its events
  named in each run's record. `crypto_wallet` registers participants, whom an operator accepts or
  rejects, and gives each accepted participant one wallet. It has two releases: change request 0,
  the participants, and change request 1, the wallets, built on the first. Its address comes from a
  transform a developer wrote, which the ledger declares.
- **At run time.** The runtime grants each run exactly the changes its operation declares. It checks
  every commit, and refuses a store changed outside it.
- **The laws.** Thirteen coherence laws stop a defective design at the ledger or at construction
  (`../ARCHITECTURE.md` §5).

## 2. Agreed direction

These decisions are made, and the work below carries them out.

1. **The release is the one thing people version and move.** It carries a sealed snapshot and its
   requirements under one digest, and each release names the one before it (§4).
2. **Artifacts carry no version.** An artifact keeps its name when its content changes. The
   previous release holds the earlier content. This lands with standard revision `v2`
   (`PROPOSED_STANDARD_REVISION.md`).
3. **A design defect dies at the ledger.** Each defect class a law covers is refused before
   construction, and an escape becomes a new law (§6).
4. **People own wrong design.** A machine cannot tell that a consistent design solves the wrong
   problem. The owner and the run cases catch that.
5. **Construction keeps its independent refusal authority.** Neither checker takes a generator's
   word for its output.
6. **New artifacts start with no prose.** The reason for a rule stays in a data field, such as
   `means`, `reason` or `because`. A tool writes each reading view from the machine block.

## 3. What the one-command build leaves open

`tools/build/build.py` builds a platform, or a domain on its platform, from its dossier to an
executable snapshot (`../ARCHITECTURE.md` §4). When construction refuses a generated candidate,
the build names the ledger questions behind it, from the candidate's provenance. A generator that
stops on a defect of its own refuses in one sentence that names the tool and clears the ledger. A
planted case builds a domain on a genesis its snapshot store does not hold, and the build names the
baseline as the cause. One thing remains:

- **Whether policy and behavior can seal together** stays open. The bindings must seal after the
  behavior, because the component checks run against it.

## 4. The release package

**A release package holds a sealed snapshot and the requirements behind it, under one digest.** A
person needs only the inspector and a conforming runtime to verify, read and run it.

```text
release package                  release identity, covers everything below
├── predecessor                  the previous release's identity
├── snapshot                     snapshot identity, covers what executes
│   ├── policy and behavior
│   ├── platform profile
│   ├── bindings
│   └── WebAssembly modules
├── requirements                 ledgers, decision logs and change requests
├── reading views                prose written from the machine blocks
├── evidence                     construction, component check and run case records
└── runtime attestations         each tested runtime and its results
```

**The snapshot holds what executes, and the package holds what explains it.** The standard keeps a
dossier out of the governed system (TR-1, `4d` §2). A ledger inside the snapshot would also tie
identity to wording, so a typo fix would re-identify a system whose behavior never changed.

**The requirements stay beside the snapshot, never inside it.** The runtime reads no requirement.
The release identity already binds the snapshot to `requirements/`, and the trace already leads
from each artifact to its ledger question. A wording-free requirement seed inside the snapshot
would add nothing a run needs. A fix to an answer's wording still changes the provenance digest,
and so the snapshot's identity, which costs one reseal. RI-2 accepts that cost, and revisits it
only if change requests show wording churn.

**The snapshot declares what it needs from a runtime.** The runtime declares what it supports, and
refuses a snapshot it cannot honor before anything runs. The package lists each runtime it was
tested on, with its digest and its run case results. A runtime digest never enters the snapshot,
because one snapshot runs on many conforming runtimes (RT-12, SN-11).

**Each change request produces one release, and each release names its predecessor.** One release
may pass through three seals: policy, behavior and bindings. Each release publishes its identity
outside the package, in a signed tag, so rewriting the chain is evident.

| Rule | Requirement |
|---|---|
| RP1 | The snapshot holds every module as a component leaf |
| RP2 | The runtime loads modules only from the accepted snapshot |
| RP3 | The snapshot declares what it requires of a runtime, and the runtime refuses a mismatch before running |
| RP4 | Snapshot identity covers only governed content |
| RP5 | The package root lists each member by digest. Verification refuses a missing, altered or unlisted member |
| RP6 | The release identity covers each record's determinative part, so a rebuild reproduces it |
| RP7 | Each release names one predecessor, and each system has one head |
| RP8 | Each change request produces exactly one release |
| RP9 | The chain leaves out operational records, provider copies and credentials |
| RP10 | A governed deletion may remove a member's content and keeps its digest (SU-8, SU-12) |
| RP11 | Each release publishes its identity outside the package |
| RP12 | A public copy may withhold decision logs, which hold people's names and words, and keeps their digests |
| RP13 | Construction re-admits every artifact for each release, and each release reruns every run case |
| RP14 | The package lists each changed artifact, and the verifier works out that list from the two release roots |

| Stage | Delivers | Accepted when |
|---|---|---|
| P1 | Modules as component leaves (done) | The run cases pass with `modules/` deleted |
| P2 | The declared runtime requirement (done) | A runtime that lacks a required import refuses before running |
| P3 | The release package and its verifier (done) | The package verifies and runs from an empty folder, and verification refuses any altered member |
| P4 | The inspector reads the package (done) | The inspector traces an artifact back to its ledger question |
| P5 | The release chain, with the first change request after P3 (done) | Altering a past release breaks verification, and construction refuses a second head |
| P6 | Runtime attestations (done) | The package lists each tested runtime with its results |

**A change request builds on its predecessor release** (P5). crypto_wallet's change request 1
seals each lane against the snapshot before it, lists only the artifacts that changed, and names
its predecessor. The verifier checks the whole chain. Construction keeps one successor of each
snapshot in a domain's chain, and refuses a second head. Still to come:

- **Removal.** A change request that leaves out an artifact is refused. RI-2 removes no artifact
  yet (SU-8, SU-12).
- **A change against a sealed platform.** Every platform change still re-identifies the genesis, so
  each domain's chain starts again. A change request then needs its baseline rewritten.

## 5. Artifact versions

**No artifact carries a version.** An artifact keeps its identity when its meaning changes, and the
change arrives in a new snapshot. Construction admits an amendment against a baseline, then judges
the whole resulting package again. RI-2 runs ahead of the standard here, under Changes 1 to 3 of
`PROPOSED_STANDARD_REVISION.md`. The release package still has to list each changed artifact (RP14,
P3).

## 6. Prevention

**The claim RI-2 can prove:**

> Every design-defect class covered by a declared coherence law is rejected before construction.
> The regression shows this for each declared law. Undeclared defect classes stay outside the
> guarantee.

The claim leaves out a wrong design, a class no law covers yet, a law that is itself wrong, a bug
inside a component, and the enforcement rows still pending.

**Still to do:**

- **Shrink the worker's judgment in the verification files.** A structured `given` in O-5 lets a
  generator write the case requests, and the input sets can come from the same states. Planted
  defects stay authored, because a defect is an idea about what could go wrong.
- **Platform policy is sorted.** The 48 refusing parity cases fall into three groups:

  | Group | Cases | Who stops it |
  |---|---|---|
  | A defect in a shared artifact people write: a constitution, a kind contract, the vocabulary, the authorities | 27 | Construction alone. No ledger answer feeds these artifacts |
  | A defect of form in a generated artifact: its bytes, identity, envelope, kind or fields | 13 | Construction alone. The lane map fixes the form, so no answer can produce one |
  | A defect a combination of answers can produce | 8 | Four of them are already impossible: the lane map writes a fixed value or maps only safe options. Four rules on the platform template's fact lines rule out the rest: A-11, C1-1, C6-1 and C6-2 |

  `verification/defects/LEDGER_DEFECTS.json` plants one breach of each rule, and the ledger
  checker refuses each one.
- **A platform with no external effects builds.** When C6-1 chooses `none`, the lane map writes
  `effects: none`. The build leaves out each door and read that no answer implies, from the
  capability map. `PLATFORM_BUILD_CASES.json` builds such a platform, and its genesis leaves out
  both mail doors. The C6-1 rule refuses `none` beside another option.

## 7. Platform constitutions

**Every platform shares 23 constitutions, one per document of the standard it restates.** Each takes
its document's name, in capitals, after `PPCN_`: `4c_identity_and_addressing` gives
`PPCN_IDENTITY_AND_ADDRESSING`. The census refuses a constitution whose name differs.

## 8. Prose and reading views

**No prose names what its block lacks.** `tools/checker/reading_views.py` writes a view of each
artifact from its machine block, into the gitignored `views/`. With `--compare` it reports prose that
its block does not back. The regression requires 0 of 82, so new drift fails it.

- **Platform prose in the package.** The constitutions and kind contracts hold about 150,000
  characters of reasoning that no ledger holds. The owner decides whether the package carries it as
  it stands, or the reasoning moves into machine-block fields.

## 9. Verification still to build

- **EN-3 and EN-4 stay sampled, not proved.** A lookalike changes what a condition reads and stays
  within its requirement, and construction must admit it. Lookalikes cover 31 of 34 conditions, and
  both readers admit each one. `refusal_coverage.py` counts them. For the other three, the clean
  genesis is the only configuration the requirement permits:
  - `vocabulary_not_named_by_profile` allows one vocabulary;
  - `profile_authority_governs_its_own_subjects` allows one profile authority;
  - `projection_contract_misnamed_or_shared` allows one contract per projection, from a closed list.

  A proof would need the independent conformance checker to compare each condition with its
  requirement.
- **The independent conformance checker,** `pgc-ri2-conformance`, built from the written formats
  only.
- **A second platform.** `signed_federated` waits on seven answers from its designer: A-16, B-9,
  B-12, C3-2, C7-3, C11-1 and C12-1. The lane generator names each one.

## 9a. The runtime's own checks

The runtime checks every commit, and refuses a store changed outside it. Two checks still rest on
the generated module alone, and a planted module that skips them passes the runtime:

- **An identity of several fields, and `same_when`.** The runtime refuses a second record only on a
  single field unique within the account.
- **A one to one link.** The runtime lets a record hold the link twice. crypto_wallet's planted
  `PLANTED_SECOND_WALLET` gives a participant a second wallet, and only its run case catches it.

## 10. Open decisions

The owner decides each when the work reaches it.

1. **Standard revision `v2`.** `PROPOSED_STANDARD_REVISION.md` gathers every change RI-2 asks of
   the standard, and grows until `webmail` is finished. `webmail` then shows that RI-2 is ready for
   release. The owner cuts `v2`, fully aligned with RI-2, and RI-2 cites it from the same step on.
2. **One chain or several.** A chain has one head per system. The recommendation gives each domain
   its own chain, all starting from one platform release.
3. **Where the standard is silent.** Four laws have no requirement behind them: S1, S3, S4 with K2,
   and G3. They live in kind contracts today. Each is a change still to draft for `v2`
   (`PROPOSED_STANDARD_REVISION.md`).

4. **The parking lot.** The architecture's Part IX lists ideas that wait for the work to reach
   them.
