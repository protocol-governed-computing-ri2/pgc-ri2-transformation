# Slice 1 review

Slice 1 closes when a person reads what both platform lanes hold and accepts it (Architecture §5).
This sheet lists every item to read, with one question each. Tick the box when you accept the item.
When you reject one, write a line under it, and the fix comes back to this sheet.

Each artifact states its rules in prose, then repeats them in its machine block for construction.
Judge the prose first: a reader should take in each rule on one pass. Then check that the machine
block says the same thing. The folder for each artifact is `registry/<lane>/<KIND>/`.

## 1. The local platform's answers

- [ ] `dossiers/local-unsigned/CHECKLIST_LOCAL_UNSIGNED_V0.md`: do the answers say what the local
  platform should be?
- [ ] `dossiers/signed-federated/CHECKLIST_SIGNED_FEDERATED_V0.md`: does it offer the same items and
  answers, unchosen where they do not apply?
- [ ] `dossiers/CAPABILITY_MAP_V0.md`: does each row imply what its answer should imply? The local
  answers imply the five read operations and no capability.

## 2. The profiles

- [ ] `PPNP_LOCAL_UNSIGNED_V0`, the platform profile: do its facilities, projections, claims and
  genesis discharge say what the local platform claims? Acceptance now checks the projections and
  the discharge against every snapshot.
- [ ] `PPEP_LOCAL_UNSIGNED_V0`, the environment profile: do its allowed roles and environment inputs
  match one machine?

## 3. The constitutions

Read each constitution's "What it holds", then its rows beside its reading view in `views/`, which
shows each requirement's text. Each row decides one requirement: the condition that refuses a
violation, or its gap. A tool generates the 299 invariants from the rows, so nobody reviews them.

- [ ] `PPCN_ARCHITECTURAL_INVARIANTS_V0`
- [ ] `PPCN_CAPABILITY_V0`
- [ ] `PPCN_CLOSURE_AUTHORITY_V0`
- [ ] `PPCN_CONSTRUCTION_V0`
- [ ] `PPCN_ENFORCEMENT_V0`
- [ ] `PPCN_ENVIRONMENT_PROFILE_V0`
- [ ] `PPCN_EVIDENCE_V0`, which also defines the determination record construction now writes
- [ ] `PPCN_EXECUTION_V0`
- [ ] `PPCN_GOVERNANCE_V0`
- [ ] `PPCN_GOVERNED_TRANSFORMATION_V0`
- [ ] `PPCN_IDENTITY_V0`
- [ ] `PPCN_INSPECTION_V0`
- [ ] `PPCN_KIND_VOCABULARY_V0`
- [ ] `PPCN_MACHINE_BLOCK_V0`, which also defines the machine block
- [ ] `PPCN_ONTOLOGY_V0`
- [ ] `PPCN_PLATFORM_PROFILE_V0`
- [ ] `PPCN_PROJECTION_V0`
- [ ] `PPCN_RUNTIME_V0`
- [ ] `PPCN_SEMANTIC_MODEL_V0`
- [ ] `PPCN_SNAPSHOT_V0`
- [ ] `PPCN_SUPERSESSION_V0`

## 4. The kind contracts

Each contract lists the fields of one kind. For each, ask whether the fields are the ones you
expect, and whether each field's description says what it holds.

- [ ] The 21 contracts in `registry/platform-policy/KIND_CONTRACT/`, starting with
  `PPKC_KIND_CONTRACT_V0`, which checks every contract, itself included.

## 5. The other policy artifacts

- [ ] `PPKV_V0`, the kind vocabulary: is each kind in the right lane and category?
- [ ] `PPEC_V0`, the record field classification: is each record field in the right class?
- [ ] `PPAD_V0`, the admissibility table: who may propose and accept each kind?
- [ ] `PPAU_OWNER_V0` and `PPAU_PLATFORM_V0`: does each authority govern what it should?
- [ ] `PPPJ_CANONICAL_FORM_V0`, `PPPJ_IDENTITY_INDEX_V0` and `PPPJ_KIND_INDEX_V0`: does each
  contract say what its projection carries and leaves out?
- [ ] `PPPJ_STORE_INDEX_V0`: the standard never defined `store_index`. This contract reads it as
  the list of every snapshot leaf by digest, with its size and type. Is that the reading you want?

## 6. The eight category calls

The standard leaves these to judgment. Each one decides what a kind may refer to, and whether it
may govern.

- [ ] `placement` is operational.
- [ ] `platform_evidence` is operational.
- [ ] `change_and_versioning` is operational.
- [ ] `budget` is normative.
- [ ] `authority` is normative.
- [ ] `projection_contract` is contractual.
- [ ] `intent` is contractual.
- [ ] `domain_event` is definitional.

## 7. The platform behavior

- [ ] `PBPL_LOCAL_UNSIGNED_V0`, the placement: one worker and one evidence store.
- [ ] `PBST_LOCAL_UNSIGNED_V0`, state and storage: two store classes, no stores yet, one writer
  and one transaction per execution. Is this the shape you want?
- [ ] `PBSC_LOCAL_UNSIGNED_V0`, scheduling.
- [ ] `PBRC_LOCAL_UNSIGNED_V0`, recovery.
- [ ] `PBEF_LOCAL_UNSIGNED_V0`, external effects.
- [ ] `PBEV_LOCAL_UNSIGNED_V0`, evidence, and its successor `PBEV_LOCAL_UNSIGNED_V1`, which adds
  the hash chain.
- [ ] `PBBG_LOCAL_UNSIGNED_V0`, budgets.
- [ ] `PBUP_LOCAL_UNSIGNED_V0`, change and versioning.
- [ ] The five read operations in `READ_OPERATION/`: do they answer the four questions of the
  inspection read surface?

## 8. What construction produces

- [ ] The genesis snapshot: read a few leaves with
  `../pgc-ri2-snapshot/target/release/inspect ../snapshots/5baa320e872a8637aeaa7bdc44bf3294f299fef9387710b640e15705f11aaa2e --evidence ../evidence --serve`, or one leaf with `--show <identity>`.
  Can you find each artifact by its name, and read it?
- [ ] The construction records in `../evidence/`: does each record say what construction decided,
  under which closure, and why?
