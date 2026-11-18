# PPCN_CAPABILITY_V0 — Constitution: capabilities

identity: `platform::PPCN_CAPABILITY_V0`

This constitution sets what a capability is: a unit of behavior reached only through its declared
contract. The contract closes the capability's inputs, outputs and outcomes, and says whether it has
effects and whether it is deterministic. A binding names the component that realizes it, by digest.
On the platform side, `PBCT` declares a transform and `PBCS` a side effect.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Capability (`3d`) |
| **Obligations** | CP-1 to CP-13, every requirement of `3d` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A capability is reached only through its contract**, and the contract closes everything it
exposes.

**A transform never reaches an effect**, directly or through other capabilities. Every effect
passes through a declared side effect.

**A binding is declared by digest, resolves before dispatch, and changes nothing the contract
says.** Any realization of a contract gives the same consequences.

**A result that is not a declared outcome is never routed on**, and a composed step answers for its
contract's whole outcome set.

**A capability grants no authority**, and being reachable is not permission.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_NON_EFFECTING_STAYS_PURE_V0` | CP-7 | Refusal | A transform never reaches an effect |
| `platform::PPIV_CONTRACT_IS_THE_INTERFACE_V0` | CP-1, CP-3, CP-6 | Property | A capability is reached only through its contract |
| `platform::PPIV_CONTRACT_CLOSED_V0` | CP-2, CP-12 | Property | A capability contract closes its inputs, outputs and outcomes |
| `platform::PPIV_BINDING_DECLARED_V0` | CP-9 | Property | A binding is declared and changes nothing |
| `platform::PPIV_REALIZATION_SUBSTITUTABLE_V0` | CP-10 | Property | Any realization of a contract gives the same consequences |
| `platform::PPIV_UNROUTED_OUTCOME_REFUSED_V0` | EX-5, EX-18, CP-4 | Refusal | An undeclared or unrouted outcome stops the run. Held by `PPCN_EXECUTION_V0` |
| `platform::PPIV_EXECUTION_CLOSURE_V0` | SN-4, SN-10, AI-1, AI-11, EX-1, EX-7, RT-2, CP-5 | Property | Execution uses only what the snapshot holds. Held by `PPCN_SNAPSHOT_V0` |
| `platform::PPIV_EFFECTS_THROUGH_DECLARED_SURFACES_V0` | AI-13, EX-10, RT-7, CP-8 | Property | Effects leave only through declared surfaces. Held by `PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| `platform::PPIV_AUTHORITY_FROM_NORMS_ONLY_V0` | GO-6, GO-7, GO-8, CP-11, IN-12 | Refusal | Only normative elements govern. Held by `PPCN_ONTOLOGY_V0` |
| `platform::PPIV_OUTCOME_ANSWERED_V0` | GC-15, CP-13 | Refusal | Every reachable outcome has an answer. Held by `PPCN_CONSTRUCTION_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_CAPABILITY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 3d
  obligations: [CP-1, CP-2, CP-3, CP-4, CP-5, CP-6, CP-7, CP-8, CP-9, CP-10, CP-11, CP-12, CP-13]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_NON_EFFECTING_STAYS_PURE_V0
    - platform::PPIV_CONTRACT_IS_THE_INTERFACE_V0
    - platform::PPIV_CONTRACT_CLOSED_V0
    - platform::PPIV_BINDING_DECLARED_V0
    - platform::PPIV_REALIZATION_SUBSTITUTABLE_V0
```
