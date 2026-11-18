# PPCN_SNAPSHOT_V0 — Constitution: the snapshot

identity: `platform::PPCN_SNAPSHOT_V0`

This constitution sets what a snapshot is: the sealed, self-describing whole that execution runs
against. Construction decides what may run. Sealing fixes it. Acceptance checks it before anything
runs, and execution uses nothing else.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Snapshot (`3b`) |
| **Obligations** | SN-1 to SN-14, every requirement of `3b` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A sealed snapshot never changes.** A change builds a successor with a new identity.

**A snapshot's identity comes from its content**, over every part, the self-description included.

**A snapshot says what it holds and what it claims**: its parts, their integrity, its provenance and
its profile.

**The snapshot does not write the profile it claims.** The profile and every policy artifact reach
construction in the closure, never among the candidates.

**Acceptance checks the whole snapshot before anything runs**, and refuses it whole if any check
fails.

**Execution uses only what the snapshot holds**, and means the same on every agent.

**The first snapshot meets every one of these rules.**

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_PROFILE_EXTERNAL_V0` | SN-7, NP-7, TR-15a | Refusal | A proposal never carries the policy that judges it |
| `platform::PPIV_ACCEPTANCE_VERIFIES_V0` | SN-8, SN-9, AI-10, RT-3 | Refusal | Acceptance checks the whole snapshot before anything runs |
| `platform::PPIV_IMMUTABLE_V0` | SN-1, SN-12, RT-4 | Property | A sealed snapshot never changes |
| `platform::PPIV_IDENTITY_DERIVED_V0` | SN-2, SN-3, ID-15, AI-9 | Property | A snapshot's identity comes from its content |
| `platform::PPIV_SELF_DESCRIBED_V0` | SN-5, SN-6, SN-14 | Property | A snapshot says what it holds and what it claims |
| `platform::PPIV_EXECUTION_CLOSURE_V0` | SN-4, SN-10, AI-1, AI-11, EX-1, EX-7, RT-2, CP-5 | Property | Execution uses only what the snapshot holds |
| `platform::PPIV_PORTABLE_V0` | SN-11, RT-5, RT-12, EE-1, EE-6 | Property | A snapshot means the same on every agent |
| `platform::PPIV_NO_GENESIS_EXEMPTION_V0` | SN-13 | Property | The first snapshot meets every snapshot rule |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_SNAPSHOT_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 3b
  obligations: [SN-1, SN-2, SN-3, SN-4, SN-5, SN-6, SN-7, SN-8, SN-9, SN-10, SN-11, SN-12, SN-13, SN-14]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_PROFILE_EXTERNAL_V0
    - platform::PPIV_ACCEPTANCE_VERIFIES_V0
    - platform::PPIV_IMMUTABLE_V0
    - platform::PPIV_IDENTITY_DERIVED_V0
    - platform::PPIV_SELF_DESCRIBED_V0
    - platform::PPIV_EXECUTION_CLOSURE_V0
    - platform::PPIV_PORTABLE_V0
    - platform::PPIV_NO_GENESIS_EXEMPTION_V0
```
