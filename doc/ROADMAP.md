# RI-2 roadmap

This document holds the work RI-2 has agreed to do and has not done yet. It is the one place for
open work. `.github/INSTANCES.md` records what each instance holds, and `SOTU.md` records the
current state.

## 1. Where RI-2 stands

**Instance 2 runs two domains on one generated platform.**

- **The platform.** The lanes of `local_unsigned` come from its seeds, through
  `catalogs/PLATFORM_LANE_MAP_V0.md`. Every platform shares one registry of contracts and
  constitutions.
- **The domains.** `collatz_conjecture` and `webmail` are each generated from one ledger. Webmail
  keeps records, and its store modules are generated too.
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
the build names the ledger questions behind it, from the candidate's provenance. Three things
remain:

- **Generators still raise on their own mistakes.** The build reports any crash as a generator
  defect, naming the stage. Each generator should instead refuse with a sentence that names the
  ledger question or the tool.
- **The baseline cause has no planted case.** The build seals every baseline itself, so a damaged
  snapshot store refuses at the genesis seal, as construction. The baseline cause appears when a
  domain builds on a genesis sealed elsewhere.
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
| P1 | Modules as component leaves | The run cases pass with `modules/` deleted |
| P2 | The declared runtime requirement | A runtime that lacks a required import refuses before running |
| P3 | The release package and its verifier, after M8 | The package verifies and runs from an empty folder, and verification refuses any altered member |
| P4 | The inspector reads the package | The inspector traces an artifact back to its ledger question |
| P5 | The release chain, with the first change request after P3 | Altering a past release breaks verification, and construction refuses a second head |
| P6 | Runtime attestations | The package lists each tested runtime with its results |

## 5. Dropping artifact versions

These steps land with standard revision `v2`, which the owner cuts once `webmail` is finished. They
join one genesis reseal with P1, P2 and §7.

- Remove the `_V<n>` suffix from every name, and the `version` field from every envelope.
- Have construction re-admit the whole package for every release. The policy in force judges the
  change, and the resulting policy judges the whole package.
- Rerun every run case for every release.
- List each changed artifact in the package. The verifier works out the same list from the two
  release roots.
- Retire two refusals: `identity_kept_while_canonical_form_changed` and
  `version_raised_without_semantic_change`. `reference_to_superseded_identity` stays, because SU-5
  still governs supersession between two identities.

## 6. Prevention

**The claim RI-2 can prove:**

> Every design-defect class covered by a declared coherence law is rejected before construction.
> The regression shows this for each declared law. Undeclared defect classes stay outside the
> guarantee.

The claim leaves out a wrong design, a class no law covers yet, a law that is itself wrong, a bug
inside a component, and the enforcement rows still pending.

**Still to do:**

- **Plant a defect for K6.** The regression reports the four measures (`tools/tests/measures.py`).
  Twelve of the 13 laws have a planted defect. K6, whole commits, needs a component that fails
  between two changes.
- **Give each outcome a case that reaches it.** Every outcome has a result class (K3). Twelve
  webmail outcomes still have no run case, and each new case needs the designer's confirmation.
- **Replace the generators' three remaining prose rules with structured answers:**

  | The generator reads today | The template asks instead |
  |---|---|
  | "adds one link" or "ends one link" | `link`: adds or ends |
  | "the contacts the caller's account owns" | `thing`: one C-1 state, or the C-5 record |
  | A refusal outcome that names a unique field | `refuses`: the C-1 field whose rule the outcome reports |

- **Shrink the worker's judgment in the verification files.** A structured `given` in O-5 lets a
  generator write the case requests, and the input sets can come from the same states. Planted
  defects stay authored, because a defect is an idea about what could go wrong.
- **Treat platform policy the same way.** Sort the 15 platform refusals into those a platform
  ledger rule can prevent and those only construction can judge. Add the preventable ones to the
  platform ledger template.

## 7. Platform constitutions

**Every platform shares 23 constitutions, one per document of the standard it restates.** Merging
them into six, one per part, would need an artifact with several identities in one envelope. Every
reader expects one identity per block, so the constitutions stay 23.

**Each constitution takes the name of the document it restates.** The name is the document's file
name without its code, in capitals: `4c_identity_and_addressing` gives
`PPCN_IDENTITY_AND_ADDRESSING`. Ten constitutions already follow this rule. Thirteen change, in the
genesis reseal of §5:

