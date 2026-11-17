# PPNP_LOCAL_UNSIGNED_V0 — Platform profile: local unsigned

identity: `platform::PPNP_LOCAL_UNSIGNED_V0`

This profile states what every platform that claims it must satisfy. A platform constituted under it
runs on one machine, carries no signing key, and keeps its evidence locally. The profile constrains
the platform. It builds nothing.

| | |
|---|---|
| **Kind** | `PPNP`, platform profile |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Proposed by** | The platform architect |
| **Accepted by** | The platform architect and a domain-side party. Today one person holds both roles, so externality is pending a second acceptor |
| **Derives from** | No earlier profile |
| **Seeded from** | `platform::SEED_POLICY_LOCAL_UNSIGNED_V0`, items A-1, A-3 to A-18, A-21 |

## What the platform uses

**The platform offers an inspection read surface and supports transformation. It offers no
interaction boundary and takes part in no federation.** The first platform must show that it can be
built, sealed, accepted and inspected. Nothing outside the machine sends it requests yet, so an
interaction boundary would add a surface with nothing to serve. (A-1)

**Two domains are required: platform and inspection. None is excluded.** A platform must be able to
answer questions about itself, so inspection is required from the start. Transformation is supported
but not required. The conformance domain arrives later, as a governed change. (A-18)

## What a contract may say

**A contract may declare four outcomes: succeeded, refused, not applicable and failed.** Four
outcomes separate the cases a caller must treat differently: it worked, a rule said no, the request
did not apply, and something broke. (A-3)

**The platform returns no result classes,** because it has no interaction boundary. For the same
reason, neither interaction forms nor protocol bindings arise as governed artifacts. (A-4, A-13,
A-14)

## What a snapshot carries

**A snapshot carries four projections: canonical form, kind index, identity index and store index.**
These are the projections inspection needs to answer what the snapshot contains, what each identity
is, and which stores exist. (A-5)

**Every name has the form `<namespace>::<IDENTITY>`, and the set of namespaces is closed.** A
reference to a namespace the profile does not list is refused, never guessed. (A-6)

**Evidence is kept indefinitely.** It is written into the sealed snapshot and into per-run traces,
and nothing removes either. A single local machine has no retention pressure that would justify
deleting what a checker may need later. (A-8)

## When construction refuses

**Construction refuses a design unless every fact it needs is fixed by a declaration.** Five
conditions must hold, and construction refuses where any one fails. It names the missing fact and
the item that should have fixed it:

1. Every outcome a contract declares is routed.
2. Every workflow reaches a terminal state on every outcome.
3. Every reference resolves inside a declared namespace.
4. Every side effect names the state it touches.
5. Wherever the order of two effects matters, a declaration states it.

Construction never fills, defaults or infers a missing fact. (A-12)

**A transition is never resumed after partial application.** If a step fails partway, the run is
refused. The platform never continues from a state nobody declared. (A-21)

## Who may read, and on what trust

**Evidence is self-asserted. A checking party accepts no trust root.** Acceptance recomputes the
snapshot's integrity from the bytes of every constituent instead. A checking party that needs more
than self-assertion is not served by this platform. (A-7)

**Only the operator reads the platform, through a local read tool on the same host.** Nobody outside
the machine can reach the read surface, so there is no caller class to admit. Reads are not
attributed, because there is only one possible reader. The read tool reads projections, never
internals. (A-9, A-10, A-11)

## What the platform claims

**The profile supports three conformance claims:** snapshot immutability, deterministic execution,
and compiled invocation resolution. (A-16)

**The genesis claim is discharged in two parts and pending in one.** Acceptance recomputes the
snapshot's integrity from the bytes of every constituent, and the composition conformance rules pass
over the whole. Externality is pending: it needs a second acceptor for profile changes. (A-15)

## What this profile refers to

These platform policy artifacts complete the profile. Each is its own artifact, accepted the same
way.

| Concern | Artifact |
|---|---|
| Environment | `platform::PPEP_LOCAL_UNSIGNED_V0` |
| Admissible kinds | `platform::PPKV_V0`, once the kind codes are fixed |
| Record field classification | `platform::PPEC_V0` |
| Admissibility of value sources | `platform::PPAD_V0` |
| Constitutions and invariants | Derived from the facilities: one constitution per area of the standard the platform needs, each holding one invariant per requirement it enforces |

## Machine block

```yaml
envelope:
  identity: platform::PPNP_LOCAL_UNSIGNED_V0
  version: 0
  kind: PPNP
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect, domain_side_party]
    externality: pending_second_acceptor
declaration:
  derives_from: none
  facilities: [inspection_read_surface, transformation]
  domains:
    required: [platform, inspection]
    excluded: []
  outcomes: [succeeded, refused, not_applicable, failed]
  result_classes: []
  interaction_forms_governed: not_applicable
  protocol_bindings_governed: not_applicable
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
    evidence_classification: platform::PPEC_V0
    admissibility: platform::PPAD_V0
    constitutions: derived_from_facilities
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [A-1, A-3, A-4, A-5, A-6, A-7, A-8, A-9, A-10, A-11, A-12, A-13, A-14, A-15, A-16, A-17, A-18, A-21]
```
