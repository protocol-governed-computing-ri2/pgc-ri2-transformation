# PPNP_LOCAL_UNSIGNED_V0 — Platform profile: local unsigned

identity: `platform::PPNP_LOCAL_UNSIGNED_V0`

This profile sets what a platform must do to claim it. The platform runs on one machine, holds no
signing key, and keeps its evidence on that machine. The profile sets rules. It builds nothing.

| | |
|---|---|
| **Kind** | `platform_profile`, code `PPNP` |
| **Lane** | Platform policy |
| **Authority** | The owner, `platform::PPAU_OWNER_V0` |
| **Proposed by** | The platform architect |
| **Accepted by** | The platform architect and a domain-side party. One person holds both roles today, so a second person still has to accept it |
| **Derives from** | No earlier profile |
| **Seeded from** | `platform::SEED_POLICY_LOCAL_UNSIGNED_V0`, items A-1, A-3 to A-18, A-21 |

## What the platform offers

**The platform offers an interaction boundary, inspection and transformation. It joins no
federation.** The platform shows that we can build it, seal it, accept it and inspect it. Its
first domain takes requests from a web page, so the platform accepts requests through an
interaction boundary. (A-1)

**The platform requires two domains: platform and inspection.** A platform must answer questions
about itself, so it needs inspection from the start. It supports transformation without requiring
it. The conformance domain arrives later, as a governed change. (A-18)

## What a contract may say

**A contract may declare four outcomes: succeeded, refused, not applicable and failed.** Each one
tells the caller something different: it worked, a rule said no, the request did not apply, or
something broke. (A-3)

**The interaction boundary returns three result classes: accepted, refused and unavailable.** A
request is admitted and runs, a rule turns it down, or the platform cannot serve it. (A-4)

**The platform governs every interaction form and every protocol binding as an artifact.** Each
one is admitted and sealed like any other, so nothing about the boundary arrives from outside the
snapshot. (A-13, A-14)

## What a snapshot carries

**Each snapshot carries four projections: canonical form, kind index, identity index and store
index.** Inspection uses them to answer what the snapshot holds, what each identity is, and which
stores exist. (A-5)

**Every name takes the form `<namespace>::<IDENTITY>`, and the profile lists every namespace.**
Construction refuses a reference to an unlisted namespace. It never guesses one. (A-6)

**The platform keeps evidence forever.** It writes evidence into the sealed snapshot and into each
run's trace, and it deletes neither. One machine has no storage pressure, and a checker may need the
evidence later. (A-8)

## When construction refuses

**Construction requires a declaration for every fact it needs.** It checks five conditions and
refuses if any one fails. The refusal names the missing fact and the checklist item that should have
supplied it.

1. Every outcome a contract declares has a route.
2. Every workflow reaches an end state on every outcome.
3. Every reference resolves inside a listed namespace.
4. Every side effect names the state it touches.
5. A declaration orders every pair of effects whose order matters.

Construction fills no gap: no defaults, no guesses. (A-12)

**The platform refuses a run that fails partway.** It never resumes from a state nobody declared.
(A-21)

## Who may read, and on what trust

**The platform vouches for its own evidence. It offers no trust root.** Instead, a checker recomputes
the snapshot's integrity from the bytes of every artifact in it. A checker that needs a third party's
signature must use a different platform. (A-7)

**Only the operator reads the platform, with a read tool on the same machine.** Nobody outside the
machine reaches it, so the platform admits no other callers. It records no reader names, because
only one reader exists. The read tool reads projections only. (A-9, A-10, A-11)

## What the platform claims

**The platform makes three conformance claims:** snapshots never change, execution is deterministic,
and construction resolves every invocation before execution. (A-16)

**The platform meets two of the three parts of the genesis claim.** A checker recomputes the
snapshot's integrity from the bytes of every artifact, and the composition rules pass over the
whole. The third part, a second person accepting profile changes, is still pending. (A-15)

## What this profile refers to

These platform policy artifacts complete the profile. Each one is a separate artifact, accepted the
same way.

| Concern | Artifact |
|---|---|
| Environment | `platform::PPEP_LOCAL_UNSIGNED_V0` |
| Admissible kinds | `platform::PPKV_V0` |
| Record field classification | `platform::PPEC_V0` |
| Where values may come from | `platform::PPAD_V0` |
| Constitutions and invariants | The facilities above select them: one constitution for each part of the standard the platform needs, and one invariant for each rule it enforces |

## What the platform's policy restates

**The platform's constitutions restate 23 of the standard's 26 documents with requirements.** The
profile leaves out three, each for a recorded reason. The conceptual model (`1a`) binds the
standard's own documents. The semantic model (`1b`) stays, because most of its requirements bind
determinations. Domain profiles (`6c`) state what every domain accepts, so the platform restates
them for all its domains. The conformance documents (`7a` and `7b`) bind
conformance claims. `tools/census.py` checks that every requirement belongs to exactly one place.

## Machine block

```yaml
envelope:
  identity: platform::PPNP_LOCAL_UNSIGNED_V0
  version: 0
  kind: platform_profile
  governance:
    authority: platform::PPAU_OWNER_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect, domain_side_party]
    externality: pending_second_acceptor
declaration:
  derives_from: none
  facilities: [interaction_boundary, inspection_read_surface, transformation]
  domains:
    required: [platform, inspection]
    excluded: []
  outcomes: [succeeded, refused, not_applicable, failed]
  result_classes: [accepted, refused, unavailable]
  interaction_forms_governed: yes_governed
  protocol_bindings_governed: yes_governed
  projections: [canonical_form, kind_index, identity_index, store_index]
  namespaces:
    form: "<namespace>::<IDENTITY>"
    closed: true
  evidence_retention: indefinite
  sufficiency:
    - every_outcome_routed
    - every_workflow_reaches_a_terminal_state
    - every_reference_closed
    - every_side_effect_names_its_state
    - every_effect_ordering_declared
  partial_application: never_resumed
  trust_root: none
  read_surface:
    openness: operator_only
    reads_attributed: false
    reach: local_read_tool_on_same_host
  claims: [SNAPSHOT_IMMUTABILITY, DETERMINISTIC_EXECUTION, COMPILED_INVOCATION_RESOLUTION]
  genesis_discharge:
    discharged_by:
      - integrity_recomputed_from_constituent_bytes
      - composition_conformance_rules_pass
    pending: [externality]
  refers_to:
    environment_profile: platform::PPEP_LOCAL_UNSIGNED_V0
    kind_vocabulary: platform::PPKV_V0
    record_field_classification: platform::PPEC_V0
    admissibility_table: platform::PPAD_V0
    constitutions: derived_from_facilities
  standard_coverage:
    revision: "06749db"
    not_restated:
      - {part: 1a, reason: specification_subject}
      - {part: 7a, reason: conformance_subject}
      - {part: 7b, reason: conformance_subject}
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [A-1, A-3, A-4, A-5, A-6, A-7, A-8, A-9, A-10, A-11, A-12, A-13, A-14, A-15, A-16, A-17, A-18, A-21]
```