| Restates | Today | Becomes |
|---|---|---|
| `2a` | `PPCN_GOVERNANCE` | `PPCN_GOVERNANCE_STANDARD` |
| `2b` | `PPCN_ONTOLOGY` | `PPCN_GOVERNANCE_ONTOLOGY` |
| `2e` | `PPCN_CLOSURE_AUTHORITY` | `PPCN_GOVERNANCE_CLOSURE_AND_AUTHORITY` |
| `2f` | `PPCN_ENFORCEMENT` | `PPCN_ENFORCEMENT_AND_REFUSAL` |
| `3a` | `PPCN_EXECUTION` | `PPCN_EXECUTION_MODEL` |
| `3e` | `PPCN_EVIDENCE` | `PPCN_EVIDENCE_ATTESTATION_PROVENANCE` |
| `4a` | `PPCN_CONSTRUCTION` | `PPCN_GOVERNED_CONSTRUCTION` |
| `4c` | `PPCN_IDENTITY` | `PPCN_IDENTITY_AND_ADDRESSING` |
| `5a` | `PPCN_INTERACTION_BOUNDARY` | `PPCN_GOVERNED_INTERACTION_BOUNDARY` |
| `5b` | `PPCN_INSPECTION` | `PPCN_GOVERNED_INSPECTION` |
| `6a` | `PPCN_PLATFORM_PROFILE` | `PPCN_NORMATIVE_PLATFORM_PROFILE` |
| `6b` | `PPCN_ENVIRONMENT_PROFILE` | `PPCN_EXECUTION_ENVIRONMENT_PROFILES` |
| `6c` | `PPCN_DOMAIN_PROFILE` | `PPCN_DOMAIN_PROFILES` |

The new names carry no version suffix. Every refusal that cites `<constitution>#<requirement>`
changes with them. The census then refuses a constitution whose name differs from its document's.

## 8. Prose and reading views

- **Build the tool that writes a reading view from each machine block,** into the gitignored
  `views/`. A generated view cannot drift from its block.
- **Compare those views with the hand-written prose,** and decide which prose to retire.
  Construction ignores prose, so hand-written prose can drift from its block today.
- **Platform prose in the package.** The constitutions and kind contracts hold about 150,000
  characters of reasoning that no ledger holds. The owner decides whether the package carries it as
  it stands, or the reasoning moves into machine-block fields.

## 9. Verification still to build

- **Rows still to prove.** 24 `by_construction` rows name a test still to write. Most need four
  small tests: construct twice and compare, move a file, shuffle the candidates, and run without the
  evidence folder. 146 rows are `pending` on a later activity.
- **EN-3 and EN-4.** Nothing checks yet that a condition refuses only what its requirement forbids.
- **The independent conformance checker,** `pgc-ri2-conformance`, built from the written formats
  only.
- **A second platform.** `signed_federated` waits on seven answers from its designer: A-16, B-9,
  B-12, C3-2, C7-3, C11-1 and C12-1. The lane generator names each one.

## 10. Open decisions

The owner decides each when the work reaches it.

1. **Standard revision `v2`.** `PROPOSED_STANDARD_REVISION.md` gathers every change RI-2 asks of
   the standard, and grows until `webmail` is finished. `webmail` then shows that RI-2 is ready for
   release. The owner cuts `v2`, fully aligned with RI-2, and RI-2 cites it from the same step on.
2. **One chain or several.** A chain has one head per system. The recommendation gives each domain
   its own chain, all starting from one platform release.
3. **A requirement seed.** A machine could write a seed from each ledger that holds only the answers
   generators read, with no wording, names or reasoning. Its digest would then change only when a
   requirement changes, so a release could cover it and the inspector could read it. One test proves
   a seed complete: any edit outside the seed leaves every generated artifact unchanged.
4. **Where the standard is silent.** Four laws have no requirement behind them: S1, S3, S4 with K2,
   and G3. They live in kind contracts today. Each is a change still to draft for `v2`
   (`PROPOSED_STANDARD_REVISION.md`).

5. **The parking lot.** The architecture's Part IX lists ideas that wait for the work to reach
   them.
