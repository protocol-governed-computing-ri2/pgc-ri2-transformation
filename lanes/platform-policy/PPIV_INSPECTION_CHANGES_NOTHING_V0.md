# PPIV_INSPECTION_CHANGES_NOTHING_V0 — Answering a question changes nothing and runs nothing

identity: `platform::PPIV_INSPECTION_CHANGES_NOTHING_V0`

**Inspection never changes governed state, produces an effect, or modifies what it reads. Answering
a read operation never invokes an executable target.** Traversing and evaluating declared structure
is not execution.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-1, IN-2 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At every read |
| **Accepted by** | The platform architect |

## Why

If asking changed the subject, two callers would get different answers to one question. A read that
could execute would be a path into execution with no interaction, no authority and no evidence.

## How construction keeps it

The read tool opens the sealed snapshot read-only, and links no capability component.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The read tool's code | No path writes governed state or the snapshot, and no path reaches an executable target |
| **Comparative** | One read asked twice, with a hundred other reads between | Both answers match, and the snapshot digest is unchanged |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_INSPECTION_CHANGES_NOTHING_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-1, IN-2]
  form: property
  checked: inspection
  discharge:
    structural:
      absent: read_path_to_a_write_or_an_executable_target
    comparative:
      vary: reads_before_this_one
      unchanged: answer_and_snapshot_digest
```
