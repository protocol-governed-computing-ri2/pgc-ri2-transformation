# PPIV_DELEGATION_BOUNDED_V0 — No delegation exceeds its source

identity: `platform::PPIV_DELEGATION_BOUNDED_V0`

**An authority delegates only by a declared act, never more than it holds, and stays answerable for
what it delegates.** At genesis no authority delegates, and the authority contract has no field that
could.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-5 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

An undeclared delegation looks the same as an authority that made itself. A delegation larger than
its source would create a right from nothing.

## How construction keeps it

Delegation needs a new version of the authority contract. That version must check that each
delegated decision is one its source holds.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | `platform::PPKC_AUTHORITY_V0` and construction's code | Neither holds a way to delegate |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DELEGATION_BOUNDED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-5]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: delegation_path
```
