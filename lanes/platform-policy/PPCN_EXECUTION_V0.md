# PPCN_EXECUTION_V0 — Constitution: execution

identity: `platform::PPCN_EXECUTION_V0`

This constitution sets how a run behaves. Execution carries out what the sealed snapshot already
decided. It moves only on declared outcomes, by routing the snapshot holds, and refuses wherever the
declarations give no answer. It decides nothing of its own.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Execution Model (`3a`) |
| **Obligations** | EX-1 to EX-18, every requirement of `3a` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Execution originates nothing.** Every step carries out behavior the snapshot already holds.

**Routing comes from the snapshot alone**, and only a declared outcome moves a run forward.

**An undeclared or unrouted outcome stops the run**, at every level of a composition. So does a
result that does not fit its contract.

**Where the declarations are silent, the run refuses.** Nothing retries, falls back or picks a
default on its own.

**Only a store's owner writes it**, every effect leaves through a declared surface, an event never
starts a run, and how a request arrived changes nothing.

**Every run leaves evidence of its path**, so a stranger can check it against the snapshot.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_ROUTING_IS_DATA_V0` | EX-2, EX-3, EX-4, EX-17 | Property | Routing comes from the snapshot alone |
| `platform::PPIV_UNROUTED_OUTCOME_REFUSED_V0` | EX-5, EX-18, CP-4 | Refusal | An undeclared or unrouted outcome stops the run |
| `platform::PPIV_RESULT_FITS_CONTRACT_V0` | EX-12 | Refusal | A step's result fits its contract |
| `platform::PPIV_NO_IMPROVISATION_V0` | EX-6, EX-14, RT-6, RT-9 | Property | Where the declarations are silent, the run refuses |
| `platform::PPIV_STORE_WRITTEN_BY_OWNER_V0` | EX-9 | Property | Only a store's owner writes it |
| `platform::PPIV_EVENTS_TRIGGER_NOTHING_V0` | EX-11 | Property | An event never starts a run |
| `platform::PPIV_BOUNDARY_NEUTRAL_V0` | EX-13 | Property | How a request arrived changes nothing |
| `platform::PPIV_EXECUTION_CLOSURE_V0` | SN-4, SN-10, AI-1, AI-11, EX-1, EX-7, RT-2, CP-5 | Property | Execution uses only what the snapshot holds. Held by `PPCN_SNAPSHOT_V0` |
| `platform::PPIV_EVERY_CHANGE_GOVERNED_V0` | SM-1, SM-9, AI-17, EX-8, TR-1 | Property | Every change is a governed transition. Held by `PPCN_SEMANTIC_MODEL_V0` |
| `platform::PPIV_EFFECTS_THROUGH_DECLARED_SURFACES_V0` | AI-13, EX-10, RT-7, CP-8 | Property | Effects leave only through declared surfaces. Held by `PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| `platform::PPIV_EVIDENCE_FIELDS_CLASSIFIED_V0` | EV-1, EV-5, EV-17, EV-18, EV-19, SM-8, EX-15 | Refusal | The record classification meets the evidence floor. Held by `PPCN_EVIDENCE_V0` |
| `platform::PPIV_REFUSAL_ESTABLISHES_GROUNDS_V0` | EN-8, EN-14, EX-16 | Property | A refusal shows what refused what, and why. Held by `PPCN_ENFORCEMENT_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_EXECUTION_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 3a
  obligations: [EX-1, EX-2, EX-3, EX-4, EX-5, EX-6, EX-7, EX-8, EX-9, EX-10, EX-11, EX-12, EX-13, EX-14, EX-15, EX-16, EX-17, EX-18]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_ROUTING_IS_DATA_V0
    - platform::PPIV_UNROUTED_OUTCOME_REFUSED_V0
    - platform::PPIV_RESULT_FITS_CONTRACT_V0
    - platform::PPIV_NO_IMPROVISATION_V0
    - platform::PPIV_STORE_WRITTEN_BY_OWNER_V0
    - platform::PPIV_EVENTS_TRIGGER_NOTHING_V0
    - platform::PPIV_BOUNDARY_NEUTRAL_V0
```
