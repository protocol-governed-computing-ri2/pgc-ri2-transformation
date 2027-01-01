# PLATFORM_CONCERNS

**Seven concerns organize a platform.** Follow one run, and ask what crosses its edge: something triggers it, it
executes, it leaves state, it reaches outside, it leaves evidence, somebody reads the governance behind it, and one
day the platform itself changes. Each crossing is one concern. A frame of four parts serves all seven.

`tools/lanes/draw_platform_map.py` reads this catalog and draws `pgc-ri2-platforms/PLATFORM_MAP.md`.

- **Each platform kind and each constitution has one home here.** The tool refuses a kind without a home, and a home
  for a kind that the vocabulary lacks.
- **A concern organizes, and it grants nothing** (CA-6). It stands outside every seal, so a new name or a new home
  moves no identity.
- **A new kind names its home here** in the change that adds it.
- **`gaps` holds what no artifact states yet,** with the reason. `in` says how far each one has come: `code` when a
  program already decides it, and `nowhere` when nothing does.

```yaml
concerns:
  - name: Trigger
    asks: What may start a run, and how does it arrive?
    kinds: [boundary, delivery]
    constitutions: [INTERACTION, GOVERNED_INTERACTION_BOUNDARY]
  - name: Execution
    asks: Where, when and within what limits does a run work?
    kinds: [environment_profile, placement, scheduling, budget]
    constitutions: [EXECUTION_MODEL, RUNTIME, EXECUTION_ENVIRONMENT_PROFILES]
  - name: Persistence
    asks: What does the platform remember, and what survives a failure?
    kinds: [state_operation, storage, recovery]
    constitutions: [RECORDS_AND_TRANSACTIONS]
  - name: Reach
    asks: Which operations can components call, and which outside systems do they reach?
    kinds: [outside_system, door, external_effects, platform_realization_binding]
    constitutions: [COMPONENT]
  - name: Evidence
    asks: What proves an outcome, and what is kept only for diagnosis?
    kinds: [evidence_content_rule, evidence_store, debug_log, platform_evidence_obligation]
    constitutions: [EVIDENCE_ATTESTATION_PROVENANCE]
  - name: Audience
    asks: Who may read the governance, and what do they see?
    kinds: [disclosure_view, read_operation, reader, platform_identification]
    constitutions: [GOVERNED_INSPECTION, PROJECTION]
  - name: Change
    asks: How does the platform move to a new release?
    kinds: [change_and_versioning]
    constitutions: [SNAPSHOT, GOVERNED_CONSTRUCTION, GOVERNED_TRANSFORMATION, SUPERSESSION]
frame:
  - name: Language
    asks: What can we say?
    kinds: [kind_vocabulary, kind_definition]
    constitutions: [KIND_VOCABULARY, MACHINE_BLOCK, GOVERNANCE_ONTOLOGY, IDENTITY_AND_ADDRESSING]
  - name: Authority
    asks: Who decides?
    kinds: [platform_authority]
    constitutions: [GOVERNANCE_CLOSURE_AND_AUTHORITY]
  - name: Promise
    asks: What does this platform claim to be?
    kinds: [platform_profile]
    constitutions: [NORMATIVE_PLATFORM_PROFILE, DOMAIN_PROFILES]
  - name: Rules
    asks: What must hold, and which sources count?
    kinds: [platform_constitution, admissibility_table]
    constitutions: [GOVERNANCE_STANDARD, ENFORCEMENT_AND_REFUSAL, PGC_MODEL, ARCHITECTURAL_INVARIANTS, MODEL_RULES, COMPOSITION_AND_FEDERATION]
empty_kinds:
  - {kind: platform_evidence_obligation, because: "No claim of the platform has its obligation written yet. It waits for the work on evidence obligations (R35)"}
gaps:
  - {concern: Trigger, in: code, what: "A sign-in link lasts 15 minutes, and a session has no time limit", because: "No ledger question asks for either"}
  - {concern: Trigger, in: code, what: "The timeouts of the link between two nodes", because: "No ledger question asks for them"}
  - {concern: Trigger, in: nowhere, what: "A limit on how often a caller may ask", because: "No use needs it yet"}
  - {concern: Execution, in: nowhere, what: "The operator's stop of one workflow", because: "RT-15 is pending (R8)"}
  - {concern: Persistence, in: code, what: "A run that loses a commit race decides again, up to 3 attempts", because: "No ledger question asks for the number"}
  - {concern: Persistence, in: nowhere, what: "Backup and restore, large objects, and confidentiality for each record type", because: "No member needs them yet"}
  - {concern: Reach, in: code, what: "A mail call ends after 30 seconds", because: "The environment profile promises the same number, and the code holds its own copy"}
  - {concern: Evidence, in: nowhere, what: "Measures of a running platform, beyond the debug log", because: "No use needs them yet"}
  - {concern: Change, in: code, what: "Which public key a node trusts", because: "The key stands outside the snapshot on purpose, because a snapshot never vouches for itself"}
  - {concern: Change, in: nowhere, what: "The replacement of a key, a member's exit, and the deletion of an old release", because: "CO-15 and SU-12 are pending, and no requirement names the key"}
```
