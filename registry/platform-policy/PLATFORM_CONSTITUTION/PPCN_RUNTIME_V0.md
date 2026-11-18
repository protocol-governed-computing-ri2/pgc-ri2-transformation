# PPCN_RUNTIME_V0 — Constitution: the runtime

identity: `platform::PPCN_RUNTIME_V0`

This constitution sets what the runtime is: the part of the platform that carries out runs. It is
defined by what it may not do. It checks the snapshot, runs what the snapshot determines, records
what happened, and refuses wherever the declarations run out. It decides nothing that could change a
governed consequence.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Runtime (`3c`) |
| **Obligations** | RT-1 to RT-13, every requirement of `3c` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**The runtime consumes only an accepted snapshot, an interaction and declared governed state.** It
checks the snapshot whole before it runs anything, and never changes it.

**The runtime holds no domain meaning**, offers no extension point, and never works out what governs.

**The runtime decides only what cannot change a consequence**, so any conforming runtime gives the
same consequences.

**Where the declarations run out, the runtime refuses.** It never defaults, retries or interprets.

**The runtime carries nothing between runs**, and evidences every determination it makes.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_RUNTIME_DOMAIN_FREE_V0` | RT-1, RT-11 | Property | The runtime holds no domain meaning |
| `platform::PPIV_NOTHING_CARRIED_FORWARD_V0` | RT-10 | Property | The runtime carries nothing between runs |
| `platform::PPIV_RUNTIME_ESTABLISHES_NO_CLOSURE_V0` | RT-13 | Property | The runtime never works out what governs |
| `platform::PPIV_EXECUTION_CLOSURE_V0` | SN-4, SN-10, AI-1, AI-11, EX-1, EX-7, RT-2, CP-5 | Property | Execution uses only what the snapshot holds. Held by `PPCN_SNAPSHOT_V0` |
| `platform::PPIV_ACCEPTANCE_VERIFIES_V0` | SN-8, SN-9, AI-10, RT-3 | Refusal | Acceptance checks the whole snapshot before anything runs. Held by `PPCN_SNAPSHOT_V0` |
| `platform::PPIV_IMMUTABLE_V0` | SN-1, SN-12, RT-4 | Property | A sealed snapshot never changes. Held by `PPCN_SNAPSHOT_V0` |
| `platform::PPIV_PORTABLE_V0` | SN-11, RT-5, RT-12, EE-1, EE-6 | Property | A snapshot means the same on every agent. Held by `PPCN_SNAPSHOT_V0` |
| `platform::PPIV_NO_IMPROVISATION_V0` | EX-6, EX-14, RT-6, RT-9 | Property | Where the declarations are silent, the run refuses. Held by `PPCN_EXECUTION_V0` |
| `platform::PPIV_EFFECTS_THROUGH_DECLARED_SURFACES_V0` | AI-13, EX-10, RT-7, CP-8 | Property | Effects leave only through declared surfaces. Held by `PPCN_ARCHITECTURAL_INVARIANTS_V0` |
| `platform::PPIV_EVIDENCE_AT_DETERMINATION_V0` | EV-2, AI-14, RT-8 | Property | Evidence is written as the decision is made. Held by `PPCN_EVIDENCE_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_RUNTIME_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 3c
  obligations: [RT-1, RT-2, RT-3, RT-4, RT-5, RT-6, RT-7, RT-8, RT-9, RT-10, RT-11, RT-12, RT-13]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_RUNTIME_DOMAIN_FREE_V0
    - platform::PPIV_NOTHING_CARRIED_FORWARD_V0
    - platform::PPIV_RUNTIME_ESTABLISHES_NO_CLOSURE_V0
```
