# PPCN_ARCHITECTURAL_INVARIANTS_V0 — Constitution: the architectural invariants

identity: `platform::PPCN_ARCHITECTURAL_INVARIANTS_V0`

This constitution restates the seventeen architectural invariants of the standard. They are the
consequences of the semantic model for how a platform is built. Each one is already enforced by an
invariant in the constitution for its part of the standard, except one. This constitution holds that
one, and its table shows where each of the seventeen lives.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Architectural Invariants (`1c`) |
| **Obligations** | AI-1 to AI-17, every requirement of `1c` |
| **Applies to** | Artifacts in all four lanes |

## Where each architectural invariant is enforced

| Requirement | Invariant | Rule | Constitution |
|---|---|---|---|
| AI-1 | `platform::PPIV_EXECUTION_CLOSURE_V0` | Behavior comes only from declaration | `PPCN_SNAPSHOT_V0` |
| AI-2 | `platform::PPIV_RELATION_DECLARED_V0` | No authority from position | `PPCN_GOVERNANCE_V0` |
| AI-3 | `platform::PPIV_AUTHORIZATION_NOT_PROHIBITION_V0` | The activities do not trade places | `PPCN_GOVERNANCE_V0` |
| AI-4 | `platform::PPIV_DETERMINATION_BEFORE_CHANGE_V0` | The decision comes before the effect | `PPCN_SEMANTIC_MODEL_V0` |
| AI-5 | `platform::PPIV_DECLARATION_FITS_V0` | Resolution and checking finish before what depends on them | `PPCN_MACHINE_BLOCK_V0` |
| AI-6 | `platform::PPIV_CLOSURE_FIRST_V0` | Not knowing what governs is never permission | `PPCN_CLOSURE_AUTHORITY_V0` |
| AI-7 | `platform::PPIV_DOMINANCE_COMPOSITION_V0` | Refusal dominates | `PPCN_GOVERNANCE_V0` |
| AI-8 | `platform::PPIV_NO_PARTIAL_OUTPUT_V0` | Refusal leaves nothing behind | `PPCN_CONSTRUCTION_V0` |
| AI-9 | `platform::PPIV_IDENTITY_DERIVED_V0` | Identity is derived, and sealing is real | `PPCN_SNAPSHOT_V0` |
| AI-10 | `platform::PPIV_ACCEPTANCE_VERIFIES_V0` | Execution runs only a verified snapshot | `PPCN_SNAPSHOT_V0` |
| AI-11 | `platform::PPIV_EXECUTION_CLOSURE_V0` | Structure is complete before execution | `PPCN_SNAPSHOT_V0` |
| AI-12 | `platform::PPIV_CANDIDATES_DECLARED_V0` | Nothing enters by discovery | `PPCN_CONSTRUCTION_V0` |
| AI-13 | `platform::PPIV_EFFECTS_THROUGH_DECLARED_SURFACES_V0` | Effects leave only through declared surfaces | `PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| AI-14 | `platform::PPIV_EVIDENCE_AT_DETERMINATION_V0` | Every determination leaves evidence | `PPCN_EVIDENCE_V0` |
| AI-15 | `platform::PPIV_REFUSALS_EVIDENCED_V0` | Evidence is output only | `PPCN_ENFORCEMENT_V0` |
| AI-16 | `platform::PPIV_INDEPENDENTLY_CHECKABLE_V0` | A stranger can check the evidence | `PPCN_EVIDENCE_V0` |
| AI-17 | `platform::PPIV_EVERY_CHANGE_GOVERNED_V0` | Change happens only by governed transformation | `PPCN_SEMANTIC_MODEL_V0` |

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_EFFECTS_THROUGH_DECLARED_SURFACES_V0` | AI-13, EX-10, RT-7, CP-8 | Property | Effects leave only through declared surfaces |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 1c
  obligations: [AI-1, AI-2, AI-3, AI-4, AI-5, AI-6, AI-7, AI-8, AI-9, AI-10, AI-11, AI-12, AI-13, AI-14, AI-15, AI-16, AI-17]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_EFFECTS_THROUGH_DECLARED_SURFACES_V0
```
