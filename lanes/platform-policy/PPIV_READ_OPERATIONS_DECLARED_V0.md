# PPIV_READ_OPERATIONS_DECLARED_V0 — Every question is a declared read operation

identity: `platform::PPIV_READ_OPERATIONS_DECLARED_V0`

**Every question a caller may ask is a declared read operation, a `PBRO` artifact with its own
identity, admitted and sealed like any other. No read path exists that is not a declared read
operation.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-3, IN-13 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every read |
| **Accepted by** | The platform architect |

## Why

An undeclared read path is a way into the system that nothing determined. Tooling and operators will
use it, and everything they reach through it sits outside the closure.

## How construction keeps it

The read tool answers only the read operations the snapshot holds. Adding a question is authoring a
`PBRO`. The `PBRO` contract is pending, so construction refuses every read operation today.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The read tool's code | It dispatches only to read operations named in the snapshot, and holds no other read path |
| **Observation** | A request for a read operation the snapshot does not hold | The read tool refuses it and names the operation |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_READ_OPERATIONS_DECLARED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-3, IN-13]
  form: property
  checked: inspection
  discharge:
    observational:
      shows: undeclared_read_operation_is_refused
    structural:
      absent: read_path_without_a_declared_operation
```
