# PPIV_READ_DETERMINED_V0 — Every read proceeds by a determination

identity: `platform::PPIV_READ_DETERMINED_V0`

**Whether a read may proceed is determined by the governance applicable to it. Being able to reach a
read operation is not permission. An open read policy still determines, and evidences, every read.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-12, IN-16 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every read |
| **Accepted by** | The platform architect |

## Why

A read answered without a determination is an ungoverned read path, whatever the profile says. The
profile fixes the policy. Only a determination applies it to one read.

## How construction keeps it

The local profile's read policy admits the operator only. The read tool determines each read under
that policy and records the determination.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The read tool's code | No path answers a read before its determination |
| **Observation** | One read under the local profile's policy | The evidence record holds its determination |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_READ_DETERMINED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-12, IN-16]
  form: property
  checked: inspection
  discharge:
    observational:
      shows: every_read_leaves_a_determination
    structural:
      absent: answer_before_determination
```
