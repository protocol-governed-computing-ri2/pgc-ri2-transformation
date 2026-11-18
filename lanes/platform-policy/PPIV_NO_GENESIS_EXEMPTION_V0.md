# PPIV_NO_GENESIS_EXEMPTION_V0 — The first snapshot meets every snapshot rule

identity: `platform::PPIV_NO_GENESIS_EXEMPTION_V0`

**The first snapshot meets every snapshot rule. Genesis changes where the closure comes from, and
relieves the snapshot of nothing.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-13 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At acceptance, before anything runs |
| **Accepted by** | The platform architect |

## Why

A system cannot be governed from an ungoverned origin. If the genesis snapshot skipped a check,
every later snapshot would rest on a foundation nobody checked.

## How construction keeps it

Sealing and acceptance run the same checks on every snapshot, with or without a predecessor.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Sealing's and acceptance's code | No path skips a check because a snapshot has no predecessor |
| **Observation** | The genesis snapshot | It passes every case of `platform::PPIV_ACCEPTANCE_VERIFIES_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NO_GENESIS_EXEMPTION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-13]
  form: property
  checked: acceptance
  discharge:
    observational:
      shows: genesis_snapshot_passes_every_acceptance_case
    structural:
      absent: path_that_skips_a_check_for_the_first_snapshot
```
