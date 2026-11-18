# PPIV_IDENTITIES_SEPARATE_V0 — Four identities stay apart

identity: `platform::PPIV_IDENTITIES_SEPARATE_V0`

**The snapshot, the evidence record, any attestation and the actor each have their own identity.
None stands in for another, and an actor's identity grants no authority.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-15 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

If a record's identity could stand for the snapshot, or an actor's identity for an authority, a
checker could not tell what a record is about or what entitled an act.

## How construction keeps it

Each determination record names the snapshot it ran under and the actor, each in its own field, and
has its own identity.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A determination record | It names the snapshot and the actor in separate fields, and carries its own identity |
| **Structural** | The platform's code | No path uses one of the four identities in place of another, or reads authority from an actor's identity |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IDENTITIES_SEPARATE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-15]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: record_names_snapshot_and_actor_separately
    structural:
      absent: one_identity_standing_for_another
```
