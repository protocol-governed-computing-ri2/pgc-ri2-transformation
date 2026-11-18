# PPIV_STORE_WRITTEN_BY_OWNER_V0 — Only a store's owner writes it

identity: `platform::PPIV_STORE_WRITTEN_BY_OWNER_V0`

**Each governed store is written only through the declarations of the domain or platform that owns
it.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EXECUTION_V0` |
| **Requirement** | EX-9 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

A store that anyone can write has no owner who answers for its state.

## How construction keeps it

The runtime gives each component write access only to the stores its declaration owns.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The runtime's code | No component holds a write path to a store another owner declares |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_STORE_WRITTEN_BY_OWNER_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EXECUTION_V0
  requirement: [EX-9]
  form: property
  checked: execution
  discharge:
    structural:
      absent: write_to_a_store_owned_by_another
```
